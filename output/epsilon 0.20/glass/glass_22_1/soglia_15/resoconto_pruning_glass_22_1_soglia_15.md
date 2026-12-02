# Potatura semantica delle RFD — glass_22_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_22_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 21305 |
| RFD rimosse | 6140 |
| Riduzione | 22.4% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 21305 |
| Cluster con più di una RFD | 1378 |
| Cluster da una sola RFD | 19927 |
| RFD con donor set vuoto (non fuse) | 19079 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.66x |

## Lettura del risultato

La riduzione è 22.4% (6140 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1378 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 24652 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 191 | 0.1318 | 0.0000 | **rappresentante** |
| 24654 | `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | 3 | 220 | 0.2642 | 0.1318 | sbilanciata (somma distanze 0.2642 contro 0.1318) |
| 24783 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 190 | 0.1324 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #24783 ha 4 attributi LHS contro 3 di #24652, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.8. Cluster di 34 regole; rappresentante scelta: #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 13054 | `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | 4 | 4 | 3.0000 | 0.0000 | **rappresentante** |
| 13146 | `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.5) [RHS<=0.8]` | 4 | 5 | 5.8000 | 0.2000 | sbilanciata (somma distanze 5.8000 contro 3.0000) |
| 13247 | `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | 4 | 5 | 5.8000 | 0.2000 | sbilanciata (somma distanze 5.8000 contro 3.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #13054 ha la somma di distanze minima (3.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #13146 (5.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #12, #14, #15, #53, #54, #55, #83, #105, #221, #222, #223, #300, #349 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.5 | #17 `Na <- (ID<=3, Si<=0.2) [RHS<=1.5]` | #327, #371 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #19, #35, #37, #56, #57, #58, #59, #60, #62, #64, #65, #66, #67, #69, #70, #72, #75, #76, #77, #78, #81, #84, #85, #86, #90, #91, #92, #97, #106, #107, #109, #116, #118, #119, #121, #123, #124, #125, #126, #127, #128, #129, #130, #187, #188, #189, #190, #191, #205, #206, #208, #209, #210, #232, #233, #235, #301, #302, #303, #304, #305, #307, #309, #360, #361, #365, #366, #367, #368 | condizione ridondante × 69 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #237, #261, #319, #342, #345, #346, #374 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #26, #108, #110, #375, #376, #377, #383 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #25, #36, #88, #89, #94, #96, #98, #147, #308, #363, #364 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #32, #33, #38, #297, #321, #369, #380 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #40, #42, #43, #44, #136, #138, #140, #163, #164, #165, #167, #170, #177, #199, #204, #245, #247, #249 | condizione ridondante × 18 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #131, #137, #264, #266, #358, #370 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #273, #285 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #250 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.5]` | #51, #141 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #52, #100, #265, #267, #294, #339, #372, #373 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #68, #115 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #71, #114 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #99, #292 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #357 `Na <- (Al<=0.9, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #241, #242, #243, #291, #334, #340 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #102 `Na <- (Al<=0.9, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=1.5]` | #104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #329, #336 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #135, #153, #269, #270, #277, #278 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #176, #203, #257, #272 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #224 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #157, #338 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #337 `Na <- (Al<=0.3, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #158, #343 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #162, #276 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #160, #161 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #183, #200, #248, #252, #254, #258, #259, #286 | condizione ridondante × 9 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #196, #197 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #310, #352 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #226 `Na <- (Al<=0.9, Ca<=1, Fe<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #295 `Na <- (Fe<=0, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=1.5]` | #227 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #274, #284 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #610, #661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #393, #396, #418, #422, #425, #472, #473, #526, #547, #548, #549, #556, #619, #621, #625, #626, #627, #628, #629, #630, #631, #632, #634, #635, #636, #642, #653, #654, #656, #657, #681, #682, #683, #684 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #407, #409, #414, #448, #487, #488, #496 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #410, #477 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #411, #453, #486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #468, #570, #598, #599, #600, #601, #665, #666, #694 | condizione ridondante × 9 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #429, #445, #463, #507, #510, #519, #524, #550, #552, #577, #604, #663, #664 | condizione ridondante × 13 |
| RHS=Na, soglia 1.4 | #645 `Na <- (Al<=0.8, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490, #543, #544, #555 | condizione ridondante × 9 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #439, #481 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #440, #442, #474, #492, #494, #495 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #454, #455, #460, #461, #485 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #568, #618, #680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #565 `Na <- (Al<=0.6, Ca<=0, K<=0.3, Si<=0.1) [RHS<=1.4]` | #511, #515, #516, #517, #533, #536, #539, #574, #576, #578, #579, #582, #586 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #513, #514, #518, #575, #581, #585, #690, #696, #703 | condizione ridondante × 10 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #530 `Na <- (Al<=0.4, Ca<=1, K<=0.2, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #542 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #545, #554, #569, #644 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #559 `Na <- (Ca<=2, ID<=15, K<=0, Si<=0.1) [RHS<=1.4]` | #587, #699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #560 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.4]` | #624 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #606 `Na <- (Al<=0.2, K<=0.1, Mg<=1.4, Si<=0.1) [RHS<=1.4]` | #607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687, #688, #693, #697 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #800 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #719, #742, #785, #837, #848 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #749 `Na <- (Ca<=1, ID<=8, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.3]` | #720, #722, #737 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #721, #750 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #723, #770, #784, #787 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #783 `Na <- (Al<=0.7, Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #726 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #736, #745, #747, #748, #796, #798, #801, #831, #832, #842, #844, #850, #853, #929, #961, #968, #1018 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #744 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=0.1, Si<=0.2) [RHS<=1.3]` | #752, #755, #849 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #761, #838, #913, #914, #920, #946, #951, #952, #953, #1021 | condizione ridondante × 10 |
| RHS=Na, soglia 1.3 | #825 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.4, Si<=1) [RHS<=1.3]` | #779, #869 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #854 `Na <- (Al<=0.3, Ca<=0, K<=0.3, Si<=0.1) [RHS<=1.3]` | #789, #793, #794, #803, #804, #807, #816, #876, #877, #878, #886, #887, #890, #892, #893, #894, #899, #900, #907, #908, #910, #1001 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #790, #792, #882, #889, #901, #905, #1015, #1029, #1039 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #812 `Na <- (Al<=0.4, Ca<=1, K<=0.3, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #818 `Na <- (Al<=0.4, Ca<=1, K<=0.2, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #835 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.3]` | #939, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #839 `Na <- (Al<=0.7, ID<=15, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=1.3]` | #870 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #957, #971 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013, #1030, #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #967 `Na <- (Al<=0.4, Ca<=4, K<=0.1, Si<=0.1, Type<=2) [RHS<=1.3]` | #903, #904, #969, #970, #1002, #1016, #1019 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #955 `Na <- (Al<=0, Ca<=5, K<=0.3, Si<=0.5, Type<=1) [RHS<=1.3]` | #1008, #1026, #1027, #1032, #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.3 | #965 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Si<=0.1, Type<=4) [RHS<=1.3]` | #997, #998, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1057, #1058, #1068, #1160, #1222, #1224, #1269, #1271, #1274, #1289, #1292, #1342, #1350 | condizione ridondante × 13 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1064, #1100, #1101, #1144, #1180 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1069, #1072, #1106, #1147, #1166, #1181, #1187, #1188, #1231, #1245, #1273, #1293, #1345 | condizione ridondante × 13 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1098, #1104, #1156, #1157, #1183, #1184, #1298 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1088, #1105, #1118, #1119, #1148, #1168, #1312, #1330, #1331 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1099, #1332 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1091, #1130, #1134, #1136, #1186, #1208, #1244, #1260, #1276, #1306, #1310, #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1107, #1229, #1243, #1254, #1343 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1145, #1199, #1235, #1257, #1275, #1344 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1164, #1191, #1318, #1320, #1356 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1308 `Na <- (Al<=0.8, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #1169 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1213 `Na <- (Ca<=2, ID<=2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #1173 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1338, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1333 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1197 `Na <- (Ca<=2, ID<=2, Si<=0.2) [RHS<=1.2]` | #1228, #1246, #1261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1329 `Na <- (Al<=0, Ca<=2, Mg<=1, Si<=0.1) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1340 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #1317, #1349, #1351, #1355 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1337 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #1322 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1446 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1357, #1360, #1414, #1421, #1459 | condizione ridondante × 5 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1361, #1363, #1422, #1423, #1447, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1371, #1395, #1407, #1411, #1415, #1429, #1433, #1443, #1444, #1454, #1479 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1366 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1386, #1390, #1392, #1402, #1456, #1472 | condizione ridondante × 11 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1410, #1442, #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #1458 `Na <- (Al<=0, Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #1434 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1484 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1440 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #1485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1487 `Na <- (Ca<=0, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1468 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1490 `Na <- (Al<=0.2, ID<=14, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1]` | #1500, #1518 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1495, #1496, #1497, #1502, #1509, #1514, #1515, #1522, #1531, #1533, #1537, #1538, #1541 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1 | #1493 `Na <- (Al<=0.5, ID<=7, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1]` | #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1543 `Na <- (Ca<=0, K<=0.2, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #1498, #1544 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1513, #1521, #1534 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1556, #1560, #1564, #1580, #1584, #1585, #1612 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1579, #1594, #1608 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #1621 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #1614, #1631, #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679, #1680 | condizione ridondante × 3 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1685 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1710, #1711, #1717, #1726, #1746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #1750 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #1736, #1738 | condizione ridondante × 2 |
| RHS=Na, soglia 0.5 | #1768 `Na <- (Al<=0, ID<=9, K<=1.3, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #1774, #1778 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1843 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1826, #1887 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1829 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.5]` | #1915, #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1831, #1833, #1834, #1988, #1989, #1990, #2023, #2027, #2028, #2029, #2054, #2055, #2056, #2059, #2076, #2106, #2107, #2108, #2114, #2115, #2142, #2144 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1952 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #1832, #2030, #2082, #2088 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835, #1973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #1841, #1872, #1874, #1879, #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #1842, #1878, #1882, #2026, #2033, #2036, #2073, #2074, #2099 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1855, #1859, #1914, #1916, #2006, #2009 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1860, #2069 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2002 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1875 `Mg <- (Al<=0.1, K<=0, Na<=1, Si<=0.1, Type<=0) [RHS<=1.5]` | #1876, #1970, #2135 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1885, #2024, #2025 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893, #2071 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #2109, #2137 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1968 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1918, #2063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1926, #2064 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #2113 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1951 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.4, Si<=0.3) [RHS<=1.5]` | #1993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #1972, #1994, #2095 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2012 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Si<=0.2, Type<=0) [RHS<=1.5]` | #2100, #2103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2016, #2070 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #2127 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2060 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2101 `Mg <- (Al<=1, Ba<=0, Ca<=1, ID<=4, Si<=0.1) [RHS<=1.5]` | #2102, #2116 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2148, #2167, #2168, #2177, #2188, #2228, #2229, #2244, #2252, #2261, #2284 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2202 `Mg <- (Al<=0, Na<=0.2, Si<=0.3, Type<=1) [RHS<=1.4]` | #2152, #2214 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2154, #2213 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2155, #2201 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2234 `Mg <- (Al<=0, Ca<=2, ID<=10, Si<=0.5) [RHS<=1.4]` | #2165, #2180, #2181, #2243, #2255, #2282, #2287 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166, #2178 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2256 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2247 `Mg <- (Al<=0, ID<=15, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2190, #2193, #2226, #2257, #2286 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2198, #2199, #2266, #2292 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2216 `Mg <- (Al<=0.7, ID<=2, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #2262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2227 `Mg <- (Al<=0, ID<=15, Na<=0.2, Si<=1.1, Type<=1) [RHS<=1.4]` | #2285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2248 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.1) [RHS<=1.4]` | #2249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2274 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2276 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0) [RHS<=1.4]` | #2263 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2481, #2489, #2494, #2534 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2431, #2571 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2520 `Mg <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=1.3]` | #2307, #2308, #2309, #2312, #2449, #2453, #2459, #2472, #2473, #2517, #2518, #2519, #2547, #2549, #2566, #2588, #2604, #2605 | condizione ridondante × 18 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2333, #2405, #2415, #2560, #2561, #2563, #2567 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2319 `Mg <- (Al<=0, K<=0, Na<=0.4, Type<=2) [RHS<=1.3]` | #2594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2434, #2444, #2541 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2324 `Mg <- (Al<=0.2, ID<=10, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2485, #2536, #2593, #2615 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2336, #2339, #2545 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2338 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2354 `Mg <- (Al<=0, Ca<=1, Na<=0.4, Si<=0.5) [RHS<=1.3]` | #2438, #2445, #2462 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2367 `Mg <- (Al<=0, Ca<=2, Na<=0.6, Si<=0.1) [RHS<=1.3]` | #2370, #2419, #2477, #2565 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2398 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2402 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2383, #2389 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2495 `Mg <- (Al<=0.3, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2386, #2550 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2535, #2551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2598 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.2) [RHS<=1.3]` | #2410, #2437, #2461 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2493 `Mg <- (Al<=0.5, ID<=1, Na<=0.9, Si<=1.1) [RHS<=1.3]` | #2479, #2480, #2503, #2557, #2611, #2612 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2487 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.9) [RHS<=1.3]` | #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2521 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2600 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.4, Type<=3) [RHS<=1.3]` | #2562, #2564, #2573, #2627 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2590 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1.3]` | #2591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2680, #2684, #2685 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2646 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #2638, #2693, #2747 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2702, #2710 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2713 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2714, #2719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2741 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #2716, #2717 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2880 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #2805, #2807, #2852 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2989 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3012 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #2893, #2895, #2912, #2947, #2960, #3062, #3097, #3098, #3111 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #3022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2910 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #3054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2942, #2944, #2965, #2968, #3035 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2979 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #3019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #2980, #3015 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2981, #2993, #3055, #3058, #3108 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3196 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3125, #3129, #3179, #3263, #3264, #3266, #3293, #3303, #3304, #3360, #3393, #3396, #3466 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #3131 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3363 `Mg <- (Al<=0.2, ID<=14, K<=0, Na<=0.1) [RHS<=0.9]` | #3148, #3161, #3167, #3173, #3178, #3307, #3367, #3409 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3343, #3408 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152, #3404 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3323 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #3153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3155, #3222 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3168, #3234, #3322 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3181 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3210 `Mg <- (Al<=0, Ca<=1, ID<=15, Na<=1, Si<=1.1) [RHS<=0.9]` | #3230, #3403, #3406, #3407, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3217 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3235 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3237 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3460 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3240 `Mg <- (Al<=0.3, Ca<=2, ID<=15, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3311, #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3334 `Mg <- (Al<=0, Ca<=1, ID<=14, Si<=0.5) [RHS<=0.9]` | #3464 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3528 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3552 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530, #3707 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3577 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3537 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3591, #3647, #3656, #3674, #3680, #3741 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3717 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #3743, #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3802 `Mg <- (Al<=0.4, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.7]` | #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3888 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #3898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3897 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3974 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4111 `Mg <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.5]` | #4112, #4123, #4124 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4264 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4386 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #4351, #4373, #4387 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4377 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #4381, #4399, #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4382, #4392 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4417 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8253 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=1.1, Type<=0) [RHS<=1.5]` | #8264, #8267, #8274, #8276, #8305 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262, #8298, #8363 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8266, #8271, #8277, #8332, #8392, #8393, #8394, #8413, #8416, #8419, #8420, #8421, #8422, #8436, #8437, #8438, #8440, #8441, #8456, #8481, #8486, #8487, #8543, #8544, #8576, #8586, #8608 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8457 `Si <- (Al<=0.2, Ca<=0, Na<=0.6, Type<=0) [RHS<=1.5]` | #8278, #8306, #8400, #8401, #8405, #8557, #8606 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8279 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8281, #8282, #8287, #8296, #8301, #8302, #8348, #8414, #8452, #8453, #8477, #8478, #8479, #8494, #8514, #8516, #8641, #8642 | condizione ridondante × 13; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8491 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8290, #8433, #8595, #8615, #8638 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8409, #8635 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8295, #8337, #8377, #8424, #8518, #8527, #8639 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8299 `Si <- (Al<=0, Ca<=2, K<=0.3, Mg<=0.6, Type<=3) [RHS<=1.5]` | #8303, #8364, #8553 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8300, #8370, #8371, #8383, #8426, #8428, #8469, #8529, #8610 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8317 `Si <- (Al<=1.3, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #8318, #8513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8319, #8324, #8375, #8423, #8525 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8328 `Si <- (Al<=1.4, Ca<=2, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.5]` | #8333, #8338, #8503 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8551 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8347, #8408, #8454, #8484 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8496 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8651, #8652 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8356, #8475 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8501 `Si <- (Ca<=0, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=1.5]` | #8360, #8362, #8502 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505, #8511 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8366 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=1.5]` | #8561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8368 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8367, #8395 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369, #8386, #8404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8396 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.7, Na<=0.9, Type<=1) [RHS<=1.5]` | #8402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8554 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8398 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8555 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Mg<=0.2, Na<=1.1, Type<=1) [RHS<=1.5]` | #8399 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8425, #8432 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8431, #8592, #8609 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8444, #8460, #8461, #8538, #8567, #8568, #8601, #8623 | condizione ridondante × 8 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8495, #8537, #8573, #8622 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8464 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8542, #8625 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8624 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=4, K<=0.7, Na<=1.1) [RHS<=1.5]` | #8566, #8626 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8582 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8645 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8660, #8670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8663, #8666, #8676, #8678, #8711, #8718, #8721, #8722, #8775, #8816, #8864, #8865, #8882, #8883, #8912, #8914, #8915 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8673, #8677, #8728, #8749, #8753, #8796, #8892 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8682, #8692, #8815, #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.4 | #8679 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.4]` | #8680, #8824, #8825 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838, #8856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8696 `Si <- (Ba<=0, Ca<=1, K<=0, Mg<=1, Na<=0.6, Type<=3) [RHS<=1.4]` | #8857, #8861 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8698 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.4]` | #8770 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8701 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.7, Type<=1) [RHS<=1.4]` | #8702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8713 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6) [RHS<=1.4]` | #8705, #8752 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8707 `Si <- (Al<=1.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8708, #8726, #8822 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8710 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.4]` | #8733, #8734, #8735, #8736 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8712, #8727, #8732, #8850 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8715 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729, #8789 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8730, #8836, #8845 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8744 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=1.5, Na<=0.7, Type<=0) [RHS<=1.4]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8782 `Si <- (Al<=0.1, K<=0.2, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8786, #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879, #8907 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8877 `Si <- (Al<=0.2, Ba<=2, Ca<=4, ID<=2, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8812, #8901, #8903, #8904 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8873 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858, #8871 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9231 `Si <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.3]` | #8918, #8932, #8934, #8947, #8948, #8986, #8988, #9014, #9049, #9050, #9053, #9056, #9058, #9062, #9081, #9082, #9086, #9087, #9090, #9091, #9092, #9101, #9102, #9144, #9145, #9150, #9151, #9152, #9164, #9211, #9213, #9214, #9253, #9254, #9256, #9278, #9282, #9293, #9295, #9296, #9297, #9306, #9307, #9311, #9312, #9317, #9319, #9321 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8924 `Si <- (Al<=0.4, Ca<=1, Mg<=1.3, Na<=0.2, Type<=3) [RHS<=1.3]` | #9184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9040, #9041 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #8927, #8928, #8949, #8950, #8952, #8973, #9117, #9269 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9262 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9104, #9105, #9113, #9114, #9115, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8942, #8983, #8984, #8985, #8993, #9005, #9183, #9279, #9280 | condizione ridondante × 9 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8946, #8959, #8962, #8970, #8971, #8972, #9146 | condizione ridondante × 7 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #8951, #8955, #8956, #9147, #9163, #9174, #9190, #9200, #9204 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #8960, #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966, #9228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968, #8969 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #8974, #9030, #9093, #9094, #9234 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9284, #9286 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8977 `Si <- (Ba<=0, Ca<=0, K<=0.7, Mg<=0.8, Na<=0.4, Type<=3) [RHS<=1.3]` | #9240, #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8994 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #9009, #9031, #9038 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8998 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #9177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9000 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=1.3]` | #9010, #9180, #9186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003, #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9290 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124, #9276 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9073, #9191 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9135, #9292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9212 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9033 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.1, Na<=0.8, Type<=3) [RHS<=1.3]` | #9043, #9044 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9175 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9063 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9055, #9059, #9142, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9075 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9076, #9304 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9108 `Si <- (Al<=0.4, Mg<=0.4, Na<=0.1) [RHS<=1.3]` | #9077, #9110, #9267, #9291 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9285 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9118, #9133 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9120 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9252 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9141, #9272, #9273, #9274 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209, #9313 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9235 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9192 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9227 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9327, #9378, #9379, #9385, #9420, #9457, #9483, #9484, #9485, #9488, #9489, #9492, #9520, #9521, #9547, #9554, #9559, #9649, #9752, #9754, #9758, #9760 | condizione ridondante × 22 |
| RHS=Si, soglia 1.2 | #9328 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #9426 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9500 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9728 `Si <- (Al<=0.6, Ca<=0, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9332, #9391 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9334, #9441, #9456, #9506, #9509, #9514, #9553, #9561, #9576, #9613, #9694, #9696, #9737, #9747 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9403, #9458, #9512, #9548 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9410, #9462, #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9461, #9635, #9698 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9650, #9651, #9719 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9343 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9347, #9592, #9595 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9563, #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9725 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9346, #9387, #9540, #9596, #9652 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9369 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #9348, #9371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9351, #9560, #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9352, #9397, #9400, #9510, #9562, #9565, #9585, #9746 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692, #9712 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9682 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9370 `Si <- (Al<=0, Na<=0.1, Type<=3) [RHS<=1.2]` | #9522 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9373 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=3) [RHS<=1.2]` | #9680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9601 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9374 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9375 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9383 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9580 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9527, #9529, #9543, #9660 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9564, #9738, #9742, #9744, #9745, #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9612, #9630, #9640 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9431 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.5, Type<=1) [RHS<=1.2]` | #9432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9445 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452, #9454 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9468 `Si <- (Al<=0.7, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9480, #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9470, #9542 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9472, #9474 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9477 `Si <- (Al<=0.1, K<=0.1, Mg<=0, Na<=0.5) [RHS<=1.2]` | #9481, #9750 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9700 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9533 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.2]` | #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9550 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.4) [RHS<=1.2]` | #9552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9575 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9608 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9583 `Si <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9579, #9584 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676, #9689 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9597 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9624, #9626 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #9777, #9816, #9881, #10039 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9778, #9779, #9780, #9781, #9790, #9798, #9800, #9802, #9803, #9814, #9824, #9839, #9840, #9845, #9846, #9849, #9898, #9903, #9968, #9969, #9974, #10047, #10094, #10096, #10097, #10099, #10100, #10101, #10106 | condizione ridondante × 29 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9911 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #10028, #10029 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9884, #10041 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9791 `Si <- (Al<=0.7, Ca<=0, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #9882 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9792, #9915, #9960, #9964, #10002 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #9794 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #9935, #9940, #10016 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9941, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9861, #9917, #9973, #10093 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9838 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #9856, #10000 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9842 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #10062, #10063 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #10008 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9883, #9907, #9914 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892, #10057, #10076 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893, #10082 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9894 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9910, #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9896 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9966, #9967 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10055, #10077, #10103 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9918 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #9948, #10044 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981, #9987 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9982, #10043 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #10081 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10085, #10086 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9959, #10009, #10088 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9983 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #9984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10194, #10198, #10257, #10275, #10403, #10409, #10422, #10496 | condizione ridondante × 10 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10399, #10404 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10112 `Si <- (Al<=0.9, Ca<=0, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #10340, #10342, #10416 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10567 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #10113, #10130, #10132, #10146, #10148, #10152, #10193, #10215, #10216, #10221, #10222, #10225, #10226, #10228, #10231, #10235, #10236, #10237, #10238, #10279, #10286, #10287, #10288, #10294, #10295, #10296, #10420, #10424, #10427, #10430, #10517, #10520, #10521, #10522, #10523, #10525, #10528, #10529, #10537, #10538, #10547, #10549, #10550, #10561 | condizione ridondante × 44 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10173, #10289, #10290, #10292, #10510, #10531 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10186 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10129, #10165, #10516 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10133, #10174, #10175, #10177, #10201, #10281, #10322, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10196, #10402, #10408, #10431, #10555, #10558 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10138, #10167, #10168, #10261, #10268, #10368, #10369, #10406, #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10176 `Si <- (ID<=3, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10139, #10171, #10376 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10364 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #10140, #10267, #10455 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10145 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #10244, #10345 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10271 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #10185, #10272, #10397, #10407, #10492, #10495 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10187, #10195, #10337, #10341, #10501 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10273 `Si <- (Al<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=1]` | #10191, #10274, #10491 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10285, #10327 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10207, #10211, #10361, #10484 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10210, #10348, #10358 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10380 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10209 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10293 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #10234, #10329 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10506 `Si <- (Al<=0.6, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10255, #10299, #10316, #10470 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10398 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10298 `Si <- (Ba<=0, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1]` | #10447, #10449 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10334 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10325, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10875 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #10572, #10582, #10632, #10642, #10643, #10646, #10648, #10649, #10650, #10653, #10654, #10655, #10656, #10676, #10678, #10695, #10696, #10697, #10750, #10751, #10802, #10805, #10807, #10810, #10827, #10843, #10848, #10855, #10858 | condizione ridondante × 29 |
| RHS=Si, soglia 0.9 | #10593 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10604, #10605, #10769 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602, #10620, #10652, #10675, #10689, #10694, #10719, #10728 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10683, #10786 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590, #10720 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10599, #10626, #10698, #10711, #10741, #10780, #10794, #10812 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10621 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #10663, #10732 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718, #10727 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10657 `Si <- (Al<=0.8, Ca<=1, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10754, #10791, #10830 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10874 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #10672, #10715 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10699 `Si <- (Ba<=0, Ca<=1, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #10806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10717 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #10735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10747 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #10801 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10774 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #11095 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10914, #11060, #11132 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10917 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #10925, #10993, #11025, #11027 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10981 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #10927, #10930, #10931, #10932, #10942, #10982, #10991, #11039, #11046, #11189 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10946 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11013, #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11014, #11016, #11057, #11063, #11125, #11165 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #10949 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10948, #10955, #11099 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10989 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #10950, #11024, #11031 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11123, #11168 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10954 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #11171 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #11065 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10988, #11211, #11212 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #11022 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11221 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11058 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11122 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11206 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11109 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #11111, #11126, #11129, #11159, #11160, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.8 | #11110 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #11158 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11112 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11131 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11124, #11169 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11249 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #11237, #11238, #11241, #11242, #11258, #11262, #11273, #11314, #11315 | condizione ridondante × 9 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11286, #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #11308 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #11295 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11360 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11456 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #11483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11605 `K <- (Al<=0.8, ID<=4, Na<=0.4) [RHS<=1.5]` | #11630, #11639, #11640, #11651, #11654, #11660, #11671, #11672, #11676, #11687 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.5 | #11607 `K <- (Al<=1.1, ID<=7, Na<=0.1) [RHS<=1.5]` | #11610, #11623, #11638, #11642, #11643, #11649, #11658, #11669 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11617, #11679, #11683 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11611, #11616, #11677 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11612, #11621, #11631, #11632, #11646, #11647, #11648, #11650, #11652, #11655, #11686, #11688 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11615 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11618, #11619, #11620, #11622, #11657, #11663 | condizione ridondante × 6 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11625, #11629, #11664, #11665, #11667 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11626 `K <- (Al<=0.6, Na<=0, Type<=4) [RHS<=1.5]` | #11666, #11668 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11635 `K <- (Al<=0.8, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11636, #11637, #11641, #11653, #11673 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11691 `K <- (Al<=1.1, ID<=5, Na<=0.1) [RHS<=1.4]` | #11693, #11696, #11720, #11735, #11737, #11771, #11782, #11808, #11811, #11837, #11847, #11849, #11852, #11859, #11915, #11916, #11920, #11949, #11956, #11958, #11959, #11979, #11991, #11996, #11998, #12020, #12024, #12031, #12032, #12037, #12040, #12041, #12087, #12111, #12118, #12120, #12121, #12144, #12145, #12156, #12157, #12166, #12175, #12176, #12178, #12185 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=K, soglia 1.4 | #11694 `K <- (Al<=0.8, ID<=2, Na<=1.5) [RHS<=1.4]` | #11861, #11870, #11980, #11983, #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11712, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11786 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11697, #11790, #11791, #11792, #11793, #11963, #12010, #12057, #12063, #12064, #12172 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11698, #11715, #11731, #11772, #11830, #11954, #11960, #11970, #12044, #12046, #12084, #12086, #12116, #12127 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11699, #11725, #11754, #11761, #11829, #11879, #11880, #11885, #11888, #11889, #11969, #11973, #11974, #11978, #12036, #12047, #12074, #12075, #12130 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 1.4 | #12094 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.5) [RHS<=1.4]` | #11700, #11704 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11701, #11702, #12066, #12067, #12068, #12096 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12098 `K <- (Al<=1.1, Ca<=3, Mg<=0.2, Na<=0.5) [RHS<=1.4]` | #11703, #12099, #12103, #12107, #12108, #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11706, #11866 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11789, #11797, #11799, #11854, #11875, #11876, #11976, #12009, #12055, #12073, #12129, #12170 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11717, #11794, #11961, #11972, #11993, #12171, #12187 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11781, #11796, #11803, #11804, #11872, #11907, #11908, #11971, #11989, #11990, #11992, #11997, #12002, #12083, #12124, #12126, #12132, #12181, #12183 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11764, #11766, #12082 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11840 `K <- (Ca<=2, ID<=11, Na<=0.9, Si<=1.5) [RHS<=1.4]` | #11722, #11751, #11753, #11773, #11827, #11881, #12008, #12023, #12033, #12035, #12076 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11938 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #11724, #11728, #11730, #11734, #11777, #11779, #11780, #11783, #11784, #11785, #11788, #11802, #11805, #11807, #11831, #11836, #11842, #11844, #11848, #11867, #11868, #11902, #11906, #11910, #11922, #11924, #11927, #11928, #11929, #11932, #11933, #11934, #11935, #11942, #11948, #11962, #11965, #11999, #12011, #12030, #12038, #12058, #12059, #12069, #12112, #12113, #12138, #12143, #12146, #12161, #12164, #12165, #12174 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11729, #11858, #11864, #11865, #11883, #11884, #11917, #12110 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11732 `K <- (Ba<=1, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11733, #12089, #12090, #12091 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11904, #12000 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11745 `K <- (Ca<=2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=1.4]` | #11739, #11742, #11815, #11887, #12054 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11748, #12042, #12122, #12147, #12148, #12155 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11743 `K <- (Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #12149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11744 `K <- (Ca<=8, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12050, #12153 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11746 `K <- (Ca<=6, Mg<=0.1, Na<=1.5, Si<=0.7) [RHS<=1.4]` | #12051, #12052 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12150 `K <- (Al<=1.5, Mg<=0.1, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11747, #11834, #12053, #12115 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11749, #11824, #12027, #12045, #12071, #12072, #12136 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11750 `K <- (Ca<=2, Mg<=0.4, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #12049 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11756 `K <- (Al<=0.6, Ca<=3, Si<=0.1) [RHS<=1.4]` | #11813 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11895 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11897, #11919, #12088 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11760, #11832, #11833, #11835, #12048, #12060, #12093, #12119, #12163 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #11762 `K <- (Al<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11763, #12160 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11941 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #12077 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11891 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11845 `K <- (Ca<=2, ID<=13, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11774, #11846, #12028, #12034 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11775, #12026, #12043 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12005 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11787, #11798 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11801, #11871, #11873, #11909, #11975, #12133 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11809, #11913, #11977 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11882 `K <- (ID<=4, Si<=1.4, Type<=0) [RHS<=1.4]` | #11810 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812, #12140 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11814 `K <- (Al<=0.5, Ca<=2, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11817, #11818, #11826, #12029 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11886, #12167 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11821, #11896 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11825, #11944, #11951, #12081, #12158 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11839 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #12017, #12134 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11911 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11893 `K <- (Al<=0.5, Ca<=2, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11914 `K <- (Al<=0.4, Ca<=2, ID<=15, Si<=1.5) [RHS<=1.4]` | #11912, #11936, #11937, #11986, #11987, #12016, #12018 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11946 `K <- (Al<=0.6, Ca<=1, Na<=0.8, Type<=3) [RHS<=1.4]` | #11947, #12102 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #12125 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12006 `K <- (Al<=1.4, Ba<=1, Ca<=2, ID<=12, Si<=1.4) [RHS<=1.4]` | #12007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12019 `K <- (Al<=0.8, Ca<=3, Si<=0.1, Type<=3) [RHS<=1.4]` | #12022, #12025, #12135 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095, #12097, #12151 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #12104 `K <- (Al<=0.6, Ca<=6, Mg<=0.2, Na<=0.5) [RHS<=1.4]` | #12105, #12106, #12154 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12189 `K <- (Ca<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12192, #12193, #12196, #12197, #12204 | condizione ridondante × 5 |
| RHS=K, soglia 1.2 | #12219 `K <- (Ba<=0, ID<=4, Si<=1.4) [RHS<=1.2]` | #12207, #12238 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12209, #12210, #12211, #12215, #12220, #12224, #12235, #12236, #12237, #12240, #12245, #12246, #12247, #12248, #12251, #12252, #12253, #12254, #12255, #12256, #12257, #12258, #12268, #12271, #12272, #12273, #12277, #12278 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12229, #12230, #12231, #12232, #12233, #12234, #12243, #12264, #12270 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12288, #12297, #12298, #12339, #12403, #12411, #12427 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12346 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280, #12349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12311 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=1.1]` | #12281 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12289 `K <- (Ba<=1, Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12291, #12304, #12317, #12318, #12321, #12325, #12326, #12341, #12342, #12343, #12344, #12345, #12353, #12366, #12373, #12401, #12405, #12406, #12407, #12408, #12409, #12426, #12439, #12443, #12447, #12448, #12449, #12450, #12451, #12452, #12453 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12299 `K <- (Ba<=0, Mg<=1.3, Na<=0.8, Si<=1.3, Type<=2) [RHS<=1.1]` | #12300, #12306, #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.1 | #12305 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.1]` | #12301, #12374, #12393, #12410 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12303 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1.2, Type<=5) [RHS<=1.1]` | #12376, #12391, #12394, #12414, #12415, #12416, #12417 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12307 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1.1, Type<=2) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12319 `K <- (Al<=0.6, Ca<=3, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12308 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12433 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #12309, #12336 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12312 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=1.1]` | #12329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12419 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #12313, #12428 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12314 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12316, #12355, #12400, #12441 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12328, #12333, #12432, #12434, #12438 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12331, #12361, #12369 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12332, #12370, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12334 `K <- (Al<=1.3, Ba<=0, Ca<=2, Na<=1.5, Si<=1.2) [RHS<=1.1]` | #12335, #12358 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12337 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=4) [RHS<=1.1]` | #12367, #12375, #12377 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12338 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=1.1]` | #12397, #12398 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12350 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=3) [RHS<=1.1]` | #12421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12351, #12383, #12424 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12379 `K <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #12362 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12384 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12380, #12381 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12386 `K <- (Ba<=0, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #12423 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12392 `K <- (Ba<=0, Ca<=3, Mg<=1.3, Na<=0.8, Si<=1.3, Type<=5) [RHS<=1.1]` | #12395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12445 `K <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #12442 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12456 `K <- (Al<=1.3, Ba<=0, ID<=15, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12479, #12689, #12698 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12457, #12466, #12469, #12470, #12474, #12475, #12476, #12485, #12505, #12508, #12513, #12523, #12535, #12554, #12561, #12564, #12614, #12641, #12643, #12673, #12700, #12712 | condizione ridondante × 22 |
| RHS=K, soglia 1 | #12458 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=1.5, Si<=0.7, Type<=3) [RHS<=1]` | #12683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12459 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1.5, Si<=1.3, Type<=3) [RHS<=1]` | #12460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12462 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | #12463, #12493 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12464, #12467, #12506, #12507, #12514, #12524, #12533, #12534, #12559, #12560, #12594, #12596, #12622, #12642, #12644, #12677, #12679 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12465, #12522, #12620 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12468, #12472, #12548, #12566, #12568, #12611, #12629, #12630, #12685, #12686 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12563, #12616, #12637 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12545 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1]` | #12478, #12480, #12546, #12547, #12597, #12607, #12608, #12609, #12610, #12633, #12639, #12640, #12651, #12652, #12653, #12654, #12655, #12684, #12699 | condizione ridondante × 7; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 1 | #12484 `K <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=1.2) [RHS<=1]` | #12537, #12538, #12553, #12555, #12579, #12691 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12492, #12498, #12499, #12503, #12509, #12512, #12516, #12529, #12541, #12549, #12565, #12567, #12569, #12570, #12615, #12627, #12628, #12671, #12672, #12675, #12701, #12702, #12704, #12716, #12717, #12721 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12489 `K <- (Al<=0.7, Ca<=1, Si<=0.5) [RHS<=1]` | #12703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12517 `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.6) [RHS<=1]` | #12494 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12496, #12497, #12510, #12511 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1 | #12500 `K <- (Ba<=0, Mg<=0.5, Na<=0.8, Si<=1.3, Type<=2) [RHS<=1]` | #12501, #12680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12715 `K <- (Ba<=0, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1]` | #12502, #12531, #12532 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12504 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1.2, Type<=5) [RHS<=1]` | #12631, #12634 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12518 `K <- (Ba<=1, Ca<=1, ID<=15, Si<=1.4) [RHS<=1]` | #12665, #12713 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12519, #12572, #12664, #12707, #12709, #12710 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12562, #12577, #12578, #12666, #12667, #12714 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12584 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12525 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12526 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Si<=1.5) [RHS<=1]` | #12624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12528, #12696 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12690 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.4) [RHS<=1]` | #12536, #12662 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12539 `K <- (Al<=1.4, Ba<=0, Ca<=1, Na<=1.5, Si<=1.2) [RHS<=1]` | #12540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12543 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=0.6, Type<=3) [RHS<=1]` | #12544, #12656, #12658 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12695 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12551 `K <- (Al<=0.6, Ca<=1, Na<=0.8, Si<=1.5, Type<=4) [RHS<=1]` | #12552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12617, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12586 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12621 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12587 `K <- (Al<=1.3, Ba<=0, Mg<=0.6, Na<=1.5, Si<=1) [RHS<=1]` | #12588, #12592, #12598, #12603 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12599, #12605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12600 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Si<=1.2) [RHS<=1]` | #12593, #12606, #12632, #12635 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12612, #12657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12647, #12648, #12649, #12650, #12681, #12682, #12706 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12663 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12676 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=1.1, Si<=1.1) [RHS<=1]` | #12678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12687 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Na<=0.9, Si<=1.3, Type<=3) [RHS<=1]` | #12688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12726, #12748, #12760, #12761, #12762, #12768, #12772, #12776, #12783, #12784, #12786, #12787, #12788, #12789, #12790, #12793, #12794, #12795, #12796, #12804, #12806, #12810, #12813, #12815, #12826, #12835, #12837, #12840, #12841, #12843, #12848, #12855, #12856, #12858, #12859, #12860, #12861, #12875, #12876, #12887, #12888, #12896, #12912, #12915, #12944, #12945, #12946, #12948, #12951, #12952, #12955, #12956, #12959, #12963, #12968, #12980, #12981, #12984, #12987, #12988, #12989, #12990, #12991, #12993, #12995, #12997, #12998, #13003, #13008 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12749, #12755, #12759, #12831, #12845, #13001, #13002, #13015 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #12729 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=3) [RHS<=0.9]` | #12731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13009 `K <- (Ba<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #12732, #12744, #12747, #12765, #12766, #12773, #12774, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 12 |
| RHS=K, soglia 0.9 | #12814 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12741, #12769, #12775, #12816, #12818, #12847, #12886, #12889, #12922, #12923, #12931, #12971 | condizione ridondante × 12 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12739, #12750, #12752, #12753, #12844, #12853, #12854, #12884, #12885, #12903, #12905, #12910, #12950, #13021 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12745 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=3) [RHS<=0.9]` | #12746, #12798 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12754 `K <- (Ba<=0, Ca<=2, ID<=14, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12764, #12767, #12791, #12964, #12965, #12969 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12757 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12780, #12799, #12802, #12803, #12807, #12808, #12809, #12811, #12829, #12836, #12838, #12839, #12947, #12992, #12996, #13012, #13013, #13014, #13017 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12849 `K <- (Al<=1.2, Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #12778, #12779, #12958, #12961, #12977, #12982 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12846 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Type<=1) [RHS<=0.9]` | #12792, #12817, #12890, #12921, #12924, #12932 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12797 `K <- (Al<=0.4, Ba<=1, Ca<=1, Na<=1.2, Si<=1.1) [RHS<=0.9]` | #12800, #12827, #12830, #12832 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.9 | #12908 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #12801, #12812, #12828, #12834, #12842, #12904, #12949, #12994, #13016 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12819 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #12871, #12897, #12899 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12820 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.9, Type<=4) [RHS<=0.9]` | #12865, #12898, #12901 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12821 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=3) [RHS<=0.9]` | #12933, #12974 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12822, #12935, #12936, #12937, #12975, #12976 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12850 `K <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1, Si<=1.4) [RHS<=0.9]` | #12851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12866 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12867 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12869, #12870, #12872, #12873, #12874 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12868 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12909 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #12962, #12983 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12916 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1, Type<=3) [RHS<=0.9]` | #12917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12925, #12926, #12942 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12927 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=15, Si<=0.9) [RHS<=0.9]` | #12928, #12930, #12970 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #13022 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #13023, #13027, #13031, #13033, #13035, #13037, #13042, #13051, #13072, #13075, #13077, #13080, #13082, #13086, #13094, #13096, #13099, #13100, #13101, #13102, #13104, #13110, #13115, #13119, #13129, #13138, #13143, #13144, #13162, #13167, #13168, #13169, #13172, #13174, #13175, #13176, #13181, #13182, #13183, #13185, #13186, #13188, #13191, #13199, #13201, #13212, #13223, #13224, #13227, #13228, #13229, #13236, #13237, #13238, #13240, #13241, #13242, #13249, #13260, #13261, #13262, #13264, #13266, #13267, #13271, #13282, #13286, #13291, #13307, #13317, #13318, #13345, #13346, #13356, #13371, #13395, #13398, #13399, #13405, #13407, #13410, #13448, #13466, #13470, #13472, #13481, #13482, #13486, #13497, #13500, #13511, #13512, #13513, #13514, #13515, #13518, #13522, #13526, #13527, #13528, #13532, #13546, #13555, #13558, #13560, #13561, #13562, #13568, #13571, #13572, #13577, #13579, #13581 | condizione ridondante × 101; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13029, #13048, #13049, #13087, #13114, #13116, #13121, #13126, #13131, #13132, #13230, #13253, #13256, #13259, #13484, #13485, #13488, #13496 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13050, #13052 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13120, #13254, #13255 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13030, #13044, #13140, #13141, #13155, #13159, #13161, #13180, #13245, #13251, #13257, #13334, #13340, #13351, #13427, #13435, #13483, #13548 | condizione ridondante × 18 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13036, #13038, #13039, #13047, #13070, #13073, #13074, #13076, #13083, #13091, #13117, #13118, #13122, #13123, #13124, #13125, #13127, #13128, #13130, #13133, #13134, #13158, #13179, #13205, #13210, #13211, #13215, #13222, #13272, #13274, #13275, #13276, #13299, #13300, #13302, #13312, #13313, #13315, #13316, #13344, #13363, #13383, #13439, #13487, #13489, #13491, #13499, #13502, #13554, #13556, #13557, #13559, #13576 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.8 | #13506 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.8]` | #13040, #13041, #13189, #13498, #13508, #13516 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13187 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #13045, #13190, #13192 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13150 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.8]` | #13046 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13053 `K <- (Al<=1.3, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.8]` | #13056, #13085, #13232, #13347, #13421, #13423, #13424, #13461, #13493, #13494, #13501, #13524, #13525 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13064, #13065, #13106, #13146, #13149, #13157, #13160, #13164, #13177, #13204, #13209, #13243, #13244, #13246, #13247, #13290, #13335, #13336, #13349, #13350, #13425, #13426, #13428, #13433, #13434, #13436, #13437, #13438, #13440, #13457, #13490, #13544, #13545 | condizione ridondante × 24; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13152 `K <- (Al<=0.8, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13055, #13066, #13135, #13156, #13208, #13219, #13220, #13221, #13339, #13341, #13342, #13343, #13459, #13460, #13462 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13060, #13061, #13062, #13063, #13103, #13136, #13163, #13195, #13226, #13269, #13270, #13389, #13390, #13391, #13397, #13523, #13550, #13552, #13553, #13582, #13583 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13067 `K <- (Al<=1.1, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #13402, #13411 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13105 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #13068, #13137, #13193, #13194, #13348, #13414, #13416 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13376 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13367, #13463 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13368, #13369 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13263, #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13413, #13574 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13563, #13564, #13566, #13567 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13097, #13139, #13233, #13235, #13292, #13387, #13471, #13476, #13507, #13517, #13519, #13536, #13565 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13452, #13453, #13495 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13148 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #13451 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13151 `K <- (Al<=1.1, Ba<=0, ID<=7, Mg<=1.3) [RHS<=0.8]` | #13207, #13337, #13338 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13154 `K <- (Al<=0.8, Ba<=0, ID<=3, Mg<=1.5) [RHS<=0.8]` | #13430, #13431 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13248 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #13165 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13327 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=1.3) [RHS<=0.8]` | #13166, #13202, #13214, #13301, #13373, #13458 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13250 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1, Si<=1.4) [RHS<=0.8]` | #13178, #13252, #13258, #13492 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13196 `K <- (Ba<=0, Ca<=2, Mg<=1.3, Si<=0.1, Type<=3) [RHS<=0.8]` | #13469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13280, #13441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13213 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #13203, #13216, #13314, #13370, #13372, #13379, #13419, #13464, #13503, #13504 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13206 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #13364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13217 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #13303, #13374, #13377, #13382 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13375, #13378 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13234, #13294, #13475 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13319, #13320, #13322, #13325, #13358, #13359, #13360, #13365, #13465 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13285, #13429, #13455 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13333, #13415, #13477, #13538, #13539 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13289 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=13, Type<=0) [RHS<=0.8]` | #13450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13296 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13297 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13306, #13308, #13310, #13311, #13384 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13298 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3) [RHS<=0.8]` | #13355, #13361 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13304 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13305 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=0.8, Si<=1) [RHS<=0.8]` | #13309, #13353 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13321 `K <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13323, #13352, #13354, #13385, #13386, #13420 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13366 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13380, #13534 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13400 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Si<=1.5, Type<=3) [RHS<=0.8]` | #13401, #13406, #13408, #13409 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13449 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Si<=1.1) [RHS<=0.8]` | #13468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13585, #13586, #13587, #13588, #13622, #13629, #13631, #13647, #13684, #13685, #13740, #13750, #13751, #13789, #13790, #13793, #13794, #13795, #13796, #13888, #13889, #13900, #13901, #13949, #13950, #13967, #14003, #14004, #14005, #14007, #14077, #14078, #14119, #14135, #14191, #14195, #14198, #14239, #14242, #14280 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13590, #13591, #13592, #13593, #13594, #13606, #13607, #13608, #13609, #13610, #13611, #13615, #13624, #13626, #13630, #13633, #13636, #13637, #13641, #13657, #13658, #13660, #13666, #13668, #13669, #13687, #13691, #13693, #13694, #13696, #13700, #13701, #13702, #13703, #13706, #13708, #13709, #13710, #13711, #13715, #13716, #13718, #13719, #13720, #13721, #13722, #13731, #13734, #13742, #13743, #13745, #13762, #13763, #13764, #13765, #13766, #13769, #13781, #13783, #13786, #13787, #13792, #13797, #13798, #13799, #13800, #13801, #13802, #13803, #13804, #13805, #13806, #13807, #13808, #13809, #13815, #13817, #13823, #13825, #13826, #13827, #13830, #13833, #13840, #13841, #13848, #13849, #13850, #13851, #13870, #13875, #13877, #13878, #13880, #13882, #13887, #13890, #13891, #13892, #13893, #13894, #13896, #13897, #13909, #13911, #13912, #13921, #13923, #13925, #13926, #13928, #13929, #13930, #13932, #13933, #13948, #13952, #13954, #13958, #13959, #13960, #13981, #13984, #13985, #13986, #13987, #13989, #13990, #13997, #14000, #14006, #14009, #14010, #14011, #14015, #14017, #14019, #14020, #14022, #14023, #14026, #14036, #14037, #14038, #14039, #14040, #14042, #14059, #14060, #14069, #14070, #14071, #14080, #14084, #14091, #14093, #14094, #14095, #14099, #14100, #14101, #14106, #14109, #14113, #14114, #14115, #14121, #14122, #14125, #14127, #14128, #14129, #14130, #14131, #14132, #14133, #14134, #14136, #14137, #14139, #14140, #14141, #14143, #14160, #14167, #14176, #14178, #14196, #14206, #14217, #14218, #14221, #14226, #14229, #14232, #14237, #14238, #14241, #14248, #14252, #14258, #14260, #14261, #14268, #14275, #14276, #14283, #14292, #14293, #14294, #14302, #14303, #14304, #14312, #14322, #14328 | condizione ridondante × 214; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13820 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=1.5) [RHS<=0.7]` | #13595, #13659, #13692, #13767, #13898, #14044, #14052, #14092, #14102 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13819 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.5) [RHS<=0.7]` | #13597, #13599, #13876, #14145 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13612, #13619, #13667, #13725, #13732, #13733, #13773, #13905, #13906, #13908, #13910, #13931, #14041, #14158, #14166, #14169, #14236, #14265, #14266, #14269, #14277, #14284, #14285, #14289, #14295 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13613, #13628, #13676, #13677, #13679, #13749, #13753, #13782, #13895, #13970, #13972, #13978, #13980, #13995, #14025, #14046, #14081, #14082, #14098, #14153, #14192, #14193, #14254, #14298 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.7 | #13963 `K <- (Al<=0.1, Ba<=0, Mg<=1.3, Na<=1.5) [RHS<=0.7]` | #13614, #13726, #13999 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13618, #13724, #13727, #13728, #13729, #13770, #13772, #13939, #13998, #14112 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13617, #13730, #13771 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13654, #13678, #13755, #13785, #13854, #13902, #13903, #13945, #13951, #13975, #14050, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14255, #14256, #14299 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13625 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.7]` | #13904, #13982, #13983 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13627 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #13632, #13791, #14035 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #13648, #14085, #14087, #14088, #14231, #14319 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13649, #13788, #13816, #13953, #13979, #14027, #14049, #14123, #14187, #14317 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13650, #13651, #13681, #13682, #13968, #14086, #14089, #14279, #14281 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13747 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #13652, #13653, #14318 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13673, #13738, #13739, #13969, #13971, #13974, #13977, #14045, #14184 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13674 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #13672, #13855, #13973, #13976, #14185, #14188, #14189 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14079, #14149, #14259, #14297 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707, #13927, #14288, #14315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13736, #13919 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13737, #14243 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13752 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=1.1, Type<=4) [RHS<=0.7]` | #14157, #14168, #14208, #14209, #14210, #14240 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13768 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13774, #13777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13837, #13839, #13856, #13879, #13886, #13937, #13943, #14117, #14118, #14286 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13858 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #13857, #13861, #13862 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13859 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14155 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13907, #14159, #14163, #14164, #14165, #14177, #14183, #14205 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13955, #13956, #13957, #14212 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13994 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #14108 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14148 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=13, Type<=0) [RHS<=0.7]` | #14272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14161 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.7]` | #14162, #14170, #14171, #14173, #14175, #14211 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14172 `K <- (Al<=1.5, Ba<=0, Mg<=0.2, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #14204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14174 `K <- (Al<=1.5, Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #14203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14179 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.3) [RHS<=0.7]` | #14213 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14182 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14180, #14214 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14181 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.7]` | #14215 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14197 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14263, #14264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14246 `K <- (Al<=1, Ba<=0, Mg<=0.1, Si<=1.5, Type<=0) [RHS<=0.7]` | #14199, #14247 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14200 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #14201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14332 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #14329, #14330, #14349, #14350, #14351, #14352, #14353, #14356, #14357, #14358, #14359, #14360, #14361, #14362, #14363, #14364, #14365, #14366, #14368, #14369, #14370, #14373, #14377, #14378, #14380, #14382, #14383, #14386, #14391, #14401, #14402, #14412, #14414, #14422, #14426, #14427, #14429, #14430, #14433, #14434, #14436, #14441, #14454, #14456, #14458, #14460, #14465, #14473, #14479, #14480, #14481, #14482, #14483, #14495, #14496, #14497, #14499, #14500, #14502, #14503, #14505, #14506, #14509, #14510, #14511, #14512, #14513, #14514, #14516, #14517, #14522, #14531, #14535, #14540, #14541, #14542, #14545, #14546, #14548, #14549, #14551, #14552, #14553, #14556, #14569, #14570, #14571, #14574, #14575, #14576, #14593, #14595, #14599, #14624, #14626, #14629, #14633, #14634, #14638, #14639, #14640, #14641, #14642, #14643, #14644, #14645, #14646, #14647, #14648, #14650, #14651, #14652, #14653, #14654, #14656, #14657, #14658, #14661, #14662, #14663, #14664, #14665, #14666, #14667, #14669, #14670, #14671, #14673, #14675, #14676, #14677, #14679, #14680, #14681, #14682, #14684, #14685, #14687, #14688, #14695, #14696, #14698, #14699, #14700, #14701, #14702, #14704, #14708, #14710, #14724, #14727, #14728, #14733, #14734, #14744, #14745, #14746, #14747, #14748, #14749, #14750, #14751, #14752, #14753, #14754, #14757, #14758, #14759, #14760, #14763, #14764, #14766, #14767, #14768, #14770, #14777, #14778, #14779, #14780, #14781, #14783, #14784, #14787, #14792, #14794, #14805, #14811, #14814, #14826, #14827, #14829, #14830, #14831, #14832, #14833, #14834, #14836, #14837, #14838, #14839, #14840, #14841, #14842, #14843, #14844, #14850, #14851, #14854, #14867, #14868, #14869, #14870, #14871, #14872, #14876, #14877, #14878, #14881, #14883, #14885, #14888, #14889, #14890, #14891, #14896, #14898, #14899, #14900, #14903, #14904, #14906, #14908, #14909, #14923, #14930, #14941, #14954, #14955, #14956, #14957, #14958, #14959, #14960, #14961, #14962, #14963, #14964, #14965, #14966, #14967, #14968, #14969, #14970, #14975, #14991, #14992, #14993, #14994, #14995, #14996, #14997, #14998, #15000, #15001, #15002, #15003, #15004, #15005, #15006, #15007, #15025, #15027, #15031, #15033, #15043, #15060, #15073, #15083, #15084, #15089, #15101, #15122, #15123, #15125, #15130, #15152, #15155, #15157, #15158, #15163, #15171, #15172, #15173, #15174, #15175, #15176, #15180, #15181, #15192, #15193, #15194, #15195, #15196, #15197, #15198, #15206, #15209, #15210, #15211, #15212, #15213, #15214, #15215, #15216, #15217, #15218, #15219, #15220, #15221, #15222, #15229, #15232, #15245, #15246, #15247, #15248, #15249, #15250, #15255, #15261, #15268, #15274, #15276, #15280, #15282, #15287, #15291, #15292, #15296, #15297, #15298, #15300, #15308, #15309, #15310, #15312, #15313, #15314, #15315, #15316, #15317, #15318, #15319, #15320, #15321, #15322, #15324, #15332, #15334, #15338, #15339, #15340, #15347, #15348, #15352, #15353, #15354, #15356, #15357, #15359, #15363, #15368, #15370, #15371, #15372, #15374, #15377, #15386 | condizione ridondante × 372; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14442 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14340, #14729, #15202 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15074, #15203 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14346, #14347, #14515, #14558, #14579, #14596, #14597, #14598, #14600, #14720, #14743, #14755, #14761, #14762, #14765, #14769, #14847, #14848, #15022, #15029, #15056, #15225, #15227, #15228, #15275, #15278, #15293, #15294, #15295 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14376 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #14396, #14399, #14400, #14408, #14413, #14415, #14477, #14538, #14539, #14609, #14689, #14705, #14706, #14771, #14816, #14821, #14822, #14823, #14824, #14825, #14828, #14835, #14845, #14846, #14893, #14895, #14897, #14945, #14953, #15013, #15014, #15015, #15020, #15106, #15110, #15120, #15121, #15169, #15170, #15183, #15190, #15191 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14390 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14393, #14394, #14397, #14406, #14411, #14586, #14717, #15086, #15087, #15135, #15182 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14410, #14550, #14738, #14817, #14818, #15184, #15189 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14398, #15016, #15018 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14404 `K <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.2, Na<=0.9, Si<=1.5) [RHS<=0.6]` | #14405, #14407, #14409, #14416, #14735, #14736, #14737, #15185, #15186, #15187 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14584, #14590, #14721, #14723 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #15011, #15019, #15023, #15028 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14446, #14468, #14469, #14472, #15365 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447, #15081, #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14467 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14789, #14873, #14874, #14875, #15062, #15364 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #15038, #15039, #15301, #15302, #15303, #15305, #15306, #15307 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14508, #14804, #14808, #14809, #14925, #14927, #15050, #15085, #15094 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #15098, #15376 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14703, #15021 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14591, #14812, #14820, #14918, #15008, #15024, #15105, #15109, #15116, #15117, #15119, #15126, #15167, #15178, #15267 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14601, #15366 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14604, #14605, #14606, #14607 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14785, #14786 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15199 `K <- (Al<=0.9, Ba<=0, Na<=0, Si<=1.5) [RHS<=0.6]` | #14691, #15200 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14707 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=4, Si<=1.5) [RHS<=0.6]` | #15161, #15378, #15385 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14714 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #14715, #14716, #14719, #15009, #15010, #15012, #15017, #15044, #15045, #15046, #15047, #15133, #15134, #15136, #15137 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #14718 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.5, Type<=4) [RHS<=0.6]` | #14722, #14942, #15036, #15091 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14731 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #14788, #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14928 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #14944, #14985 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14929 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=0.6]` | #14951, #14983 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14933 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14950, #14984 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14939, #14943, #14946, #14947, #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14936 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #14938, #14952, #14973, #15037 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14937 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #14971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15259 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #14949, #15304 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14974 `K <- (Al<=0.4, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.5) [RHS<=0.6]` | #14972, #15040 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15030 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #15108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15104 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #15057, #15260 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15061 `K <- (Al<=1.4, Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #15071, #15072, #15075 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15065 `K <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=1.5, Type<=3) [RHS<=0.6]` | #15076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15394, #15396, #15397, #15398, #15404, #15414, #15415, #15416, #15420, #15424, #15428, #15429, #15430, #15433, #15434, #15437, #15438, #15441, #15443, #15448, #15453, #15454, #15457, #15462, #15463, #15465, #15474, #15488, #15489, #15495, #15496, #15497, #15499, #15520, #15522, #15528, #15531, #15532, #15533, #15537, #15538, #15539, #15545, #15547, #15552, #15570, #15591, #15599, #15600, #15603, #15606, #15611, #15612, #15613, #15614, #15615, #15618, #15619, #15621, #15624, #15625, #15629, #15630, #15632, #15635, #15637, #15647, #15648, #15653, #15654, #15656 | condizione ridondante × 71 |
| RHS=K, soglia 0.5 | #15622 `K <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15686 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #15687, #15690, #15691, #15701, #15702, #15725, #15757, #15760, #15766 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #15907 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15891, #15897, #15898, #15900, #15909, #15916, #15917, #15918, #15932, #15958, #15983, #16007, #16008, #16009, #16016, #16020, #16022, #16031, #16032 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16051, #16052, #16053, #16058, #16060, #16075, #16078, #16079, #16082, #16084, #16093, #16096, #16098, #16099, #16102, #16105, #16109, #16113, #16115, #16119, #16122, #16123, #16137, #16138, #16139, #16142, #16151, #16163, #16190, #16236, #16237, #16238, #16242, #16245, #16252, #16259, #16272 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 3 | #24510 `Ba <- (Type<=15) [RHS<=3]` | #24502, #24504, #24505, #24506, #24507, #24508 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24565 `Ba <- (Al<=0, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24516, #24643, #24704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24598, #24642 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24624, #24659, #24722, #24821, #24845, #24866, #24895, #24938, #24941 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24523, #24524, #24525, #24530, #24531, #24533, #24534, #24678, #24843, #24848, #24887, #24898 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24529, #24627, #24635, #24706, #24790, #24819, #24837, #24868, #24885, #24886, #24908, #24911, #24934, #24958 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24532, #24603, #24820 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637, #24932 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24730, #24899 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24547, #24636, #24930 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24543, #24680, #24739, #24857, #24909, #24933 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24641, #24905 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24833, #24907 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24830 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #24550, #24552, #24679, #24873, #24878, #24879, #24880 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24551 `Ba <- (Ca<=3, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=2]` | #24681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24605, #24688, #24693, #24694, #24696, #24825, #24906, #24913 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24718 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24827 `Ba <- (K<=1.2, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24566 `Ba <- (Al<=0.3, K<=0.8, Na<=1.4, Si<=1.5, Type<=3) [RHS<=2]` | #24582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24701 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24568 `Ba <- (Al<=0.5, K<=0.8, Na<=1.5, Si<=0.6, Type<=3) [RHS<=2]` | #24578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24703, #24769 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24570, #24711 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24572 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.5, Type<=3) [RHS<=2]` | #24581, #24584, #24585, #24791, #24794 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24712 `Ba <- (Al<=0.1, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24573 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24775 `Ba <- (K<=1.2, Na<=0.6, Si<=1.4, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24669, #24717, #24780, #24865 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24770 `Ba <- (K<=1.3, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24592 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24579 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #24662, #24792 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24779 `Ba <- (K<=1.3, Na<=0.3, Si<=1.4, Type<=4) [RHS<=2]` | #24586 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24864 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24590 `Ba <- (Al<=0.6, K<=1.3, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24597 `Ba <- (Al<=0.7, K<=1.3, Na<=1.5, Si<=0.1, Type<=3) [RHS<=2]` | #24591, #24596 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24593 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #24666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24594 `Ba <- (Al<=0.3, K<=0.8, Na<=1.5, Si<=0.3, Type<=4) [RHS<=2]` | #24676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24600, #24757 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24787 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24601, #24606, #24808, #24817 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24774 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24608, #24656, #24773, #24945 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24610, #24803 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24728, #24786 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24847 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.5) [RHS<=2]` | #24612, #24616, #24861, #24929, #24935 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24614, #24629, #24631, #24828, #24829, #24834, #24875 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24615 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24670, #24755 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24765 `Ba <- (K<=0.7, Na<=1.5, Si<=1.5, Type<=1) [RHS<=2]` | #24630 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24639 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24640 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24644, #24920 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24645, #24647, #24832, #24921 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24649 `Ba <- (Al<=0.3, Ca<=1, K<=0.9, Na<=1, Si<=0.5) [RHS<=2]` | #24671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24650 `Ba <- (Al<=0.4, Ca<=1, K<=0.9, Na<=1, Si<=0.3) [RHS<=2]` | #24672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24654, #24783 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24781 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24661, #24683 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24665 `Ba <- (Al<=0.6, Ca<=2, Na<=1.5, Si<=0.1, Type<=4) [RHS<=2]` | #24668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24667 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24674 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24776 `Ba <- (K<=1.1, Na<=0.8, Si<=1.5, Type<=4) [RHS<=2]` | #24675, #24714 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24690, #24691, #24740, #24789, #24910 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24695, #24877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24702 `Ba <- (Al<=1, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24746 `Ba <- (Al<=0.2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #24705, #24741, #24748 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24707 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #24709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24715, #24772 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24784 `Ba <- (K<=0.7, Na<=1.3, Si<=1.5, Type<=4) [RHS<=2]` | #24716, #24767 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24723 `Ba <- (Na<=1.5, Si<=0, Type<=4) [RHS<=2]` | #24917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24881 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24729 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #24903 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24763, #24842, #24884, #24892, #24926 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24736 `Ba <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=2]` | #24812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24738, #24749, #24750, #24844 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24859 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #24762, #24854 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24785, #24852 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24874 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24876, #24882, #24959 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24862 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24870 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #24897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24888 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24890 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24947 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25611, #25920 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25740, #25802 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #24965, #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226, #25232 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25023, #25076, #25082, #25085, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25726, #25728, #25788 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25254, #25476, #25515, #25569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #24971, #25108, #25473, #25483, #25878, #25881 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #24991, #24996, #25118, #25245, #25423, #25694, #25699, #25887 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25112 `Ba <- (Al<=0.8, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24974, #25115, #25886 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24976 `Ba <- (Al<=0.6, ID<=15, K<=1.3, Si<=0.9, Type<=0) [RHS<=1]` | #25157 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #24977, #25147 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #25716 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25715 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25328, #25463, #25549, #25553, #25572, #25588, #25761 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #24990, #25700, #25776 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25010, #25104, #25420, #25687, #25691, #25695, #25696 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25258, #25543, #25692, #25807 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25456, #25457 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25004, #25369, #25857, #25858, #25863, #25884 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25368, #25512, #25529 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25688 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=1, Na<=0.6) [RHS<=1]` | #25006, #25136, #25424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25690 `Ba <- (Al<=0.6, ID<=11, K<=1.3, Mg<=1, Na<=0.5) [RHS<=1]` | #25007, #25060, #25565 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25545 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #25008, #25009, #25134, #25259, #25422, #25566, #25570, #25693, #25697, #25698, #25885 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25307 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25017 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #25094, #25777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25625, #25724, #25730 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25155, #25428 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25138, #25139, #25140, #25426, #25427 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25795 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #25028, #25050, #25161, #25527, #25897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25030 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=1]` | #25315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25032 `Ba <- (Ca<=2, Mg<=1.5, Na<=1, Si<=0.1) [RHS<=1]` | #25167, #25902 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25035 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #25320, #25448 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25036, #25521, #25848 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25039 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25824, #25831 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043, #25814 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25044 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #25939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25621, #25729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25354, #25587, #25589 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25335, #25523 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25052 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #25574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25053, #25056, #25324, #25465, #25573, #25752, #25753, #25754, #25918, #25938 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25091, #25092, #25524, #25583 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25470 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1) [RHS<=1]` | #25059, #25233, #25492 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25475 `Ba <- (Al<=0.7, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064, #25502 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25873 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25490 `Ba <- (Al<=0.5, ID<=11, Na<=0.2, Si<=1.4) [RHS<=1]` | #25068, #25244, #25249, #25262, #25291, #25493, #25544 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25538 `Ba <- (Ca<=2, ID<=15, K<=0.7, Na<=0.1) [RHS<=1]` | #25069, #25264, #25292, #25479, #25487, #25617 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25070 `Ba <- (Al<=1.3, ID<=15, K<=1.3, Na<=0.8, Si<=0.2) [RHS<=1]` | #25531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25584 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25074 `Ba <- (Al<=1, K<=1.3, Na<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #25230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25725 `Ba <- (Al<=0.6, K<=1.3, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #25077, #25125 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25089, #25090, #25464 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25471, #25877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25494, #25496 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25689, #25775, #25879, #25888 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25103 `Ba <- (Al<=0.8, ID<=8, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25116, #25250, #25491, #25567, #25880 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25243, #25247, #25370, #25372, #25511, #25882 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25525 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25373 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1.5, Si<=1.5) [RHS<=1]` | #25128, #25235, #25371 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25131 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0.3, Si<=1) [RHS<=1]` | #25130, #25132 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25133 `Ba <- (Al<=1.3, ID<=15, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25293 `Ba <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25156 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #25141, #25514, #25801 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25927, #25929, #25930, #25933, #25941 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25146 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25149 `Ba <- (Al<=0.1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25248, #25488, #25498, #25610, #25924 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25152 `Ba <- (Ca<=2, ID<=15, K<=0.4, Si<=0.2) [RHS<=1]` | #25870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25158 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25160 `Ba <- (Al<=0.6, K<=1.3, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25163, #25164, #25165, #25177, #25735, #25799, #25867, #25915 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25176 `Ba <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25166, #25810 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25169 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.5, Na<=1.4, Si<=0.1) [RHS<=1]` | #25168, #25180, #25903, #25904 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25447 `Ba <- (Al<=0.2, Ca<=2, Mg<=1.5, Si<=0.2) [RHS<=1]` | #25170, #25323, #25909 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25326 `Ba <- (Al<=0.4, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25172 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25898 `Ba <- (Al<=0.6, Ca<=3, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25181, #25901 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25188 `Ba <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.4) [RHS<=1]` | #25190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25418 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25591 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #25194, #25762, #25763, #25781, #25821 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25234 `Ba <- (Al<=0.5, Ca<=3, ID<=9, Na<=0.5, Si<=1.5) [RHS<=1]` | #25239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25251 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25240, #25613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25482 `Ba <- (Al<=0.1, ID<=11, Na<=0.5, Si<=1.4) [RHS<=1]` | #25241, #25242, #25615, #25679, #25680 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252, #25800 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25255 `Ba <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #25263, #25474, #25480, #25532, #25568 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25274, #25290, #25466, #25609, #25932, #25943 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25275 `Ba <- (K<=1.3, Mg<=1.5, Si<=0, Type<=1) [RHS<=1]` | #25288, #25289 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25604 `Ba <- (K<=0.3, Na<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25279, #25282, #25284, #25285, #25302, #25309 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25280 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.5, Type<=0) [RHS<=1]` | #25304, #25305, #25306 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25311 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #25281 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25286 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #25287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25739 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25294, #25855 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25300 `Ba <- (Al<=1, K<=1.3, Mg<=0.4, Na<=0.4, Si<=0.4, Type<=4) [RHS<=1]` | #25301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25376 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #25331, #25576, #25607 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25357 `Ba <- (Al<=0.6, Ca<=1, K<=0.8, Na<=0.6, Si<=0.4) [RHS<=1]` | #25358, #25365, #25419, #25675 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25452 `Ba <- (Al<=0.3, K<=0, Type<=0) [RHS<=1]` | #25366, #25528 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25786 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #25417 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25750 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #25432 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25445, #25446, #25631, #25834, #25845, #25906 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25717 `Ba <- (ID<=8, K<=0.1, Mg<=1.5) [RHS<=1]` | #25455, #25557 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25854 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25500 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25510, #25874 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25618 `Ba <- (Al<=1.3, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25530, #25542, #25614, #25616, #25678 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25619 `Ba <- (Al<=1.3, ID<=10, K<=0.1, Na<=1.4) [RHS<=1]` | #25540, #25620, #25681, #25860, #25862 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25541, #25861 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25805 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25581 `Ba <- (Al<=1.3, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #25661 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25704 `Ba <- (Al<=0.8, ID<=15, Si<=0.1) [RHS<=1]` | #25869 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25806 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25749 `Ba <- (ID<=8, K<=0.1, Na<=1.5) [RHS<=1]` | #25796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25851 `Ba <- (Al<=0.8, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25935 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25936, #25937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26148 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=0]` | #25948, #25949, #25953, #26026, #26027, #26028, #26029, #26054, #26057, #26059, #26060, #26068, #26099, #26100, #26101, #26102, #26103, #26106, #26157, #26158, #26160, #26231, #26232, #26237, #26262 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25950, #25951, #25952, #25967, #26034, #26055, #26058, #26061, #26105, #26121, #26159, #26178, #26183, #26249, #26250, #26251, #26254, #26264 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #25988, #26003, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25971, #25972, #25975, #25977, #25979, #25981, #25987, #25992, #25993, #25994, #25997, #26002, #26018, #26019, #26025, #26031, #26041, #26042, #26043, #26046, #26047, #26048, #26049, #26050, #26069, #26073, #26079, #26080, #26081, #26083, #26084, #26089, #26107, #26127, #26128, #26145, #26149, #26167, #26176, #26181, #26182, #26219, #26233, #26267, #26271 | condizione ridondante × 46 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26115, #26117, #26118, #26126, #26130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26146, #26147 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #26030, #26032, #26040, #26242, #26243, #26252 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #26052, #26074, #26154, #26228, #26229 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26207 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #26053, #26208, #26230 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #26281 `Fe <- (Type<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26279 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26283, #26339, #26469, #26470, #26488, #26576, #26577 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26393, #26423, #26435, #26476, #26477, #26520 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424, #26494 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26287, #26522, #26604, #26609 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26326 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #26291, #26295, #26314, #26330, #26331, #26449 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26327 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #26292, #26315, #26332 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26510, #26537, #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26360, #26379, #26405, #26437, #26441, #26497, #26527 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26593 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26365, #26563, #26612 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26329, #26335, #26406, #26414, #26417, #26418, #26419, #26446, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 20 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26305, #26338, #26340, #26346, #26367, #26460, #26461, #26471, #26513, #26515, #26556 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26306 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #26412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26311, #26337, #26394, #26426, #26462, #26501, #26517, #26536 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26617 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #26316, #26351 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26478 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #26322 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26598 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #26334 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26388, #26390, #26416, #26473, #26483, #26525, #26530, #26532, #26533, #26567, #26569, #26596 | condizione ridondante × 14 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26347, #26348, #26370, #26546, #26547, #26555, #26557, #26614 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26350 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #26428, #26551 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26353, #26356, #26373, #26376, #26377, #26386, #26420, #26505, #26506, #26507, #26531, #26560, #26564, #26565, #26568, #26572, #26589, #26590, #26591, #26592 | condizione ridondante × 20 |
| RHS=Fe, soglia 0 | #26368 `Fe <- (Ca<=2, ID<=9, Na<=1.1, Si<=0.5) [RHS<=0]` | #26451, #26518 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550, #26610 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26371 `Fe <- (Al<=0.2, Mg<=1.5, Type<=1) [RHS<=0]` | #26425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26455, #26499 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26378 `Fe <- (Al<=0.7, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #26541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26381, #26421, #26422, #26573 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26448, #26450, #26463, #26481, #26559, #26566, #26571, #26597 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26496, #26498, #26500, #26516, #26613 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26583 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26485, #26487 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26430 `Fe <- (Al<=0.3, ID<=9, Na<=1.2, Si<=1.5) [RHS<=0]` | #26431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26432, #26433, #26511, #26542, #26543, #26544, #26545, #26603, #26605 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509, #26599, #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26553, #26581 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26459 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #26457, #26552, #26580, #26582 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26489 `Fe <- (Al<=0.4, ID<=15, Si<=0.2) [RHS<=0]` | #26490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26624, #26625, #26626 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26639, #26640, #26642, #26643, #26645 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26674 `Type <- (Al<=0.5, ID<=15, Na<=0.3) [RHS<=2]` | #26675, #26768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26689, #26702, #26717, #26718, #26720, #26737, #26743, #26754, #26756 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26693 `Type <- (Al<=0, Ca<=3, Na<=0.1, Si<=0.1) [RHS<=2]` | #26692, #26698, #26705, #26755, #26758, #26759 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26764, #26765 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26734 `Type <- (ID<=15, K<=0.1) [RHS<=2]` | #26746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26774 `Type <- (Al<=0.8, ID<=3, Na<=1.5) [RHS<=1]` | #26775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26778, #26806, #26820, #26830, #26853, #26859, #26924, #26965, #26967, #26981, #27007, #27072, #27074, #27085, #27099 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26966, #26972, #26982, #26996, #27004, #27073, #27080, #27089 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26779 `Type <- (Al<=1.5, ID<=2, Na<=1.4) [RHS<=1]` | #26964, #26980, #27071, #27088 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26780, #26968, #26983, #27006, #27075 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26861, #27060, #27082 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26832, #26837, #26843, #26855, #26858, #26880, #26881, #26920, #26929, #26935, #26954, #27012 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26791, #26811, #27106 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26792, #26805, #27020 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26927 `Type <- (Al<=0.5, ID<=14, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26793, #26809, #26872, #26873, #26887, #26992, #26993, #27027, #27046, #27061, #27105 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26802 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26919 `Type <- (ID<=15, K<=0.4, Mg<=0.5) [RHS<=1]` | #26796, #26803 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26800 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #26812, #26893, #26997, #27000, #27086, #27087, #27108 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26804 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #26850, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26810 `Type <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26822, #26856, #26931 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26813 `Type <- (Ca<=1, ID<=15, Mg<=1.1, Na<=1.5) [RHS<=1]` | #26815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26825, #26833, #26836, #26847, #26857, #26930, #26936, #26956, #26988, #26989, #26991, #27062, #27065 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26817 `Type <- (ID<=15, Mg<=1.5, Na<=0.2, Si<=0.9) [RHS<=1]` | #26831, #26890 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26944 `Type <- (ID<=7, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26818, #26840, #26900, #26905, #26975, #27003, #27005, #27029, #27040, #27079, #27081, #27092, #27093, #27102 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #26950, #27011, #27045 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26829, #26835, #26863, #26878, #26879, #26896, #26916, #26958, #26970, #27031, #27039, #27043 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26838 `Type <- (ID<=3, K<=0.3, Si<=1.4) [RHS<=1]` | #26963, #26995, #27033 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901, #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26939 `Type <- (Ca<=2, ID<=3, Mg<=1.5) [RHS<=1]` | #26845, #27018 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26860, #26870, #26986, #27017, #27057 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26864 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.5) [RHS<=1]` | #27083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26928, #26987 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #27019, #27068 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26891 `Type <- (Al<=0.3, ID<=13, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26889, #26892, #26894 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #26897, #26990, #27034, #27103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #27038, #27084 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26907 `Type <- (Ba<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #26908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26909, #27016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26917 `Type <- (Fe<=0, ID<=14, K<=1, Mg<=1.3) [RHS<=1]` | #26918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26921 `Type <- (ID<=3, K<=1, Mg<=1.5) [RHS<=1]` | #26943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26922 `Type <- (ID<=2, K<=1.4, Mg<=1) [RHS<=1]` | #26923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27104 `Type <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #26925, #27064 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26932, #27021 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26933 `Type <- (Al<=0.7, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=1]` | #27026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26940 `Type <- (Ca<=2, ID<=9, Mg<=1.4) [RHS<=1]` | #26941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26948 `Type <- (ID<=14, Mg<=1.3, Si<=1.4) [RHS<=1]` | #26947, #26949 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26957 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #26971, #27098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27063 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #27069, #27070 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27313, #27316, #27325, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27116, #27131, #27139, #27146, #27156, #27273, #27317, #27338, #27349, #27412, #27414, #27438 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27318, #27413, #27416, #27439 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27121 `Type <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #27287 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27122 `Type <- (Al<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0]` | #27288, #27305 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27434 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #27123 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27157, #27186, #27187, #27268, #27307, #27309, #27387, #27388, #27389 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160, #27271, #27274 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27336 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #27152, #27253, #27402, #27423 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27154, #27155, #27195, #27196, #27199, #27201, #27228, #27241, #27254, #27255, #27293, #27303, #27304, #27306, #27322, #27347, #27348, #27350, #27385, #27386, #27399, #27425, #27426, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 12 |
| RHS=Type, soglia 0 | #27270 `Type <- (Al<=0.3, ID<=5, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27267, #27272 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 24503 | `Ba <- (Na<=1.5) [RHS<=3]` | 656 |
| 24508 | `Ba <- (Fe<=15) [RHS<=3]` | 836 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 78.74%; il minimo è 78.74%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 21305 regole riduce il termine quadratico di circa **1.7 volte** ((27445/21305)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 19079 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_1/soglia_15/rfd_potate_glass_22_1_soglia_15.csv`
