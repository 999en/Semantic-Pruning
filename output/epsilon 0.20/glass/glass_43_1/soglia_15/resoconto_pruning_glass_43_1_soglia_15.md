# Potatura semantica delle RFD — glass_43_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_43_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 13882 |
| RFD rimosse | 13563 |
| Riduzione | 49.4% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 13882 |
| Cluster con più di una RFD | 3300 |
| Cluster da una sola RFD | 10582 |
| RFD con donor set vuoto (non fuse) | 8786 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.91x |

## Lettura del risultato

La riduzione è 49.4% (13563 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3300 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Al, soglia RHS=1.5. Cluster di 2 regole; rappresentante scelta: #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4681 | `Al <- (Ca<=1, K<=0.6, Mg<=0.2, Si<=1.5) [RHS<=1.5]` | 4 | 461 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4802 | `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | 3 | 469 | 0.0000 | 0.0000 | **rappresentante** |

La regola #4681 ha 4 attributi LHS contro 3 di #4802, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 46 regole; rappresentante scelta: #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 22936 | `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | 4 | 4 | 3.0000 | 0.0000 | **rappresentante** |
| 22938 | `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | 4 | 4 | 3.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 22946 | `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | 4 | 5 | 8.4000 | 0.2000 | sbilanciata (somma distanze 8.4000 contro 3.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #22936 ha la somma di distanze minima (3.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #22946 (8.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #12, #14, #15, #53, #105, #310, #349, #352 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #208 `Na <- (Al<=0.9, Ca<=0, Mg<=0.4, Si<=0.2) [RHS<=1.5]` | #19, #37, #56, #57, #58, #59, #60, #64, #65, #66, #67, #69, #70, #72, #75, #84, #86, #90, #97, #106, #107, #109, #118, #119, #123, #124, #126, #127, #130, #187, #190, #210, #232, #302, #303, #304, #305, #307, #309, #360 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374, #381 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #211 `Na <- (Al<=0.1, K<=0, Si<=1.5, Type<=0) [RHS<=1.5]` | #28, #196, #197, #213, #382 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #32, #33, #38, #237, #321, #380 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #36, #88, #89, #94, #146, #147, #308 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #245 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #39, #40, #42, #44, #136, #138, #140, #163, #167, #170, #177, #199, #204 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #266 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #269 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.5]` | #43, #270, #278 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #46, #173, #256, #258, #259, #273, #285 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #51, #141, #230, #276 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #338, #373 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #221 `Na <- (ID<=3, K<=0, Si<=0.3) [RHS<=1.5]` | #55, #83, #222, #223, #300, #351, #355 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #68, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #319 `Na <- (Al<=0.1, Mg<=0.1, Si<=1, Type<=0) [RHS<=1.5]` | #73 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #99, #337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #157, #265, #267, #339, #372 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #101 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.5]` | #214, #242, #243, #291 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #348, #358, #370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #134, #135, #169, #277 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #148, #172, #176, #203, #228, #257, #272 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #149 `Na <- (Ca<=1, Fe<=0, ID<=7, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #224, #226, #261 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #151, #274, #284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #153, #159, #161, #162, #264 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #164, #165, #247, #249, #250 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #166, #241, #340 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253, #350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #178 `Na <- (Al<=1, Ca<=1, ID<=7, Mg<=0.5, Si<=0.7) [RHS<=1.5]` | #286 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200, #248, #268 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #346 `Na <- (Al<=0.1, ID<=10, Mg<=0.5, Si<=1) [RHS<=1.5]` | #252 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #290 `Na <- (Al<=0.4, ID<=8, Si<=0.1) [RHS<=1.5]` | #292, #356, #357 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #427, #432, #553, #661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #393, #396, #418, #422, #425, #473, #526, #548, #549, #556, #621, #625, #626, #627, #628, #629, #630, #636, #642, #653, #654, #656, #657, #681, #682, #683, #684 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #397, #443, #463, #520, #550, #552 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #398, #402, #572, #573, #605 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #448 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #407, #409, #414, #440, #446, #476, #487, #488, #495, #496 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #408, #415, #447, #528, #561, #562, #563, #603, #612, #613, #614 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #410, #477 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #510 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=1.5) [RHS<=1.4]` | #429, #445, #483, #541, #551 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #544 `Na <- (Al<=0.8, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #433, #434, #437, #470, #490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #645 `Na <- (Al<=0.8, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.4]` | #436 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #439, #442, #474, #475, #479, #480, #481, #494, #547, #568, #618, #680 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #460 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #444, #455, #485, #543, #545, #555, #569 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453, #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #454 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=0.3, Si<=0.2) [RHS<=1.4]` | #461, #542, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #468, #666, #694 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #511 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #515, #517, #533, #536, #539, #576, #579, #582 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #514, #575, #581, #690, #696 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #529, #689, #700 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #546, #631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #559 `Na <- (Ca<=2, ID<=15, K<=0, Si<=0.1) [RHS<=1.4]` | #610 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #601, #665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #635 `Na <- (Al<=0.1, ID<=10, Mg<=0.6, Si<=1) [RHS<=1.4]` | #617, #633, #634 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691, #695 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #674, #675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #709, #846, #974, #975 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #710, #736, #745, #747, #748, #801, #828, #830, #831, #832, #833, #842, #843, #844, #850 | condizione ridondante × 15 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718, #770 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #719, #783 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #721, #722, #739, #749, #750 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #723, #784, #787 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #915 `Na <- (Al<=0.1, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #724, #753, #763, #774, #809, #847, #851, #852, #916, #921, #922, #938, #941, #942, #943, #945, #950, #954, #979, #980, #1005 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.3 | #951 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #836, #845 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #744 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=0.1, Si<=0.2) [RHS<=1.3]` | #755, #849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #932 `Na <- (Al<=0.1, K<=0, Mg<=0, Si<=0.9) [RHS<=1.3]` | #754, #829, #888 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #761, #955, #1021 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #798, #853, #928, #961, #968, #988, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #775, #776, #780, #840, #867, #868 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #827 `Na <- (Al<=0.1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #779, #786, #869 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #793, #794, #803, #804, #807, #816, #876, #877, #878, #886, #887, #890, #893, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1039 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802, #1007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #812, #823 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #819 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #814 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #820, #1009, #1011, #1020, #1025 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #825, #835, #939, #1004 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #826 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971, #989, #1023, #1024, #1038 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #967 `Na <- (Al<=0.4, Ca<=4, K<=0.1, Si<=0.1, Type<=2) [RHS<=1.3]` | #903, #904, #969, #970, #1002, #1016, #1019 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #1008, #1032, #1033 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #935 `Na <- (Al<=0.2, K<=0, Mg<=1, Si<=0.2) [RHS<=1.3]` | #1037 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1028 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1036 `Na <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1031 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1026 `Na <- (Al<=0, K<=0.3, Mg<=0.7, Si<=1.2, Type<=1) [RHS<=1.3]` | #1027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1299 `Na <- (Al<=0.1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1043, #1087, #1089, #1301 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1046, #1065, #1082, #1083, #1174, #1214, #1225, #1230, #1232, #1248, #1258, #1262, #1265 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1045, #1054, #1059, #1060, #1061, #1080, #1081, #1090, #1093, #1094, #1108, #1110, #1124, #1125, #1126, #1130, #1131, #1132, #1134, #1152, #1153, #1158, #1159, #1164, #1165, #1166, #1170, #1187, #1188, #1205, #1207, #1212, #1233, #1240, #1281, #1285, #1293, #1302, #1303, #1304 | condizione ridondante × 40 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1050, #1052, #1053, #1057, #1058, #1066, #1067, #1068, #1154, #1155, #1160, #1161, #1163, #1171, #1189, #1190, #1271, #1274, #1283, #1289, #1292, #1297, #1300, #1305, #1342 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1106, #1191, #1244, #1245, #1257, #1276, #1344, #1345, #1356 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1098, #1156, #1183, #1298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1074, #1104, #1157, #1311, #1312 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1079, #1219, #1267 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1148 `Na <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1088, #1119, #1168, #1331 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1091, #1332 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1099, #1107, #1173, #1213, #1229, #1254, #1260, #1261 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1330 `Na <- (Ca<=4, ID<=14, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1105, #1118 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1223, #1249, #1255, #1266, #1270, #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1268 `Na <- (Al<=0.1, ID<=3, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1127, #1128, #1162 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1208, #1235, #1318, #1320, #1338, #1353 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1181, #1199, #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1317, #1333, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1197 `Na <- (Ca<=2, ID<=2, Si<=0.2) [RHS<=1.2]` | #1273 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1222 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #1224, #1347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1343 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1269 `Na <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.2]` | #1295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1329 `Na <- (Al<=0, Ca<=2, Mg<=1, Si<=0.1) [RHS<=1.2]` | #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1349 `Na <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #1350, #1351 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1360, #1361, #1414, #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1358 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.1]` | #1459, #1461, #1462, #1475 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1359, #1413, #1448 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1362, #1425, #1428, #1443, #1450, #1453, #1454, #1463, #1469 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1363 `Na <- (Al<=0.5, ID<=14, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #1421, #1422, #1460, #1477 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1386, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 11 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1369, #1410, #1446, #1447, #1451 | sbilanciata × 5 |
| RHS=Na, soglia 1.1 | #1433 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #1371, #1401, #1411, #1415, #1444 | condizione ridondante × 5 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1495, #1496, #1497, #1502, #1507, #1509, #1514, #1515, #1522, #1531, #1533, #1537, #1538, #1541 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1493, #1499, #1513, #1521, #1534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1556, #1558, #1560, #1564, #1566, #1584, #1585, #1611, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1578, #1592, #1594 | condizione ridondante × 5 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1579 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1569, #1608 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1590 `Na <- (Al<=0.5, ID<=4, K<=0.3, Si<=0.1) [RHS<=0.9]` | #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1614 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1615, #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #1621 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #1631, #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656, #1660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1670 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #1679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1744 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #1710, #1711, #1717, #1718 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1829 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1831, #1833, #1834, #1877, #1880, #1881, #1883, #1906, #1960, #1961, #1969, #1971, #1988, #1989, #1992, #2027, #2028, #2029, #2035, #2054, #2055, #2056, #2059 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1832 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.5, Si<=1.1, Type<=3) [RHS<=1.5]` | #2030 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835, #1973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #1842, #1878, #1882, #2026, #2033, #2036, #2073, #2074, #2099, #2109, #2137 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1840, #1967, #2084 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1855, #1859, #1914, #1916, #2009 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1873 `Mg <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.2, Type<=1) [RHS<=1.5]` | #1879, #2075 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #1890, #1893, #1940, #2024, #2025, #2071, #2101, #2102, #2113, #2116 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1902, #1904, #1963, #1975, #1976, #1980, #1987, #1997, #2053 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1959 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1965, #1972, #2095 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1995 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915, #2069 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1924 `Mg <- (Al<=0.4, Ca<=1, ID<=10, Na<=0.3, Si<=0.1) [RHS<=1.5]` | #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1926 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936, #1943 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1974 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1954, #1956, #1984, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1955 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1, Si<=0) [RHS<=1.5]` | #2087 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2016, #2070 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #2127 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2063 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2078 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.9, Si<=1.5) [RHS<=1.5]` | #2072, #2096 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2082 `Mg <- (Al<=0, Ba<=0, Ca<=1, K<=0.3, Na<=1.5, Si<=1.2) [RHS<=1.5]` | #2088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2148, #2167, #2168, #2252, #2279, #2280 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2150 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=3) [RHS<=1.4]` | #2263, #2265 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2202 `Mg <- (Al<=0, Na<=0.2, Si<=0.3, Type<=1) [RHS<=1.4]` | #2155, #2172, #2214 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2171 `Mg <- (Al<=0, K<=0, Na<=0.4, Si<=1.1, Type<=2) [RHS<=1.4]` | #2289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2178, #2261 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2204 `Mg <- (Al<=1, Ca<=0, K<=0.2, Na<=0.4, Si<=0.2) [RHS<=1.4]` | #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2274 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2393, #2496, #2535, #2551 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2435 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.8, Si<=0) [RHS<=1.3]` | #2300, #2465 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2626 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.4, Si<=0) [RHS<=1.3]` | #2302, #2514, #2516 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2353, #2354, #2431, #2437, #2438, #2445, #2461, #2462, #2571, #2598 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2308, #2309, #2335, #2356, #2357, #2363, #2366, #2406, #2411, #2420, #2422, #2423, #2439, #2447, #2449, #2453, #2458, #2459, #2463, #2470, #2472, #2478, #2517, #2518, #2519, #2524, #2547, #2548, #2549, #2588 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 1.3 | #2319 `Mg <- (Al<=0, K<=0, Na<=0.4, Type<=2) [RHS<=1.3]` | #2338, #2410, #2454, #2522, #2531, #2562, #2564, #2573, #2594, #2600, #2627 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2333, #2358, #2419, #2444, #2538, #2541 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2485, #2621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2367, #2368, #2405, #2409, #2415, #2416, #2436, #2440, #2477, #2529, #2567, #2587, #2606, #2628 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2361, #2364, #2450, #2464, #2467, #2468, #2539 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2372 `Mg <- (Al<=0.8, Ca<=1, Na<=0.2, Si<=0) [RHS<=1.3]` | #2540 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2384, #2398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2385, #2389 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2387 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2390 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2391, #2590 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2401, #2486, #2507 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2479, #2487, #2493, #2557, #2612 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534, #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2610, #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2684, #2685 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2663 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #2648, #2671, #2679, #2681, #2702, #2708, #2710 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2711 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2686 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.7, Si<=1.2, Type<=4) [RHS<=1.2]` | #2690, #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2700 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #2701, #2703 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2777, #2781, #2844, #2845, #2855, #2856 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2805, #2807, #2824, #2853, #2871, #2880 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2942, #2944, #2947, #2960, #2965, #2968, #3012, #3035, #3082 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2956 `Mg <- (Al<=0.5, Ca<=0, K<=0.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #2957, #2958, #3033, #3039, #3043, #3044 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3017 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3019 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Na<=0.7) [RHS<=1]` | #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3128 `Mg <- (Al<=0, Ba<=1, Si<=0, Type<=2) [RHS<=0.9]` | #3126, #3186, #3265, #3278, #3279, #3285, #3291, #3300, #3302, #3316, #3361, #3427, #3453, #3467, #3490 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3153, #3168, #3234 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3155 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3228, #3236, #3244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3232, #3237, #3238, #3459, #3460 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3240 `Mg <- (Al<=0.3, Ca<=2, ID<=15, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3311, #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3272 `Mg <- (Al<=0.4, Ca<=0, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #3274, #3275, #3276, #3280, #3282, #3283, #3398 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3647, #3651, #3656, #3674, #3680, #3741 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3516 `Mg <- (Al<=0, K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3623, #3682, #3705 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3737 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #3743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3811 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3872 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #3857, #3858 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3888, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.7 | #3898 `Mg <- (Al<=0.2, ID<=1, Na<=1.5, Si<=0.6) [RHS<=0.7]` | #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4063 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #4174, #4180, #4193 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4112, #4123, #4229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4237 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #4191 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4402 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #4332, #4398 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4339, #4375 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4351, #4373, #4382, #4392 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4618, #4622, #4626, #4627, #4691, #4695, #4697, #4710, #4711, #4723, #4740, #4752, #4753, #4754, #4755, #4756, #4766, #4816, #4819 | condizione ridondante × 21 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4628, #4675, #4799 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4621 `Al <- (ID<=7, K<=1.5, Mg<=1, Si<=1.5) [RHS<=1.5]` | #4598, #4624, #4716, #4797, #4798 | sbilanciata × 5 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4663, #4677, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4741, #4747, #4748, #4749, #4761, #4807, #4813 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4608, #4613, #4636, #4637, #4780, #4792 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4610, #4641, #4676, #4678, #4694, #4699, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4611, #4619, #4633, #4635, #4670, #4671, #4704, #4725, #4800, #4808, #4809, #4815 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612, #4817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4803 `Al <- (Ca<=1, K<=0.5, Mg<=0.4) [RHS<=1.5]` | #4614, #4620, #4623, #4682, #4683, #4720, #4726, #4730, #4733, #4814 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4782 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4632, #4779, #4794 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661, #4735, #4739, #4778 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4685 `Al <- (Ca<=4, ID<=15, Na<=0.7, Type<=0) [RHS<=1.5]` | #4643, #4672, #4684, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4645, #4722 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4790, #4823, #4825 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4651, #4673, #4781, #4820 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4757 `Al <- (Ca<=0, K<=0, Na<=0.5, Type<=3) [RHS<=1.5]` | #4698, #4826 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4703, #4705 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4916 `Al <- (Ba<=0, Ca<=0, Na<=1.3, Si<=0.3) [RHS<=1.4]` | #4832, #4876, #4930 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4840, #4841, #4845, #4847, #4859, #4860, #4905, #4906 | condizione ridondante × 8 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4919 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4843 `Al <- (K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1.4]` | #4947 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4854, #4882, #4912, #4942, #4943 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4927, #4932 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4853, #4877, #4934, #4941 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4955 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4871 `Al <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4895, #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4933 `Al <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4913, #4923 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4917 `Al <- (Ba<=1, Ca<=1, Na<=0, Si<=1.1) [RHS<=1.4]` | #4946 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4954 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.5, Type<=5) [RHS<=1.4]` | #4940, #4952 | sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #5068 `Al <- (Ba<=0, Ca<=0, Si<=0.3, Type<=3) [RHS<=1.3]` | #4956, #4957, #4962, #5009, #5076, #5081 | condizione ridondante × 6 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4959, #5066 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5016 `Al <- (Ca<=1, K<=0.7, Na<=0.3, Type<=1) [RHS<=1.3]` | #4966, #4978, #4991, #4993, #5007, #5031, #5033, #5042, #5089 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4975, #4976, #4983, #4987, #4988, #4990, #5013, #5045, #5063, #5065, #5086, #5092 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #4968 `Al <- (Ba<=0, Ca<=0, Fe<=0, Na<=1.3, Si<=0.3) [RHS<=1.3]` | #5003, #5044 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4971 `Al <- (Ba<=2, ID<=7, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5012, #5017, #5041, #5064, #5090 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4982 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5026 `Al <- (Ca<=0, Na<=0.3, Type<=1) [RHS<=1.3]` | #4985, #4986, #4992, #5005, #5027, #5034, #5053, #5056, #5075 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5073 `Al <- (Ca<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #4999, #5052, #5067 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5002, #5038, #5062, #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5037 `Al <- (Ca<=0, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #5077 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5055 `Al <- (Ba<=0, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.3]` | #5078, #5088 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5083 `Al <- (Ba<=0, Ca<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.3]` | #5084, #5087 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5233, #5234 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5146, #5181, #5187, #5244, #5250 | condizione ridondante × 7 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5101, #5102, #5103, #5105, #5107, #5108, #5124, #5125, #5143, #5200, #5202 | condizione ridondante × 11 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5104, #5122, #5176, #5232 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5110 `Al <- (Ca<=0, Mg<=1.4, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5111, #5123, #5126, #5184, #5226 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5113 `Al <- (Ca<=0, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5159, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5174, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5133 `Al <- (Ba<=0, Ca<=3, ID<=15, Na<=0.2) [RHS<=1.2]` | #5129, #5157, #5191, #5239 | sbilanciata × 4 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5134, #5190, #5238, #5241 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5135 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5228 `Al <- (Ba<=0, Ca<=0, Na<=0.1, Si<=1.5) [RHS<=1.2]` | #5145 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5192, #5193, #5210 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5188 `Al <- (Ba<=0, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5154, #5162, #5163, #5164, #5203, #5206, #5208, #5237 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5179 `Al <- (Ca<=0, Mg<=0, Si<=0.6) [RHS<=1.2]` | #5167, #5168, #5211, #5242 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5345, #5397, #5507 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5465 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #5253, #5267, #5304, #5309, #5398, #5401, #5403, #5414, #5463, #5506, #5513 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5325 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1) [RHS<=1.1]` | #5254, #5342, #5441 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5354, #5457 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5374, #5413, #5454, #5510 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5336 `Al <- (Ba<=0, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5258, #5358, #5423, #5450 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5260, #5286, #5299 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5262, #5275, #5283, #5311, #5387, #5389, #5405, #5443, #5444, #5482, #5483, #5485, #5490 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5263, #5269, #5276, #5280, #5281, #5312, #5333, #5388, #5390, #5406, #5424, #5494 | condizione ridondante × 12 |
| RHS=Al, soglia 1.1 | #5264 `Al <- (Ba<=0, Ca<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5292 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5266, #5349 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5489, #5515 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5435 `Al <- (Ca<=0, Mg<=1.5, Si<=0.4, Type<=1) [RHS<=1.1]` | #5271, #5290, #5294, #5393, #5503, #5523 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5282 `Al <- (Ca<=0, Mg<=1.4, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5272, #5338, #5380, #5395, #5492 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5277 `Al <- (Ca<=1, Mg<=1.5, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #5528 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5486, #5491, #5493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5518 `Al <- (Ca<=0, ID<=15, Na<=0.2) [RHS<=1.1]` | #5285, #5360, #5361, #5364, #5366, #5367, #5451, #5519, #5525, #5529 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5337, #5346, #5377, #5379, #5422, #5461, #5462, #5500 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5295 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1.1]` | #5527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5381, #5392, #5487 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5316, #5359, #5420, #5429, #5445 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5303 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #5375, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5305, #5324, #5442, #5456, #5459, #5508 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5517 `Al <- (Ca<=1, ID<=15, Na<=0.1) [RHS<=1.1]` | #5310, #5411, #5509 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5355, #5370, #5371, #5404, #5407, #5438, #5439, #5469, #5470 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5356, #5372, #5440, #5471 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5373 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5488 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5353 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5385 `Al <- (Ba<=0, Ca<=0, K<=0.3, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.1]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5514 `Al <- (ID<=10, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5415, #5464, #5520 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5436 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5530, #5675, #5722, #5726, #5799, #5800, #5808, #5842 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5685, #5818, #5841 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5651, #5652, #5695, #5696, #5731, #5769, #5770, #5789, #5790, #5865 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5535 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5536 `Al <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1]` | #5683 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5538 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5537, #5637, #5640, #5655, #5656, #5657, #5780, #5783, #5784, #5786, #5891, #5892, #5893 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5539, #5558, #5567, #5569, #5576, #5581, #5589, #5592, #5625, #5629, #5632, #5638, #5669, #5703, #5708, #5744, #5756, #5792, #5809, #5810, #5846, #5847, #5883 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5751 `Al <- (ID<=15, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5680, #5681, #5682, #5760, #5825 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5542, #5546, #5578, #5614, #5620, #5644, #5666, #5668, #5670, #5735, #5736, #5737, #5739, #5747, #5775, #5805, #5807, #5836, #5838, #5859, #5881 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5545, #5570, #5582, #5645, #5686, #5687, #5860 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5551, #5552, #5555, #5557, #5593, #5711, #5713, #5753, #5754 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5580, #5587, #5748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5705 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5590, #5706, #5741, #5774, #5831, #5833 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5563 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=1]` | #5878 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5564 `Al <- (Ca<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #5568, #5572, #5630, #5832 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5565 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #5830 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5804 `Al <- (Ca<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5579, #5793, #5880 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5591 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #5626, #5734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5761 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5624 `Al <- (Ca<=0, ID<=13, Si<=0.6) [RHS<=1]` | #5596, #5607, #5611, #5820 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5636 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693, #5694, #5721, #5752, #5762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5811 `Al <- (ID<=7, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5602, #5861, #5864 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #5600 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #5862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5863, #5871, #5872 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5650, #5767, #5787, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5604, #5712, #5718, #5869, #5885 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5727 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5710 `Al <- (Ca<=1, ID<=11, K<=0.7, Na<=0.3) [RHS<=1]` | #5609, #5692, #5765, #5766, #5873 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5610 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5613 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.7) [RHS<=1]` | #5867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5796 `Al <- (Ca<=2, ID<=15, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #5617, #5619, #5673, #5677, #5689, #5797 | sbilanciata × 6 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5621 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=4) [RHS<=1]` | #5667, #5671, #5672, #5738, #5740 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5631 `Al <- (Ca<=1, K<=0, Mg<=0, Si<=0.6) [RHS<=1]` | #5642, #5702, #5707, #5709, #5879 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5635 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #5664, #5678, #5757, #5824 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5764, #5813 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5653 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.8, Si<=0.6) [RHS<=1]` | #5723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5798 `Al <- (Ca<=2, ID<=12, Na<=0.8, Si<=0.3, Type<=0) [RHS<=1]` | #5674, #5690, #5801 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5679 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5803, #5828, #5851, #5853 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5700 `Al <- (Na<=0, Si<=0.1, Type<=5) [RHS<=1]` | #5776, #5840 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5746 `Al <- (Ca<=0, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5835 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5749 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=3) [RHS<=1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5768 `Al <- (Ba<=0, ID<=11, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #5788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5785 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #5895, #6055, #6327 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6310, #6338 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6251, #6259 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6134 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900, #6078, #6252 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6254 `Al <- (Ba<=0, ID<=10, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5901, #5903, #6096 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6026 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #5904, #5905, #5919, #5951, #5959, #5970, #5974, #5976, #5978, #5992, #6003, #6004, #6007, #6009, #6012, #6028, #6032, #6033, #6035, #6049, #6052, #6066, #6092, #6093, #6094, #6098, #6103, #6107, #6117, #6155, #6156, #6160, #6169, #6171, #6177, #6178, #6179, #6209, #6213, #6214, #6220, #6227, #6272, #6288, #6289, #6292, #6293, #6294, #6295, #6298, #6304, #6329, #6332, #6337, #6344, #6351, #6362 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5911 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #5907, #6082, #6131, #6138, #6256, #6260, #6368 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5910, #5922, #5923, #6142, #6268, #6271, #6366, #6381 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6208 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987, #6205 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6164 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5916, #5989, #6231 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6184, #6232, #6233 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5946, #5957, #5980, #6100, #6194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5920 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #5956, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #5924 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6328 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #5928, #6040, #6042, #6050, #6051, #6152, #6153, #6154, #6157, #6158, #6159, #6215, #6330, #6331, #6333 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6087 `Al <- (Ba<=0, ID<=8, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6062, #6183 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #6059, #6064, #6175, #6234, #6302 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5995, #5999, #6041, #6212, #6222, #6309, #6389 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6180, #6185, #6203 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #5939 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6130, #6161, #6226 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6323 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #5942 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6324 `Al <- (Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.9]` | #5945, #6097 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6116 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #5947, #5949, #5950, #5969, #5993, #6101, #6280, #6281, #6290, #6356, #6357, #6358 | condizione ridondante × 12 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #5952, #5981 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #6263, #6322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5960 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #5994, #6038, #6102, #6296 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5963, #5964, #5983, #5984, #5985, #5986, #6014, #6015, #6017, #6058, #6076, #6112, #6166, #6174, #6181, #6182, #6244, #6312, #6313 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6018, #6122, #6162, #6189, #6217, #6317 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #5967 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #6019, #6239, #6318 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5968 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #6319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6070 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5988, #6067, #6079, #6081, #6253, #6300 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6109 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #5991, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6045 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #5996, #6223 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5997 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6261, #6262, #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6091, #6285, #6354 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6020, #6201 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6021 `Al <- (ID<=10, K<=0.4, Na<=0.8, Si<=0.3, Type<=0) [RHS<=0.9]` | #6104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6037 `Al <- (Ca<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0.9]` | #6089, #6121, #6361 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6039 `Al <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0.9]` | #6114 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6048 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6301 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6077 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #6061, #6151 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6173 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6063, #6083, #6084, #6172 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6080 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6068, #6072, #6074, #6165, #6170, #6255, #6258, #6367, #6369, #6371 | sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6236 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6198 `Al <- (Ca<=0, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.9]` | #6099, #6238, #6279, #6315, #6316 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6120 `Al <- (Ca<=1, ID<=6, K<=0.7, Na<=0.2) [RHS<=0.9]` | #6137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6124, #6284, #6286, #6388 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6133, #6370 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6250 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6387 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6167, #6188, #6372, #6373 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #6186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6195 `Al <- (Ba<=1, K<=0, Na<=0, Si<=1.3, Type<=3) [RHS<=0.9]` | #6196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6218, #6334 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6224 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6393, #6396, #6537, #6539, #6660 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6395, #6538, #6580, #6681 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6505 `Al <- (Ca<=0, ID<=1, Si<=0.6) [RHS<=0.8]` | #6397, #6398, #6431, #6475, #6476, #6482, #6541, #6578, #6591, #6606, #6619, #6625, #6646, #6703, #6724 | condizione ridondante × 15 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6540, #6553, #6583, #6656, #6664 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6403, #6473, #6477, #6502, #6503, #6504, #6549, #6585, #6616, #6617, #6639, #6657, #6672, #6677, #6678, #6693, #6731, #6737, #6742 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6405, #6420, #6421, #6465, #6466, #6600 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6406, #6419, #6464, #6572, #6592, #6611, #6652 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6408, #6410, #6427, #6467, #6469, #6601, #6642 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6429, #6468, #6530, #6533, #6535, #6551, #6644, #6705 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6470, #6528, #6546, #6555, #6614 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6412 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #6414, #6448, #6451, #6566, #6623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6413, #6415, #6450, #6474, #6506, #6524, #6565, #6567, #6622 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6598, #6643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6607 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.8]` | #6418 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6424, #6525, #6543, #6544, #6588, #6688, #6721, #6728, #6733 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6437, #6561, #6666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6439 `Al <- (Ca<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6443, #6444, #6462, #6512, #6649, #6676, #6708, #6716, #6744, #6746 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6627 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #6446, #6574, #6653 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6453, #6519, #6520, #6521, #6522 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6624 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6455, #6628, #6629, #6647 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6518 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #6457, #6458, #6459, #6493, #6495, #6496, #6523, #6618, #6621, #6675, #6714, #6717, #6718 | condizione ridondante × 13 |
| RHS=Al, soglia 0.8 | #6460 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.8]` | #6571, #6651 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6461, #6508, #6633, #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6630, #6682, #6683 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6658, #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6638, #6680, #6690, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6637, #6673 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6487 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6569, #6640, #6686, #6738 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6691, #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6494, #6514, #6715 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6667 `Al <- (K<=0.2, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=0.8]` | #6497, #6498, #6719 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6736 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6501 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6702 `Al <- (Ca<=1, K<=0.2, Mg<=1.3, Na<=0.5, Si<=0) [RHS<=0.8]` | #6515 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6542 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.9) [RHS<=0.8]` | #6552, #6587, #6654, #6663 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6610, #6613, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6626 `Al <- (Ca<=0, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=0.8]` | #6645, #6712, #6713 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6695 `Al <- (Ca<=1, K<=0.1, Mg<=1.4, Na<=0.5, Si<=0) [RHS<=0.8]` | #6697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6916, #7102 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6753 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6754, #6757, #6758, #6766, #6769, #6771, #6772, #6775, #6777, #6801, #6805, #6810, #6823, #6828, #6834, #6842, #6848, #6849, #6850, #6854, #6861, #6862, #6867, #6874, #6875, #6887, #6894, #6906, #6918, #6919, #6921, #6938, #6955, #6956, #6959, #6962, #6963, #6964, #6966, #6967, #6972, #6973, #6980, #6981, #6982, #6983, #6987, #6988, #6989, #6995, #6996, #6997, #7003, #7004, #7014, #7033, #7034, #7036, #7039, #7041, #7043, #7046, #7048, #7051, #7060, #7063, #7064, #7066, #7067, #7068, #7069, #7070, #7075, #7077, #7096, #7105, #7106, #7107, #7110, #7113, #7115, #7118, #7139, #7141 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Al, soglia 0.7 | #6755 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.7]` | #6818, #6865, #6866, #6890, #6891, #6949, #6950, #6952, #6976, #6977, #6978, #7020, #7057 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.7 | #6892 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6759, #6760, #6767, #6773, #6811, #6812, #6920, #6922, #6975, #6986, #6990, #6991, #7049 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.7 | #6762 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #6948 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #6984, #7023, #7103, #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6900, #6913, #6929, #6965, #7018, #7076, #7114, #7119 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6783 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #6953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7016 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #6788 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6792, #6873, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6794, #6795, #6816, #6817, #6831, #6872, #6883, #6885 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6880, #6888, #6889 | condizione ridondante × 11 |
| RHS=Al, soglia 0.7 | #6804 `Al <- (Ba<=0, Mg<=0, Na<=0, Si<=1.5, Type<=0) [RHS<=0.7]` | #6969 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6815, #6879, #6946, #6970, #6971, #7042 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6814, #6886, #6903, #6926, #7000, #7006, #7047, #7101 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6833, #6852, #6936, #6940, #7008, #7032, #7072, #7127, #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #7019, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7095, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7010, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7088, #7091, #7133, #7135 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7089 `Al <- (ID<=4, K<=1.3, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6837, #6932, #7038, #7130 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7090, #7134 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6899, #6928, #6935, #6993, #7079, #7080, #7129 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #7026, #7082, #7086, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6845 `Al <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6868, #6870, #6985, #7124, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #6860 `Al <- (Ba<=0, K<=0, Na<=0, Type<=0) [RHS<=0.7]` | #6851, #7011 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #6979, #7021, #7025, #7037, #7073, #7084 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7059 `Al <- (Ca<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #6863, #6954, #7109, #7111 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6898, #6915 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6905 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #7050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6911 `Al <- (ID<=2, K<=1.3, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6943, #7122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6912 `Al <- (ID<=8, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6924, #7001, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6945 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #7100 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7083 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7040 `Al <- (Ca<=0, K<=0.3, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.7]` | #7108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #7071 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7145 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7236, #7409 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7146 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #7376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7147, #7150, #7259, #7453, #7463, #7464, #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7444 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #7149, #7213, #7216, #7280, #7282, #7288 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7151, #7152, #7154, #7162, #7163, #7172, #7174, #7188, #7196, #7197, #7200, #7201, #7214, #7224, #7238, #7252, #7263, #7264, #7266, #7268, #7270, #7273, #7277, #7285, #7289, #7299, #7304, #7312, #7313, #7314, #7316, #7326, #7332, #7333, #7339, #7346, #7348, #7355, #7364, #7366, #7368, #7380, #7397, #7398, #7412, #7414, #7416, #7421, #7428, #7433, #7442, #7443, #7446, #7447, #7448, #7449, #7450, #7451, #7512, #7543, #7544, #7558, #7560, #7561 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7153, #7248 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7160 `Al <- (Ba<=0, ID<=9, K<=0, Na<=0.2, Si<=1, Type<=0) [RHS<=0.6]` | #7476, #7537 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7202, #7209, #7210, #7324, #7361, #7462, #7465, #7483, #7516 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7383, #7388, #7473, #7506, #7550, #7554 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7180, #7254, #7255, #7260, #7327, #7360, #7389, #7461 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7184 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #7349, #7424, #7533 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7185, #7261, #7354, #7452, #7479 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7356 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #7187, #7373, #7481 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7466, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7205 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0) [RHS<=0.6]` | #7311, #7315, #7317, #7338, #7358, #7391, #7420, #7445, #7459, #7514, #7524, #7525, #7536, #7538 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #7374 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #7235, #7375, #7401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7369, #7377, #7381, #7406, #7419, #7539, #7541 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402, #7405 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7243, #7404, #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7241, #7292, #7298, #7378, #7379, #7403, #7426, #7434, #7482, #7496, #7510, #7522 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7242, #7300, #7329, #7411, #7435, #7436, #7441, #7520 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7245 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #7276, #7309 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7509 `Al <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7257, #7258, #7274, #7302, #7307, #7310, #7330, #7432 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7472, #7515, #7553 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7286 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #7400 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7291 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.2, Si<=0.3, Type<=0) [RHS<=0.6]` | #7399 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7308 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0, Na<=0.3) [RHS<=0.6]` | #7293, #7370, #7422, #7427, #7499, #7511, #7513, #7540 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7294, #7301, #7431, #7440 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7430, #7505 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7297 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7517 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #7303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7362, #7519 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7542 `Al <- (Ba<=0, ID<=7, K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.6]` | #7407, #7408, #7415, #7417 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7423 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #7532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7685 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #7563, #7566, #7698 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7686 `Al <- (Ba<=0, Mg<=0.7, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #7565 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7668 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7568 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7569, #7572, #7576, #7578, #7580, #7586, #7590, #7592, #7597, #7601, #7602, #7606, #7617, #7628, #7629, #7632, #7639, #7642, #7645, #7651, #7652, #7654, #7656, #7658, #7661, #7670, #7673, #7675, #7677, #7680, #7681, #7682, #7683, #7687, #7696, #7702, #7707, #7710, #7711, #7712, #7716, #7722, #7727, #7736, #7739, #7742, #7743, #7754, #7756, #7762, #7763, #7772, #7773, #7775, #7776, #7777, #7786, #7787, #7801, #7807, #7811, #7814, #7818, #7820, #7828, #7829, #7833, #7846, #7857, #7859, #7860, #7877, #7880, #7881, #7885, #7891, #7893 | condizione ridondante × 75; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7577 `Al <- (Ba<=0, ID<=9, K<=0, Na<=0.1, Si<=1, Type<=0) [RHS<=0.5]` | #7878, #7882 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7595, #7615, #7618, #7641, #7708, #7806, #7812, #7823, #7839, #7844 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7841 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7598 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #7671, #7672, #7734, #7780, #7843, #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7616 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0, Si<=0.5) [RHS<=0.5]` | #7650, #7709, #7713, #7774, #7778, #7788, #7810, #7845, #7854, #7875, #7879 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7653 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #7660, #7718, #7745, #7750, #7751, #7767, #7768, #7770, #7869, #7890 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7744 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #7662, #7665, #7714, #7759, #7766, #7784, #7803, #7822, #7888 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7700 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #7796 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7705 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #7793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7706 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.5]` | #7720, #7876 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7765, #7779, #7783, #7887 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7771 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7782 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7849 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #7850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7874 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7866 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #7908, #8034, #8035, #8058, #8059, #8062 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.4 | #7923 `Al <- (Ba<=0, ID<=5, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.4]` | #7968, #7973, #8012, #8065 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7924 `Al <- (Ba<=0, ID<=2, Mg<=0, Na<=0.2) [RHS<=0.4]` | #7948, #7950, #7962, #7966, #7967, #7970, #7971, #7972, #7976, #8004, #8011, #8013, #8018, #8020, #8022, #8055, #8075, #8082, #8084, #8085 | condizione ridondante × 20 |
| RHS=Al, soglia 0.4 | #7932 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #7974, #8045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #8002 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #8010, #8014, #8089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #8068 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8007 | condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #8094 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #8129, #8136 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8111 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.3]` | #8144, #8165, #8168 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #8121 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.3]` | #8112, #8113, #8115, #8120, #8124, #8142, #8161, #8163, #8167 | condizione ridondante × 9 |
| RHS=Al, soglia 0.2 | #8206 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0.2]` | #8190, #8225, #8226, #8229, #8230, #8237 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8280, #8297, #8305, #8526 | condizione ridondante × 9 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8259, #8285, #8286, #8323, #8345, #8418, #8443, #8579, #8580, #8581, #8591, #8602, #8603, #8630, #8649, #8658 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262, #8298, #8299, #8363, #8364 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8266, #8271, #8277, #8278, #8306, #8360, #8361, #8362, #8392, #8393, #8394, #8399, #8400, #8401, #8405, #8413, #8416, #8419, #8420, #8421, #8422, #8436, #8437, #8438, #8440, #8441, #8456, #8457, #8481, #8486, #8487, #8499, #8501, #8502, #8511, #8543, #8544, #8555, #8557, #8576, #8586 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8565 `Si <- (Ca<=1, ID<=4, K<=0) [RHS<=1.5]` | #8281, #8282, #8287, #8347, #8348, #8414, #8452, #8453, #8454, #8477, #8478, #8479, #8494 | condizione ridondante × 13 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8283, #8353, #8439, #8483, #8497, #8628, #8629, #8631, #8632, #8647 | condizione ridondante × 10 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8284, #8460, #8461, #8491, #8601, #8634 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8290, #8473, #8638 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8291, #8295, #8337, #8377, #8409, #8424, #8518, #8527, #8635, #8639 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8641, #8642 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8300, #8383, #8426, #8428, #8469, #8529, #8553, #8610 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8303 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Type<=3) [RHS<=1.5]` | #8370, #8371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8372, #8450, #8464, #8467, #8470, #8489, #8517, #8556, #8562 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8317 `Si <- (Al<=1.3, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #8318, #8513 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8319, #8324, #8328, #8338, #8375, #8423 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8503, #8519, #8525 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8332 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8398, #8505, #8554 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8389, #8550, #8551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8651, #8652, #8656 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8356, #8607 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8532 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8366, #8561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8368 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8433, #8595, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390, #8552 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8395 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8396 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.7, Na<=0.9, Type<=1) [RHS<=1.5]` | #8402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8623 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, K<=0.2) [RHS<=1.5]` | #8444, #8538, #8567, #8568 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8448, #8585, #8587 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8495, #8537, #8573, #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8496, #8542, #8625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8492 `Si <- (Al<=0.3, ID<=3, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530, #8531, #8549 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8558 `Si <- (Al<=0.3, Ba<=2, Ca<=1, Mg<=0, Na<=1.1, Type<=1) [RHS<=1.5]` | #8572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8624 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=4, K<=0.7, Na<=1.1) [RHS<=1.5]` | #8566, #8626 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8577 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=9, Mg<=0.4, Na<=1.1) [RHS<=1.5]` | #8575, #8583 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8582 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8608 `Si <- (Al<=0.1, Ca<=0, Mg<=0.5, Na<=1.1) [RHS<=1.5]` | #8612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8645 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8660, #8670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8662 `Si <- (Al<=0.2, Ca<=1, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=1.4]` | #8664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8663, #8666, #8673, #8676, #8677, #8678, #8679, #8680, #8711, #8718, #8721, #8753, #8775, #8796, #8816, #8824, #8825, #8853, #8864, #8865, #8882, #8883, #8912, #8914, #8915 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8669 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8672, #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8815, #8820, #8856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8797 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8685, #8839 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8688, #8781, #8792, #8900 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8836 `Si <- (K<=0, Mg<=0.4, Na<=0.4, Type<=3) [RHS<=1.4]` | #8696, #8730, #8780, #8812, #8813, #8845, #8857, #8861, #8901, #8903, #8904 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8804 `Si <- (Al<=0.1, Ba<=0, Ca<=0, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8698, #8701, #8702, #8705, #8770, #8805, #8806, #8852 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8822 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8709, #8710, #8715, #8733, #8734, #8735, #8736, #8858, #8870, #8871, #8905 | condizione ridondante × 11 |
| RHS=Si, soglia 1.4 | #8713 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6) [RHS<=1.4]` | #8722, #8728, #8749, #8752, #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8727, #8732, #8884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8731, #8741, #8890 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8773, #8837 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8764, #8851 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772, #8873 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8872 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8877 `Si <- (Al<=0.2, Ba<=2, Ca<=4, ID<=2, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9321 `Si <- (Ca<=0, ID<=4, Na<=0.5) [RHS<=1.3]` | #8918, #8932, #8934, #8986, #8988, #8994, #9000, #9009, #9010, #9031, #9038, #9039, #9049, #9050, #9058, #9062, #9081, #9082, #9086, #9087, #9090, #9091, #9101, #9102, #9144, #9145, #9150, #9151, #9152, #9164, #9175, #9180, #9186, #9211, #9213, #9253, #9254, #9256, #9282, #9297, #9306, #9307, #9311, #9312, #9317 | condizione ridondante × 45 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9033, #9040, #9041, #9044 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8927, #8928, #8943, #8949, #8950, #8952, #8973, #9197 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9108, #9267, #9291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9103 `Si <- (Ca<=1, ID<=3, K<=0.7, Na<=0.5) [RHS<=1.3]` | #8939, #9100, #9116 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8942, #8947, #8948, #8983, #8984, #8985, #8993, #9014, #9053, #9056, #9092, #9139, #9183, #9187, #9214, #9216, #9222, #9231, #9278, #9279, #9293, #9295, #9296 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #8956, #9174 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8960, #8974, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8959, #8962, #8970, #8971, #8972, #9093, #9094, #9146, #9234 | condizione ridondante × 9 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9107, #9284, #9285, #9286 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #9269 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9287 `Si <- (Al<=0.1, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #8980, #8998, #9052, #9125, #9127, #9129, #9160, #9177, #9226, #9250 | condizione ridondante × 10 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003, #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #9011, #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9016, #9019, #9080, #9088, #9149, #9188, #9300, #9315 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9105, #9113, #9114, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124, #9276 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073, #9191 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9025, #9045, #9135, #9201, #9224, #9275 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9030, #9195, #9200 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034, #9042, #9270 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9063, #9142, #9258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9072, #9162, #9233, #9261, #9322, #9323 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9076 `Si <- (Al<=0.2, K<=0.4, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9126, #9288, #9304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9168 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9118, #9171 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9292 `Si <- (Al<=0.9, Ca<=1, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9120, #9173 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9122, #9133, #9252 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9290 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9140, #9141, #9272, #9273, #9274 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209, #9313 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9235, #9251 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9193 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9260, #9305 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9227, #9271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9280 `Si <- (Al<=1.2, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.3]` | #9281, #9319 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9484 `Si <- (Al<=0.1, Ca<=0, ID<=15, Na<=0.5) [RHS<=1.2]` | #9327, #9378, #9420, #9488, #9489, #9752, #9758, #9760 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9328 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #9426 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9357, #9434, #9464, #9539, #9572, #9654, #9668, #9700, #9773 | condizione ridondante × 10 |
| RHS=Si, soglia 1.2 | #9728 `Si <- (Al<=0.6, Ca<=0, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9332 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9334, #9400, #9456, #9506, #9509, #9510, #9565, #9582, #9585, #9694, #9696, #9746, #9747 | condizione ridondante × 13 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9458 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9336 `Si <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9409, #9463, #9515, #9567, #9653, #9667, #9670, #9772 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9403, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9341, #9343, #9346, #9347, #9379, #9384, #9385, #9387, #9457, #9483, #9485, #9492, #9520, #9521, #9547, #9559, #9595, #9597, #9649, #9651, #9754 | condizione ridondante × 21 |
| RHS=Si, soglia 1.2 | #9342 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.2]` | #9348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9351, #9560, #9587, #9588, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9352, #9353, #9354, #9363, #9415, #9416, #9475, #9481, #9494, #9511, #9563, #9661, #9693, #9750 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692, #9712 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9359, #9757 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9360 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9682 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9542 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9367, #9470, #9723 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9388 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0.1, Na<=0.8) [RHS<=1.2]` | #9373, #9593, #9637, #9655, #9656, #9680, #9681, #9687, #9764 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9469 `Si <- (Al<=0.7, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9374, #9601 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9375, #9532, #9625, #9657, #9707 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9390 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9397 `Si <- (Ca<=4, ID<=1, K<=0, Mg<=0.4) [RHS<=1.2]` | #9503, #9514, #9550, #9553, #9561 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9543, #9660 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9408 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.5) [RHS<=1.2]` | #9490, #9740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9513, #9590, #9614, #9636, #9763 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9477, #9493, #9551, #9586, #9607, #9678, #9718 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9418, #9577, #9578, #9631 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9427 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.5, Type<=3) [RHS<=1.2]` | #9432, #9433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429, #9705 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9468 `Si <- (Al<=0.7, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9438, #9480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9613, #9737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9630 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9442, #9640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9704 `Si <- (Al<=0.2, Ba<=0, K<=0.4, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9659 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9462 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9695, #9698 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9472, #9474, #9620 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9606, #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9500 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9566, #9641, #9666, #9669, #9736, #9774 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9540, #9554, #9592, #9596, #9604, #9650, #9652, #9719, #9725 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9562 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9533, #9581 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9555 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #9638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9556 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #9639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9564 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9580 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9589, #9591, #9676, #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626, #9706 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9776 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #9876 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10080 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #9777, #9816, #9881 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9778 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1.1]` | #9790, #9824, #9840, #9845, #9846, #10094, #10096, #10099, #10100, #10101, #10106 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9779, #9780, #9781, #9798, #9800, #9802, #9803, #9814, #9838, #9839, #9849, #9856, #9898, #9903, #9958, #9959, #9968, #9969, #9974, #10000, #10009, #10046, #10047, #10088, #10097 | condizione ridondante × 25 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9792, #9911, #9960, #9964, #10002, #10028, #10029 | condizione ridondante × 8 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877, #10035 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9793, #9809, #9818, #9821, #9852, #9864, #9866, #9871, #9891, #9892, #9894, #9895, #9901, #9910, #9912, #9916, #9924, #9932, #9933, #9939, #9941, #9942, #9950, #9951, #9965, #9976, #9982, #9988, #9993, #9995, #9996, #10012, #10015, #10018, #10021, #10022, #10024, #10040, #10057, #10072, #10076, #10092, #10103, #10105 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Si, soglia 1.1 | #9795 `Si <- (Ca<=0, ID<=9, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9831, #9842, #9851, #9872, #9873, #9900, #9906, #10006, #10007, #10054, #10062, #10063, #10064, #10066, #10069, #10070, #10075, #10098, #10104 | condizione ridondante × 19 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931, #9935, #9940, #10016 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937, #9979 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9813 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.2, Type<=1) [RHS<=1.1]` | #9886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9817 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #10039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9868 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.8) [RHS<=1.1]` | #9994 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9885 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893, #10082 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9907, #9914 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9957, #10010, #10014, #10036, #10077, #10079 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #10081 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955, #10055 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10085, #10086 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9980 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #10023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9983 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #9984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10257 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10403, #10422 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10404 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10399 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10567 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #10112, #10113, #10130, #10132, #10146, #10148, #10152, #10187, #10193, #10195, #10225, #10226, #10235, #10236, #10238, #10258, #10287, #10288, #10294, #10295, #10296, #10337, #10340, #10341, #10342, #10416, #10427, #10501, #10517, #10520, #10521, #10522, #10523, #10525, #10528, #10529, #10537, #10538, #10547, #10549, #10550, #10561 | condizione ridondante × 42 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10119, #10244, #10345, #10405, #10406, #10490 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10173, #10290, #10292 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10126, #10138, #10140, #10142, #10143, #10144, #10145, #10149, #10166, #10167, #10168, #10180, #10186, #10200, #10208, #10213, #10245, #10246, #10247, #10267, #10268, #10269, #10270, #10276, #10285, #10324, #10326, #10328, #10331, #10335, #10350, #10363, #10365, #10369, #10387, #10395, #10410, #10455, #10457, #10464, #10488, #10519, #10546 | condizione ridondante × 43 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10133, #10174, #10175, #10177, #10281, #10322 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10147 `Si <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0) [RHS<=1]` | #10137, #10179, #10302, #10446, #10459, #10460, #10511, #10551, #10568, #10569 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10153 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10181, #10391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10154 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #10353 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10155, #10158, #10162, #10170, #10379, #10383 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10163, #10516 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10272 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10185, #10397, #10407, #10492 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10201 `Si <- (Al<=0.2, Ca<=3, ID<=3, K<=0, Mg<=0.3) [RHS<=1]` | #10234, #10293, #10329, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10348, #10358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10207, #10334, #10462, #10484 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10380 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10209 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10279 `Si <- (Al<=0.1, Ca<=0, ID<=15, K<=0.3, Na<=0.6) [RHS<=1]` | #10215, #10216, #10221, #10222, #10228, #10231, #10237, #10286, #10420, #10424, #10430 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10432 `Si <- (Al<=0.1, Ba<=0, Ca<=0, ID<=3, Na<=0.7) [RHS<=1]` | #10223, #10240, #10241, #10418, #10419, #10423, #10450, #10451, #10452, #10472, #10474, #10475, #10476, #10478, #10479, #10483, #10487 | condizione ridondante × 17 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10398 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10381 `Si <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.7) [RHS<=1]` | #10278, #10382, #10541, #10543, #10544 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10351 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=1) [RHS<=1]` | #10364, #10368, #10372, #10388, #10396, #10454, #10456, #10463, #10465, #10493, #10545, #10560 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1 | #10354 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10377 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10402 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #10408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10875 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #10572, #10582, #10632, #10649, #10650, #10653, #10654, #10656, #10676, #10695, #10696, #10697, #10747, #10751, #10801, #10802, #10805, #10807, #10810, #10827, #10843, #10848, #10855, #10858 | condizione ridondante × 24 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10580, #10587, #10592, #10593, #10604, #10605, #10762, #10769 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10590, #10601, #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10584, #10589, #10591, #10594, #10595, #10596, #10597, #10598, #10599, #10600, #10603, #10606, #10607, #10608, #10610, #10611, #10617, #10620, #10657, #10659, #10661, #10662, #10663, #10666, #10683, #10684, #10687, #10689, #10693, #10711, #10712, #10713, #10714, #10720, #10723, #10725, #10728, #10740, #10752, #10753, #10757, #10766, #10768, #10774, #10779, #10780, #10785, #10787, #10796, #10821, #10832, #10836 | condizione ridondante × 52 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10621 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #10732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10626 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10698, #10699, #10741, #10790, #10794, #10806, #10812, #10837, #10838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10629 `Si <- (Al<=0.2, Ca<=0, ID<=11, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=0.9]` | #10628, #10823, #10825, #10826 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10678 `Si <- (Al<=0.1, Ca<=0, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #10642, #10643, #10646, #10648, #10655, #10750 | condizione ridondante × 6 |
| RHS=Si, soglia 0.9 | #10675 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #10652, #10694, #10719 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10679, #10685, #10721, #10722, #10776, #10852 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10755 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #10763, #10767, #10771, #10778, #10782, #10786, #10792, #10820, #10829, #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10887, #10903, #10904, #10914, #10917, #10918, #10925, #10945, #10952, #10953, #10954, #10956, #10980, #10993, #11000, #11017, #11027, #11028, #11029, #11055, #11056, #11058, #11060, #11061, #11062, #11067, #11068, #11070, #11072, #11081, #11085, #11093, #11107, #11108, #11110, #11111, #11112, #11113, #11114, #11118, #11119, #11120, #11121, #11122, #11126, #11128, #11129, #11130, #11132, #11138, #11157, #11160, #11162, #11171, #11173, #11180, #11187 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #10959, #11065, #11095, #11216, #11219 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11098 `Si <- (Al<=0.1, Ba<=0, Ca<=0, ID<=3, Na<=0.5) [RHS<=0.8]` | #10894, #10926, #11134, #11136, #11137, #11139 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10905 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=0.8]` | #10915, #10999, #11175, #11223 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10912 `Si <- (Ca<=1, ID<=12, Mg<=0.9, Na<=0) [RHS<=0.8]` | #10921, #11106, #11176, #11202 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10981 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #10927, #10930, #10932, #10942, #10991, #11039 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10982 `Si <- (Al<=0.1, Ca<=0, ID<=7, K<=0.1, Na<=0.3) [RHS<=0.8]` | #10931, #11046, #11189 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10970 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #10944, #11158, #11201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10946 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11013, #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10947 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11014, #11016, #11057, #11165 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10949 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10955, #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10972, #11123, #11168, #11221 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11074 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #10979, #10986, #10987, #11020, #11026, #11075, #11076, #11199, #11208, #11210 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10988, #11022, #11211 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11024 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10989, #11031 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #11025, #11109, #11159 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11063 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11105, #11206, #11209 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11088 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #11117, #11169 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11226 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11228, #11233, #11236, #11237, #11238, #11239, #11240, #11241, #11242, #11243, #11245, #11249, #11258, #11259, #11262, #11264, #11266, #11267, #11273, #11274, #11276, #11277, #11278, #11279, #11280, #11285, #11286, #11288, #11290, #11297, #11299, #11300, #11312, #11313, #11314, #11315, #11316 | condizione ridondante × 37 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11275 `Si <- (Al<=0.7, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.7]` | #11289, #11311, #11317 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #11308 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #11295 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330, #11337, #11352, #11360, #11364, #11370, #11371, #11373, #11382, #11384, #11395 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #11325 `Si <- (Ca<=1, ID<=1, K<=0.1, Na<=0.1) [RHS<=0.6]` | #11331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11356 `Si <- (Al<=0.5, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11335, #11363, #11369, #11376, #11388, #11393, #11398 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11423, #11425, #11426, #11435, #11437, #11441, #11442, #11453, #11455, #11456, #11457, #11464, #11467, #11471, #11472, #11473, #11474, #11475, #11479, #11482, #11483, #11497, #11498, #11507, #11509 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #11463 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #11450 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11461 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.5]` | #11488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11679 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11611, #11677 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11642 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11613 `K <- (Ca<=3, ID<=2, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #11684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11615 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11621 `K <- (Ba<=1, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11628, #11629, #11664, #11665, #11667 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11631 `K <- (Al<=1, Ba<=1, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11632, #11633 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11635, #11644 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11646 `K <- (Al<=0.5, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11688 `K <- (Ca<=2, ID<=10, Na<=0.5) [RHS<=1.5]` | #11650, #11652, #11686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11693, #11737, #11808, #11915 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11870, #11980, #11983, #12177 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11900 `K <- (Al<=1, ID<=1) [RHS<=1.4]` | #11695, #11711, #11727, #11905, #11981 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11697, #11698, #11722, #11751, #11753, #11772, #11773, #11830, #11854, #11885, #11954, #11970, #11974, #11976, #12010, #12023, #12044, #12046, #12057, #12063, #12064, #12075, #12076, #12116 | condizione ridondante × 23; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11725, #11754, #11790, #11829, #11888, #11969, #11971, #12009, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 15 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11700, #11701, #11702, #11760, #12048, #12067, #12068, #12117, #12119 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11704, #11812, #11835, #12093, #12094, #12139, #12163, #12164, #12169 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #12062 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11706, #11866 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11950, #11957 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11936 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11797, #11881, #11960, #12073, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11717, #11778, #11806, #11850, #11890, #11903, #11930, #11931 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11925, #11926, #11964, #11968, #12014, #12056, #12070, #12100, #12162, #12180 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11720, #11729, #11838, #11865, #11884 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11809, #11836, #11938, #11967 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724, #11734, #11807 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12069, #12113 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11730 `K <- (Ba<=1, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11732, #11817, #11826, #12029 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11832, #11946, #11947, #11949, #11953, #12049, #12089, #12114 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11883 `K <- (ID<=15, Si<=0.1, Type<=0) [RHS<=1.4]` | #11738, #11864, #11917 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12141 `K <- (Ca<=2, Na<=0.7, Si<=1) [RHS<=1.4]` | #11739, #11742, #11815, #11816, #11824, #11887 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11743, #11746, #11747, #11769, #11770, #12096, #12101, #12147, #12148, #12149, #12150 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11745, #11749, #11814, #11894, #11896, #12054, #12072, #12167 | condizione ridondante × 8 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12104, #12122, #12155 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12115 `K <- (Mg<=0.7, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1.4]` | #11750, #11834, #12053, #12078, #12080 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12028 `K <- (Ca<=2, Na<=0.9, Si<=1.1, Type<=2) [RHS<=1.4]` | #11752, #11774, #12027, #12045 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11755 `K <- (Al<=0, Ca<=2, Si<=1.5) [RHS<=1.4]` | #11820, #11943, #11985 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11756 `K <- (Al<=0.6, Ca<=3, Si<=0.1) [RHS<=1.4]` | #12019, #12022, #12135 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11895, #12071, #12136 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12088 `K <- (Ba<=1, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11758, #11919 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11767, #11923, #11944, #11951, #12081, #12158, #12159, #12160 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11764, #11892, #12050, #12082, #12152, #12157 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12102, #12151 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11771, #11823, #11920, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11775, #12043 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11929 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11779, #11805, #11848, #11868, #11932 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #12124, #12126, #12183 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11783 `K <- (Al<=1.1, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11935 `K <- (ID<=7, Mg<=1.3, Na<=0.3, Si<=1.3) [RHS<=1.4]` | #11784, #11788, #11831, #11902, #11934, #11962, #12112 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11785, #11842 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11799, #11879, #11880, #11912, #11978, #11992, #12083, #12170 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11792 `K <- (Al<=1.1, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #12035 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11794, #11961, #11972, #11993, #12171, #12187 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12000 `K <- (Al<=0.7, Ca<=4, ID<=3) [RHS<=1.4]` | #11795, #11871, #12123 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11869 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11810, #11882, #11911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913, #11977 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11897 `K <- (Al<=0.6, Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11813, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12079 `K <- (Al<=0.4, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=1.4]` | #11819, #11821, #11822, #11833, #11886, #11893, #11941, #12060, #12077, #12091 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11845 `K <- (Ca<=2, ID<=13, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11828, #11840, #11843, #11846, #12005, #12006, #12007, #12008, #12033 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11998, #12032 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12184 `K <- (Ca<=4, ID<=1, Na<=1.5) [RHS<=1.4]` | #11841 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847, #12030 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #11940 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11872 `K <- (Al<=0.4, ID<=4, Mg<=1.4) [RHS<=1.4]` | #11873, #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #12129, #12130 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11937, #11973 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11889, #11963, #12036 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12051, #12052 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12011 `K <- (Ca<=2, Na<=0.4, Type<=0) [RHS<=1.4]` | #11908 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12138 `K <- (Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11921, #12058, #12143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #11922, #12144, #12165 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #12018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #12132 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12087 `K <- (Ca<=3, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12106 `K <- (Al<=0.6, Ca<=4, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12099, #12105, #12154, #12161 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12120, #12168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12206 `K <- (Al<=0.5, Si<=0) [RHS<=1.3]` | #12190, #12198 | condizione ridondante × 2 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12197, #12204 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #12239 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3) [RHS<=1.2]` | #12207, #12238 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12278 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12224 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12222, #12223, #12244, #12261, #12266, #12267 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12234, #12265 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242, #12254, #12271 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12230, #12231 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12257, #12273 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12411 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12331, #12334, #12335, #12358, #12384 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12282, #12290, #12299, #12337, #12364, #12367, #12375, #12377, #12392, #12414, #12415, #12416 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12454 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #12284, #12292, #12294, #12295, #12296, #12310, #12324, #12440, #12446 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12320, #12321, #12328, #12437 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12291 `K <- (Ca<=2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12317, #12326, #12421, #12447, #12452 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12369 `K <- (Al<=1.5, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1) [RHS<=1.1]` | #12300, #12307, #12360, #12361, #12385, #12395 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12301 `K <- (Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.4, Type<=1) [RHS<=1.1]` | #12305, #12306, #12374, #12393, #12410 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12376, #12391, #12394, #12397, #12398, #12417, #12433 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12406 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1) [RHS<=1.1]` | #12304, #12308, #12405 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419, #12420, #12428 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12314, #12341, #12441, #12450 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442, #12445 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12422, #12443, #12448, #12449, #12451 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12436 `K <- (Al<=0, Ca<=2, Mg<=1.5, Na<=0.5) [RHS<=1.1]` | #12327 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12330, #12396, #12426 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12332, #12370, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12409 `K <- (Al<=0.5, Ba<=2, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12344, #12407, #12408 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12366 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #12345 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12350, #12351, #12383, #12424 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12362 `K <- (Al<=0.7, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=1.1]` | #12355, #12423, #12429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12522 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.3) [RHS<=1]` | #12456, #12462, #12463, #12478, #12479, #12480, #12609, #12639, #12640, #12650, #12682, #12689, #12698, #12699 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12457, #12469, #12470, #12476, #12485, #12513, #12554, #12614, #12615, #12673 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12458, #12482, #12500, #12526, #12583, #12594, #12605, #12621, #12624, #12632, #12687 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12625 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=1.2, Type<=4) [RHS<=1]` | #12459, #12460, #12461, #12501, #12587, #12588, #12598, #12600, #12619, #12623, #12635, #12688 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12493, #12507, #12508, #12535, #12545, #12546, #12547, #12597, #12620, #12633, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 16 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12641, #12643, #12701 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12484, #12516, #12537, #12538, #12539, #12540, #12551, #12552, #12553, #12555, #12563, #12616, #12637, #12671, #12675 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12509, #12548 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12473 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=1) [RHS<=1]` | #12558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12561, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12490, #12491, #12530, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12669, #12670, #12674, #12694, #12705, #12720 | condizione ridondante × 18 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611, #12702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #12562 `K <- (Ba<=0, Ca<=2, ID<=8, Type<=0) [RHS<=1]` | #12486, #12520, #12560, #12577, #12578, #12679 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12525, #12584, #12663, #12668, #12691, #12692 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12489, #12703, #12719 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12494, #12589, #12592, #12593, #12599, #12603, #12606, #12683 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12707 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #12505, #12700 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12510, #12612, #12657 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12519 `K <- (Ba<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12524, #12607, #12610, #12644, #12681 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12528, #12529 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12708, #12723, #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12697 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12565 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12618 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12706 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=13) [RHS<=1]` | #12559, #12608, #12642, #12646, #12647, #12648, #12649, #12676, #12677, #12680, #12711 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12569, #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12696 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12754, #12850, #12851 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12729, #12731, #12743, #12748, #12749, #12751, #12755, #12759, #12780, #12797, #12799, #12800, #12801, #12804, #12813, #12819, #12821, #12827, #12829, #12830, #12831, #12832, #12834, #12835, #12837, #12843, #12844, #12845, #12870, #12871, #12879, #12880, #12881, #12895, #12897, #12899, #12904, #12905, #12908, #12916, #12917, #12933, #12945, #12946, #12948, #12950, #12952, #12974, #12975, #12990, #12993, #12999, #13001, #13002, #13015, #13016, #13017 | condizione ridondante × 58; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12894 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=0.9]` | #12732, #12744, #12877, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12772, #12778, #12802, #12809, #12867, #12872, #12873, #12918, #12919, #12988, #12991, #13014 | sbilanciata × 13; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12814 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734, #12806, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12927 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=15, Si<=0.9) [RHS<=0.9]` | #12736, #12791, #12792, #12846, #12890, #12921, #12924, #12928, #12930, #12964, #12965, #12969, #12970 | sbilanciata × 11; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12925 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=14, Si<=1) [RHS<=0.9]` | #12737, #12926 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12741, #12769, #12941 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12776, #12794, #12826, #12854, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12740, #12770, #12771, #12825, #12852, #12857, #12911, #13004 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12742 `K <- (Al<=1.5, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #13006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12903 `K <- (Ca<=1, Mg<=1.5, Na<=1, Type<=1) [RHS<=0.9]` | #12750, #12752, #12760, #12762, #12817, #12932 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12765 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12782, #12833, #12864, #12883, #12902, #12907, #12938, #12954, #13000, #13018 | condizione ridondante × 13 |
| RHS=K, soglia 0.9 | #12977 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12836, #12838, #12839, #12849, #12943, #12947, #12958, #12961, #12982, #12992, #12996 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12764, #12779, #12869, #12989, #13012, #13013 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13009 `K <- (Ba<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #12766, #12773, #12774, #12912, #13005, #13008 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12847 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=1, Type<=0) [RHS<=0.9]` | #12775, #12886 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12909, #13010 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12783, #12810, #12811, #12882 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13019 `K <- (Ca<=0, Na<=0.6, Si<=1.4) [RHS<=0.9]` | #12785, #12953 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12898, #12901, #12956, #12959, #12979, #12980, #12981 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=K, soglia 0.9 | #12994 `K <- (Ba<=1, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=0.9]` | #12812, #12822, #12823, #12842, #12900, #12935, #12936, #12937, #12949, #12976 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12816 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.2, Type<=1) [RHS<=0.9]` | #12818, #12931 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12962 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12951, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12944 `K <- (Ca<=1, Na<=1.5, Si<=0.5, Type<=1) [RHS<=0.9]` | #12841, #12955 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12863 `K <- (Ca<=0, Mg<=0.7, Si<=1.5) [RHS<=0.9]` | #12920, #12986 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12892 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12868, #12893 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12875 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #12913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12884 `K <- (Al<=0.4, Ca<=1, Na<=1.4, Type<=0) [RHS<=0.9]` | #12885, #12910, #12942, #12957 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12923 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=15, Na<=1) [RHS<=0.9]` | #12889, #12922, #12971 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13164, #13246, #13250, #13428 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13252, #13253, #13258, #13259, #13338, #13426 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13260 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13423, #13424, #13493, #13494, #13524, #13525 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13030 `K <- (Ba<=0, ID<=7, Mg<=1.3, Si<=1.4) [RHS<=0.8]` | #13106, #13151, #13257, #13290, #13337, #13398, #13425, #13554 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13033, #13045, #13075, #13186, #13187, #13188, #13190, #13191, #13192, #13212, #13307, #13317, #13371, #13481, #13482 | condizione ridondante × 15 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13034, #13076, #13134, #13211, #13222, #13272, #13316 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13072, #13324 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13070, #13073, #13091, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13315, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 20 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13041, #13172, #13518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13043, #13469, #13477, #13538, #13539 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13216, #13275, #13312, #13367, #13370, #13458 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13150, #13175, #13280, #13335, #13336, #13433, #13434, #13450 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13047 `K <- (Al<=0.4, Ba<=0, ID<=14, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13397 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13054, #13064, #13065, #13289, #13429 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13197 `K <- (Ca<=0, ID<=13, Si<=1) [RHS<=0.8]` | #13058, #13059, #13198, #13265, #13278, #13279, #13284, #13443, #13454, #13520, #13521, #13529, #13530, #13531, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13346, #13527 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13062, #13063, #13143, #13182, #13227, #13345, #13526, #13532 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13105 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #13066, #13136, #13156, #13195, #13341, #13343, #13557, #13559 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418, #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13234, #13293, #13294, #13376, #13475 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13081, #13097, #13139, #13213, #13314, #13372, #13387, #13471, #13517, #13536 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13171, #13295 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13082 `K <- (Ba<=2, Ca<=1, Na<=0.5, Type<=1) [RHS<=0.8]` | #13080 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13140, #13141 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13422, #13509, #13510, #13537 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13090, #13114, #13165, #13297, #13305, #13306, #13309, #13311, #13332, #13353, #13368, #13369, #13374, #13377, #13386, #13417, #13420, #13503, #13511, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 24 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13413 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=1.5) [RHS<=0.8]` | #13093, #13574 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13248 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #13095, #13296, #13357 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13168, #13174, #13236, #13318, #13408, #13561, #13568 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13391 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13099, #13102, #13116, #13207, #13350, #13457, #13496, #13512 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13121, #13208, #13220, #13347, #13421, #13460, #13461, #13514 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13204 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=0.8]` | #13101, #13209 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13137, #13194, #13348, #13390 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13474, #13479 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13522, #13546 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13119, #13405, #13558, #13575 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13115, #13298, #13328, #13355, #13508 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13118, #13124, #13351 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13219 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #13120, #13221, #13459, #13462, #13501 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13125 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=1, Type<=0) [RHS<=0.8]` | #13127, #13349 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13126, #13310, #13375, #13384, #13513, #13535, #13566, #13569 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13323 `K <- (Al<=1.5, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13131, #13132, #13308, #13352 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13144 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13545 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #13145, #13146, #13148, #13157, #13243, #13244, #13247, #13437, #13483, #13488, #13489 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13147 `K <- (Ba<=0, Ca<=2, ID<=13, Si<=0.6) [RHS<=0.8]` | #13177, #13178, #13438, #13440, #13452, #13453, #13484, #13485, #13490, #13492, #13495 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13160 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.4) [RHS<=0.8]` | #13436 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13161, #13548 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13582 `K <- (Ca<=1, ID<=7, Na<=1.5) [RHS<=0.8]` | #13163, #13200, #13226, #13285, #13455, #13523, #13583 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13476 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13224, #13241, #13242, #13262 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13263 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13181, #13261, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13439 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=15, Na<=0.4) [RHS<=0.8]` | #13179, #13344, #13491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13334 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=1.3, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13427, #13435, #13487 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13203, #13302, #13322, #13360, #13366, #13379, #13381, #13419, #13463, #13464, #13504 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13214, #13373 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13217, #13249, #13303, #13304, #13382, #13533, #13567 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13378, #13380 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13264, #13472, #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13553 `K <- (Al<=0.5, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13228 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13269 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1) [RHS<=0.8]` | #13229, #13286, #13550, #13552 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266, #13267, #13282, #13430, #13431, #13449, #13542 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13268, #13281, #13283, #13432, #13543 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13291, #13560 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13321, #13325, #13354, #13362, #13385 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13365, #13465, #13519 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13467, #13473, #13570 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13401 `K <- (Al<=1.2, Ba<=0, Na<=0.1, Si<=0.8, Type<=3) [RHS<=0.8]` | #13400, #13406, #13409 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13544 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13873 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #13584, #13596, #13601, #13602, #13603, #13604, #13635, #13638, #13640, #13642, #13643, #13644, #13645, #13646, #13686, #13688, #13690, #13697, #13698, #13699, #13713, #13741, #13756, #13757, #13758, #13760, #13761, #13780, #13784, #13811, #13821, #13824, #13828, #13852, #13920, #13962, #13991, #14024, #14047, #14051, #14111, #14147, #14152, #14219, #14220, #14224, #14227, #14235, #14300, #14301, #14305, #14306, #14307, #14308, #14309, #14324, #14327 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #14003, #14198 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13586 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #14004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13587 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13588, #13681, #13682, #13740, #13968, #14086, #14089, #14119, #14279, #14281 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13589, #13744, #13748, #14027, #14049, #14075, #14090 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #13597, #13599, #13990, #14197, #14200, #14201 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #13738, #14218 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13742, #14217, #14221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13598, #13600, #13996, #14001, #14146, #14202 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13608, #14127, #14132, #14133 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13703, #13803, #13849, #13892 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13611, #13725, #13731, #14059, #14269, #14283 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13994 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13879, #13947, #13989, #14041, #14243, #14270 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13752, #13770, #13772, #13939, #14112, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 19 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14022 `K <- (Ca<=1, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #13933, #14060, #14140, #14176, #14178, #14276 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13676 `K <- (Al<=1.1, Ba<=0, ID<=3, Mg<=0.7) [RHS<=0.7]` | #13620, #13980, #14025, #14153 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13692, #13718, #13789, #13790, #13889, #13898, #13901, #13921, #13950, #14079, #14185, #14188, #14189, #14302 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13949, #14007, #14077 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13678 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13623, #13634, #13654, #13785, #13854, #13902, #13903, #13945, #13951, #13975, #14110, #14151, #14186, #14230, #14249, #14299 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13745 `K <- (Ca<=1, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13627, #13791, #13982, #13983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13825 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.2) [RHS<=0.7]` | #13626, #13830 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13679, #13693, #13694, #13696, #13823, #13826, #13895, #14080, #14081, #14082, #14084, #14192, #14193, #14261, #14304 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13630, #13797, #13799, #13801, #13984, #13985, #13986 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14260 `K <- (Al<=0.3, Ba<=0, Ca<=2, ID<=13, Si<=0.4) [RHS<=0.7]` | #13633, #14252, #14254 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13641, #13806 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13647, #13974, #13977, #14184, #14239 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13648, #14121 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13816 `K <- (Ba<=0, ID<=2, Si<=1.4, Type<=0) [RHS<=0.7]` | #13649, #13788, #13953, #13979, #14123, #14187, #14317 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13650, #13651, #13755, #14124, #14126 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13652, #13700, #13948, #13952 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14238 `K <- (Al<=1.1, Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #13653, #13669, #14037 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13658 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.4, Type<=1) [RHS<=0.7]` | #13909 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13659, #14044, #14045, #14242, #14247 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14293 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.9, Type<=1) [RHS<=0.7]` | #13660, #13904, #14102 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13842, #13881, #13883, #13914, #13936, #13964, #13966, #13993, #14012, #14034, #14066, #14096, #14138, #14271, #14273, #14316 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13754, #14234 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #14232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13987 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13665, #13870, #13928, #13929, #13931, #14011, #14144, #14265, #14266 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #13882, #14040, #14237, #14268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14257 `K <- (Ba<=0, Ca<=4, ID<=1) [RHS<=0.7]` | #13670 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13976 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13820, #14259, #14297 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13685 `K <- (Al<=1, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #13684, #13739, #14005, #14199 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747, #13782, #14298 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13691 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14083, #14253 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14094, #14109, #14128, #14131 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13712 `K <- (Ca<=1, ID<=2, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13783 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13715 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13786, #13887 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13766 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13798, #13894 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14118 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #13733, #13769, #13841, #13905, #13907, #13932, #13960, #14015, #14019, #14023, #14069, #14113, #14155, #14158, #14165, #14177, #14275 | condizione ridondante × 9; sbilanciata × 8 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13734, #13860, #13918 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #14072 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13749, #13753 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13781 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #13763, #13851, #13897, #13923, #14026, #14258, #14303 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13774, #13912, #14042, #14099, #14101, #14294, #14295 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #13773, #13777, #13911 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13843, #13940, #14018, #14021, #14056, #14061, #14062, #14065, #14067, #14068, #14274, #14310, #14313 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #13792, #13896, #14006, #14229, #14241 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13888, #14078 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13795 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.4, Si<=0.8) [RHS<=0.7]` | #14256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802, #13981 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13876 `K <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13819, #13970, #13978, #13995, #13997, #14046, #14145, #14148, #14226, #14272 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14009 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #13833, #13925, #13926, #13930, #14263, #14328 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #13864, #13867, #13899, #13922, #13941, #13942, #14043, #14048, #14116, #14150, #14154, #14223, #14225, #14251 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13937, #13943, #14286 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13958, #13959, #14017, #14036, #14117, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13857, #13858, #13859, #13862, #13878, #13906, #13908, #14115, #14137, #14141, #14160, #14206, #14285 | condizione ridondante × 8; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13839, #13886, #14139, #14143 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13853 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #13924, #13927, #14008 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13973 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13855, #14149 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13884, #13913, #13934, #13988, #14291 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14028, #14063, #14064, #14282, #14287, #14296 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #13877, #14114, #14169, #14236 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13935 `K <- (Ba<=2, Ca<=2, Na<=1.5, Si<=0) [RHS<=0.7]` | #14278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #14290 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13954, #13955, #13961, #14035, #14053, #14156, #14161, #14162, #14170, #14171, #14172, #14173, #14179, #14180, #14182, #14204, #14207, #14211, #14212, #14213, #14214, #14244, #14248, #14292 | condizione ridondante × 24 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13956, #13957, #14174, #14203 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13999, #14054, #14055, #14288 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14010 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #14264 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #14255 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14088 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14091 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14092, #14093 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14106 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #14130 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #14129 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14181, #14215 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #14167 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14900, #14955, #14956, #14961, #15193 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14485, #14578, #14583, #14981, #15165, #15207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14448, #14475, #14478, #14614, #15369 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15334, #15357, #15359 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14375, #14462, #14466, #14623, #14894, #14921, #14931, #14987, #15035, #15041, #15159, #15200, #15331 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #14634 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14345, #14371, #14450, #14451, #14560, #14620, #14692, #14916, #14980, #15034, #15053, #15102, #15145, #15146, #15256, #15257 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14346 `K <- (Al<=1, Ca<=1, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14596, #14757, #14847, #14991, #15209, #15295 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14539 `K <- (Ba<=0, Mg<=0.1, Na<=1.1, Si<=0.8, Type<=0) [RHS<=0.6]` | #14347, #14509, #14579, #14848, #15045, #15190, #15210 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14348, #14421, #14423, #14424, #14428, #14431, #14432, #14435, #14443, #14489, #14519, #14524, #14525, #14557, #14559, #14580, #14610, #14611, #14713, #14756, #14799, #14859, #14863, #14919, #14920, #15048, #15049, #15054, #15055, #15058, #15103, #15112, #15127, #15205, #15230, #15231, #15242, #15243, #15254, #15270, #15271, #15277, #15379, #15384 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14854, #14871, #15174 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14350, #14667, #14826, #15175, #15180, #15206, #15248, #15287 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14352, #14480, #14481, #14657, #14870 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14733 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14353, #14369, #14482, #14553, #14571, #14650, #14792, #14868, #14869, #15073 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655, #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14356 `K <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14643, #14646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14599, #14644, #14647, #14648 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14359, #14365, #14366, #14414, #14836, #15003 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14363 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14361, #14653 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14362 `K <- (Al<=0.8, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14831, #15000 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14364 `K <- (Al<=0.5, ID<=12, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14654, #14770, #14829, #15005 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14370, #14838, #14840 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14624 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14373, #14454, #14458, #14695, #14777, #15033, #15255 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14417, #15208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14379, #14385, #14389, #14392, #14463, #14521, #14603, #14813, #15224 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #15247 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14380, #14401, #14402, #14814 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14425, #14464, #14523, #14581, #15107, #15244, #15272 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14819 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14390, #14396, #14407, #14409, #14410, #14411, #14817 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14391 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14839, #14841 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14393, #14406, #14598, #14716, #15021, #15046, #15086 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14538 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #14394, #14404, #14510, #14540, #14719, #14816, #15009, #15010, #15012, #15044, #15047, #15083, #15133, #15137, #15181, #15183, #15191, #15211, #15225 | sbilanciata × 10; condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14405, #14416, #14597, #14818 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14397, #14399, #14761, #14763, #14765, #14825, #15016, #15017, #15227, #15293, #15294 | condizione ridondante × 11 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14398, #14762, #15018, #15228 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14400 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14823, #15028, #15169 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14408 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.6]` | #14413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #14412, #14641, #15274 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14415 `K <- (Al<=1.3, Ba<=0, ID<=4, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14419, #14717 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14723 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14637, #15386 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14426 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14429, #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14427 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.5) [RHS<=0.6]` | #14522, #14766, #14821, #14835, #15106, #15229, #15232, #15245 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14601, #14671 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15027 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14602, #14682, #15160 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #14587, #14918, #15011, #15023 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14486 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #14439, #14491, #14492, #14494, #14504, #14518, #14520, #14544, #14555, #14621, #14732, #14806, #14892, #14902, #14905, #14913, #14914, #15051, #15141, #15143, #15148, #15149, #15154, #15223, #15233, #15235, #15236, #15239, #15240, #15241, #15283, #15284, #15285, #15330 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14440 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #14567, #14568, #14793, #15153, #15289 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14827, #15084 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14468, #14469 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15367 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15164 `K <- (Al<=1.1, Ba<=0, Ca<=2, Na<=0) [RHS<=0.6]` | #14459, #14691, #15199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14471 `K <- (Al<=0.9, Ba<=0, ID<=15, Na<=0) [RHS<=0.6]` | #14592, #15118, #15168 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14474, #15368 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14574, #14577, #14608, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14505, #15212, #15310 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14938, #14953, #15037 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14808, #14985, #15307, #15308 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14501, #14554, #14798 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #14752, #14753, #15196, #15197, #15220, #15321 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14508 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #14928, #15094, #15296 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14735, #14737, #14738, #14743, #14755, #15184, #15185, #15187 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14512 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #14516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14514 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14513, #15221 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14558 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #14515, #15087 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14517 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.9, Type<=1) [RHS<=0.6]` | #14736, #15039, #15101, #15186, #15189, #15213 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14530 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #14572, #14573, #14709, #14852, #15080, #15362 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14710, #15081 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #14658 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14543, #14627, #14807, #14926, #15059, #15067, #15092, #15265, #15336, #15345, #15346, #15351 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14890 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14545, #14754, #14786, #14788, #14966, #15158, #15198, #15216, #15219, #15318 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14548, #15204 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14550 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #14943, #14947 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14727 `K <- (Al<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #14552, #14734, #14885 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14556 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #15215, #15222 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833, #15111 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14582, #14638, #14764, #14822, #14995, #15019, #15117, #15178, #15246, #15291 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15280 `K <- (Al<=0.7, Ca<=1, ID<=3, Mg<=0.3) [RHS<=0.6]` | #14590, #14591, #15126 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14594 `K <- (Ba<=0, Ca<=4, ID<=1, Na<=0.8) [RHS<=0.6]` | #15177 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14600, #14767, #14769, #14993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14604, #14606, #14929, #14933, #14937, #15090, #15300, #15302, #15303, #15304 | sbilanciata × 10 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #14605, #14934, #14939, #14971, #14974, #15040, #15088, #15301, #15325, #15326 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14607 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0, Si<=1) [RHS<=0.6]` | #15038 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703, #14707 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14633 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14701, #15076, #15339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14824, #14997, #15020, #15120, #15170, #15292 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14640 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14689, #14828, #14998, #15014, #15015, #15121 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14651 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14659 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #15311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14661 `K <- (Al<=0.7, Mg<=0.2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #15004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14664 `K <- (Al<=0.2, Mg<=1.5, Na<=0.3, Si<=0.2, Type<=4) [RHS<=0.6]` | #14784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14679, #15171 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14680 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14728, #14794, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14843 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14874, #15176 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14957, #14958 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14700, #14746, #14749, #14779, #14781, #14959, #15192 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #14704, #14705, #15370 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14714, #15134, #15135, #15136, #15182 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15057 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #14722, #14942, #15036, #15091, #15260 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744, #14750, #15072, #15075 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14745, #14747, #14778, #14783, #15194, #15214, #15218 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14748, #15195, #15315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14994 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14759, #14760, #14992 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14795 `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]` | #15063, #15064, #15066, #15068, #15069, #15070, #15140, #15142, #15144, #15150, #15151 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14927, #15297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #14896, #14944, #15309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #15305, #15306 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14941, #14949, #15089, #15259 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15109 `K <- (Ba<=0, Ca<=2, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14820, #15008, #15105, #15167 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14844 `K <- (Ba<=1, ID<=5, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #14850 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14851 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=1.5) [RHS<=0.6]` | #15267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14873 `K <- (Al<=0.2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #15006 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #15366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14950, #14984, #14986 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352, #15356 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14936 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #14940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14946 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14951 `K <- (Al<=1.5, Ba<=0, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14967, #15319 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14968 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15316, #15322 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14970, #15320 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14982, #15328 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14996 `K <- (Ca<=1, ID<=5, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #15001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15116 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #15013, #15119 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15030 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #15108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15123 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=11, Na<=0.3) [RHS<=0.6]` | #15122, #15125 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #15139 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15161 `K <- (Al<=1.3, Ba<=0, Fe<=0, ID<=4, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #15378, #15385 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15172 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15453, #15621, #15647, #15648 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15435, #15491 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15393, #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15394, #15396, #15522, #15528, #15531, #15599, #15600, #15618, #15619, #15625, #15629, #15630, #15653, #15654, #15656 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15398, #15532, #15533, #15622, #15649 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15403, #15407, #15422, #15431, #15467, #15471, #15490, #15553, #15554, #15560, #15581 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15499, #15538 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15433, #15495, #15611 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15428 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15429, #15615 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15434 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #15591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15442 `K <- (Ba<=1, ID<=2, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15439, #15440, #15458, #15492 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15488 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15441, #15489, #15497 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15443 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #15520, #15637 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15457, #15624 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15455 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #15510, #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15478 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #15464, #15580, #15588, #15633, #15634 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15537 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=1.1) [RHS<=0.5]` | #15658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15681 `K <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #15685, #15722, #15723, #15724, #15736, #15737, #15768, #15770, #15791, #15805, #15806, #15810, #15820, #15821, #15822, #15824, #15826 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15855 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15682 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15875 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #15721, #15797, #15803, #15872 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15735, #15783, #15873 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #16006 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #15887, #15888, #15925, #15946, #15960, #16034 | condizione ridondante × 6 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #15918, #16007 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15894, #15895, #15899, #15911 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #15900 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15958, #16020, #16022, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #16032 `K <- (Al<=0.8, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #15927, #15928, #15929, #15986, #16009, #16025 | condizione ridondante × 7 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #16016, #16026 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #16039 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #16061, #16144, #16149, #16150, #16152, #16270, #16278 | condizione ridondante × 7 |
| RHS=K, soglia 0.2 | #16265 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16259, #16272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #16484 `Ca <- (Type<=15) [RHS<=11]` | #16479, #16480, #16481, #16482, #16483 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502, #16504 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #16499 `Ca <- (Mg<=1.5, Type<=3) [RHS<=9]` | #16493, #16496, #16497, #16503 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16494, #16505, #16507 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16513, #16525, #16528 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16530 `Ca <- (Na<=1.5, Type<=2) [RHS<=8]` | #16515, #16519, #16520, #16524, #16526 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16521, #16527, #16538 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16540 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #16594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16610, #16627 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16561, #16573, #16584, #16586, #16602, #16608, #16614, #16628 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16546 `Ca <- (Mg<=1.5, Na<=0.6) [RHS<=7]` | #16585 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16577 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16554 `Ca <- (Al<=0.9, Ba<=0, Si<=1.5) [RHS<=7]` | #16600 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16559 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16620 `Ca <- (Al<=0.4, ID<=15, K<=0.3) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565, #16609 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16572, #16578 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16593, #16597 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16612 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.7) [RHS<=7]` | #16603 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16617 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16632, #16633, #16674, #16754 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16634 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #16689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16771 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16760 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16678, #16716, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16710, #16730 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16782, #16788 | condizione ridondante × 12 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16780 `Ca <- (Ba<=0, K<=1.5, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16653, #16738, #16741 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16656 `Ca <- (Al<=0.8, K<=1.3, Na<=0.8, Si<=1.1) [RHS<=6]` | #16659, #16723 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16657 `Ca <- (Al<=0.7, K<=1.3, Na<=1.2, Si<=1.5) [RHS<=6]` | #16661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16663 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672, #16682 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16717 `Ca <- (ID<=15, Mg<=1.5) [RHS<=6]` | #16677, #16712, #16731, #16786 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16680 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16684 `Ca <- (Al<=0.2, Si<=1.1, Type<=1) [RHS<=6]` | #16766, #16793 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16765, #16797 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16729 `Ca <- (ID<=15, K<=1.3, Na<=0.8, Si<=1.5) [RHS<=6]` | #16693, #16709, #16711 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16694 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=6]` | #16761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16725, #16783 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16785 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #16701 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16763 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16746 `Ca <- (Al<=0.7, Na<=0.6, Si<=1.5, Type<=1) [RHS<=6]` | #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753, #16811 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16767 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #16800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17113 `Ca <- (ID<=4, K<=1.5, Na<=0.4) [RHS<=5]` | #16814, #17130, #17186 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17104, #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16819 `Ca <- (Al<=0.1, ID<=10, Na<=1.5) [RHS<=5]` | #16990 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16855 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #16820, #17119 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16824 `Ca <- (Al<=0.5, Na<=0.3, Si<=0.5) [RHS<=5]` | #17044 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16825 `Ca <- (Al<=0.4, Na<=0, Si<=1.5) [RHS<=5]` | #16863, #17147 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #16864, #16867, #16964, #16996, #17180 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16829 `Ca <- (Al<=0.8, Na<=0.6, Si<=0.1) [RHS<=5]` | #16830, #16917, #17019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16831, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16835 `Ca <- (ID<=4, Si<=0.2) [RHS<=5]` | #16986, #17087 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16871, #16883, #16884, #16907, #16908, #16910, #16911, #16955, #16999, #17000, #17002, #17013, #17014, #17017, #17056, #17094, #17098, #17107, #17175, #17197, #17198, #17199 | condizione ridondante × 24 |
| RHS=Ca, soglia 5 | #17016 `Ca <- (Al<=1, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=5]` | #16837, #16872, #17001, #17015, #17075 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16839 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Type<=4) [RHS<=5]` | #16881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #17165, #17168 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16870, #16886, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17071 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Si<=0.6) [RHS<=5]` | #16849, #16850, #17178 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16853, #16932, #16943, #16992, #17076 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #17185 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #17131 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17118, #17127 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16963 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #16858, #17152 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17155 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=5]` | #16869, #16925, #17109 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16874, #16974, #16975, #16976 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16983, #17187 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16981 `Ca <- (Al<=0.8, ID<=11, Na<=0.4, Si<=1.5) [RHS<=5]` | #16877, #16977 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16879 `Ca <- (Al<=0.2, Ba<=2, K<=1.2, Mg<=1.4) [RHS<=5]` | #16880, #16882, #17200 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16885 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16966 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16887 `Ca <- (Al<=0.4, K<=0.5, Na<=1.1, Si<=0.7, Type<=0) [RHS<=5]` | #16890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16971 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #16967 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17171, #17173 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #17156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16901 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #16904, #16905, #17092, #17096, #17097, #17143, #17160, #17196 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16998 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16903, #16947 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #17024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16913 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.7, Type<=1) [RHS<=5]` | #17021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16914 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #17026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16915 `Ca <- (Al<=0.3, Na<=1.5, Si<=0.5, Type<=1) [RHS<=5]` | #17018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16920 `Ca <- (Al<=0.5, Na<=0.9, Si<=0.3, Type<=1) [RHS<=5]` | #17030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17031 `Ca <- (Al<=0.7, K<=1.2, Na<=0.9, Si<=0.2) [RHS<=5]` | #16921, #16923, #17033 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17103 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #16993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16994 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16935, #17038 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #17048 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16940 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #16938, #16941, #17036 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16945 `Ca <- (K<=0.3, Na<=0.4, Si<=1.4) [RHS<=5]` | #16939, #17034 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #16944 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16946 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #17095, #17145 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17144 `Ca <- (Al<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17146, #17163, #17169, #17176 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #16957 `Ca <- (Al<=0.7, K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=5]` | #16991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16969 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16973 `Ca <- (Al<=0.4, ID<=15, Na<=0.9, Si<=1.5, Type<=1) [RHS<=5]` | #16978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17086 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #16988 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #17100, #17129, #17172 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17035 `Ca <- (Al<=0.7, K<=0.3, Na<=0.9, Si<=1.4) [RHS<=5]` | #17039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #17045 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #17050, #17051, #17052 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #17115 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17117 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17158 `Ca <- (Mg<=0, Na<=0.6, Si<=1.2) [RHS<=5]` | #17067, #17108 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17114 `Ca <- (ID<=13, K<=0.5, Na<=0) [RHS<=5]` | #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #17132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #17193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17442 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0) [RHS<=4]` | #17206, #17220 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17659 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #17209, #17213, #17346, #17351, #17359, #17438, #17476, #17613 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17457, #17558, #17565, #17617, #17619, #17667 | condizione ridondante × 11 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17284, #17332, #17356, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17217 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17254, #17471, #17548 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17606, #17645 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17673 `Ca <- (Al<=0.1, Ba<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=4]` | #17222 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17675 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #17223, #17676 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224, #17313, #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17226, #17227, #17229, #17237 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17371, #17475, #17478, #17480, #17486 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17262, #17265, #17397, #17583 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17395, #17403 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17461 `Ca <- (Al<=1, Ba<=0, Mg<=0.7, Si<=1.5) [RHS<=4]` | #17246 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17456 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17450, #17501, #17564, #17671 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17250, #17532 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17603, #17644 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17472 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17621 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #17257 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17259, #17394, #17626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17260, #17396 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17266 `Ca <- (Al<=0.7, ID<=15, K<=1.5, Na<=1.4, Si<=0.2) [RHS<=4]` | #17263, #17268, #17398, #17399 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17267 `Ca <- (Al<=0.6, ID<=15, K<=1.5, Na<=1.5, Si<=0.2) [RHS<=4]` | #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17270 `Ca <- (Al<=0.6, ID<=15, K<=1.5, Na<=0.9, Si<=0.3) [RHS<=4]` | #17269, #17272, #17401, #17402 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17464 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=4]` | #17278, #17342, #17445, #17467, #17468, #17531, #17638 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17550 `Ca <- (K<=1.3, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #17281, #17511, #17551, #17554 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17352 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #17286, #17299 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17292 `Ca <- (Al<=0.7, K<=0.4, Na<=1.4, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17302 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17355 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17354 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17303 `Ca <- (Al<=0.7, K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17304 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17296, #17485 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17300, #17500 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17350 `Ca <- (Al<=0.3, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17316 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Type<=0) [RHS<=4]` | #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17427, #17602, #17620 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17321, #17326, #17338, #17443, #17444, #17451, #17469, #17510, #17530, #17543, #17544, #17555, #17556, #17561, #17637, #17669, #17672 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17330 `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17325, #17446, #17545, #17598, #17611, #17615, #17636 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17357, #17652 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17335 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | #17447, #17666 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17337 `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | #17358, #17668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17640 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17462 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17646, #17647 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17499 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17365 `Ca <- (K<=1.2, Na<=0, Si<=0.5) [RHS<=4]` | #17431, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17373, #17386, #17483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17380, #17553, #17641, #17642, #17670 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17655 `Ca <- (Al<=0.4, Mg<=1.5, Na<=0.9, Si<=1.5) [RHS<=4]` | #17382, #17605 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385, #17546 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17653 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17387, #17562 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17391 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #17604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17623 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17493 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17460 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=0.5) [RHS<=4]` | #17448, #17449, #17528 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17459 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Si<=1.1) [RHS<=4]` | #17529 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17487, #17491, #17495 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17504, #17627, #17629, #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 4 | #17505 `Ca <- (Al<=0.3, ID<=6, K<=0.1, Na<=1.4) [RHS<=4]` | #17508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17534 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #17512, #17591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17563 `Ca <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=4]` | #17654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17579, #17580, #17581 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17584, #17585 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17681, #17682, #18631, #18632, #19009, #19010, #19015, #19016, #19069, #19070 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17965 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #17683, #18581, #18930 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17986 `Ca <- (Al<=0.9, ID<=14, Mg<=0.7, Na<=1.1) [RHS<=3]` | #17684, #17685, #17686, #17975, #17980, #17981, #17984, #17990, #17992, #18292, #18300, #18303, #18473, #18503, #18506, #18507, #18705, #18713 | sbilanciata × 10; condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18753 `Ca <- (ID<=1, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17687, #17963, #18490, #19110 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17688 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #18338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17689 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #17696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18316 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17690, #18213, #18938, #18939, #19042 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17692 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17758 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #17695, #17720, #17778, #17779, #17780, #17915, #17918, #18228, #18229, #18234, #18238, #18239, #18251, #18257, #18356, #18452, #18453, #18688, #18981, #19080, #19081, #19085, #19092 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17699, #17824, #17936, #17952, #18273, #18275, #18276, #18405, #18412, #18462, #18549, #18555, #18557, #18566, #18652, #18691, #18960, #19057, #19063, #19065 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #18210, #18349, #18793 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17703, #17721, #18216, #18344, #18780 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17705 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #18309 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18491 `Ca <- (ID<=13, K<=1.4, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17711, #18290, #18702, #18858 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17713 `Ca <- (ID<=13, K<=1.5, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #17712, #17959, #18859, #18861, #18863, #19104 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18607, #18997 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #17718, #18980, #18989, #18990, #18991 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18987 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18658 `Ca <- (Al<=0.1, Ba<=0, Na<=0.5, Si<=0.5, Type<=1) [RHS<=3]` | #17724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17727, #17728, #17729, #17731, #17732, #17733, #17739, #18669, #18727, #18729, #19095, #19097 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #17846, #18001, #18377, #18378, #18400, #18629, #18637, #18725, #18726, #18850, #19008, #19013, #19019 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #17750, #17852, #17854, #17856, #18155, #18371, #18385, #18388, #18389, #18871, #18881 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17752, #18270, #18422, #18474, #18738, #18851, #18853, #18867, #18868, #18877, #19108, #19109 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17753, #17849, #17850, #17851, #17853, #18383, #18384 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18477, #18478, #18488, #18645, #18888, #18889 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17974 `Ca <- (Al<=1.2, ID<=7, Mg<=0.9, Na<=1.3) [RHS<=3]` | #17757 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #17759, #17907, #18568, #18570 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17765, #17894, #17899, #17901, #18243, #18358, #18572, #18576 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17880, #17908, #17909, #18332, #18598, #18741 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17882, #17893, #18575 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17865, #17866, #17896, #17898, #17900, #18362, #18571 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17768 `Ca <- (Al<=0.5, K<=0, Na<=1.1, Type<=0) [RHS<=3]` | #17884, #18323, #18580 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17771 `Ca <- (ID<=15, K<=0.6, Mg<=1.5, Si<=1) [RHS<=3]` | #17769, #17770, #17776 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #17983 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17773, #17774, #17775, #17994 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17777, #17988, #18509, #18511, #18860, #18864 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17781 `Ca <- (Al<=0.1, Ba<=2, K<=0.5, Mg<=1.3, Si<=1.5) [RHS<=3]` | #19116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17782 `Ca <- (Al<=0.1, Ba<=2, K<=0.5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #19123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18515 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #17783, #17787, #18244, #18521 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19001 `Ca <- (Ba<=0, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17788 `Ca <- (Al<=0.1, Ba<=2, K<=0.7, Mg<=1.5, Si<=1) [RHS<=3]` | #18687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17793 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.5, Si<=1, Type<=0) [RHS<=3]` | #17794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17958, #18112, #18433, #18460, #18921, #18926 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17798 `Ca <- (Ba<=1, Mg<=0.7, Na<=1.4, Si<=0.9, Type<=2) [RHS<=3]` | #17796, #18683, #18895 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17806 `Ca <- (Ba<=1, Mg<=0.7, Na<=1, Si<=1, Type<=2) [RHS<=3]` | #17797, #17804, #18893, #18928 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #18031, #18113, #18114, #18819 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #17802, #18192, #18194, #18900, #18961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17807, #18682 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17957, #18406, #18417, #18567 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17809, #17925, #17951, #18116, #18140, #18444 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17810 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #17821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18527 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=1.5, Si<=1) [RHS<=3]` | #17811, #17930, #18551, #18552, #18554, #18919 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17813 `Ca <- (Ba<=2, Mg<=0.7, Na<=1.5, Si<=0.1, Type<=4) [RHS<=3]` | #17815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17814 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17816, #18137, #18250 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17818 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17820 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.3, Si<=1.4, Type<=2) [RHS<=3]` | #17819, #18428, #18438, #18924 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17822 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #18920 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18185 `Ca <- (Al<=0.9, K<=0.6, Mg<=1.3, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17825, #17829, #17832 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17826 `Ca <- (Al<=0.5, Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5, Type<=3) [RHS<=3]` | #17827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #17828, #18039, #18102 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18424, #18425, #18432 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #17831, #18894, #18899, #18903, #18907, #18911 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18181 `Ca <- (Al<=0.9, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.1, Type<=1) [RHS<=3]` | #17833, #18441 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17939 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=1.4, Si<=0.8) [RHS<=3]` | #17834, #18032, #18045, #18089, #18430, #18431, #18623 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17836 `Ca <- (Al<=0.6, ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17848, #17860 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17839 `Ca <- (Al<=0.5, ID<=12, K<=1.5, Na<=0.8, Si<=0.3) [RHS<=3]` | #17838, #18368, #18369 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19027 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #17840, #18285, #18390, #19003 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17841, #19033, #19113 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #17842, #17844, #18165, #18873 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18280, #18282, #18635, #19068 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17847, #18381, #19002 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #17855, #18006, #18284, #18372, #18386, #18387 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #17903, #18619 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17862, #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18363 `Ca <- (Al<=0.2, K<=0.1, Si<=0.4, Type<=0) [RHS<=3]` | #17867, #17868 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17869 `Ca <- (Al<=0.8, K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17872 `Ca <- (Al<=0.3, K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #17875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17879 `Ca <- (Al<=0.8, K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17888, #17897 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17890 `Ca <- (Al<=0.7, K<=0.4, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #17891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18616 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #17902, #17904, #17905 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17906, #18603 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #17910, #18223 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17956, #18084, #18098, #18429 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17920 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=1.2) [RHS<=3]` | #17921, #17944 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18279 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17923, #17938, #18030, #18040, #18048, #18085, #18109, #18126, #18183, #18187, #18436, #18437, #18804 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17924 `Ca <- (Ba<=0, K<=0.9, Mg<=1.2, Na<=1.4, Si<=1.2) [RHS<=3]` | #17945, #18086, #18543 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17926, #18148, #18149, #18247, #18447, #18461 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18524 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.2, Si<=1.3) [RHS<=3]` | #17928, #18525, #18526, #18536, #18539, #18540, #18548, #18918 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #17934, #18100, #18442 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18410 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=3]` | #17932, #18546, #18559 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17935 `Ca <- (Ba<=1, K<=0.9, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #18143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18021, #18053, #18054, #18094 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17941 `Ca <- (Ba<=0, K<=1.5, Mg<=1.2, Na<=1.5, Si<=0.6) [RHS<=3]` | #18553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17942 `Ca <- (Ba<=1, K<=1.5, Mg<=0.8, Na<=0.2, Si<=0.8) [RHS<=3]` | #17943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18541 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=3]` | #17947, #18093 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18060 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=3]` | #17948, #18117, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18830 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17950, #18167, #18177, #18248, #18440, #18463, #18464 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #17953, #18076, #18111, #18407, #18528, #18530, #18531, #18542, #18731, #18732, #18843 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17955, #18271, #18739, #18740, #18750, #18777, #18778, #18994, #19054 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18287, #18499, #18854, #18885 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18467 `Ca <- (ID<=5, Mg<=1.5, Na<=0.4, Si<=1.4) [RHS<=3]` | #17964, #18498 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17985 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17966, #19005 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #17971, #17973, #18305, #18468, #18470, #18471, #18584 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18161, #18288, #18289, #18710 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18295, #18296, #18704 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19112 `Ca <- (ID<=15, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #17995, #18865, #19111 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18376, #19006 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #19020, #19021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18004, #18373, #18479, #18489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19028 `Ca <- (Al<=0.6, ID<=9, K<=1.5, Si<=0.3) [RHS<=3]` | #18005, #19024 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #18374, #19025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #18009, #18269, #18415, #18730, #18943, #18996 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18964 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18012 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18022 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1, Si<=1.1) [RHS<=3]` | #18014, #18027 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18841, #18842, #19127 | condizione ridondante × 15; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18018 `Ca <- (Al<=0.6, K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #18019, #18096 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18023 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=3]` | #18768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18772 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=3]` | #18024, #18765, #18771, #18963, #18965 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #18026, #18049, #18090, #18108, #18457 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18977 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1, Type<=1) [RHS<=3]` | #18028, #19122 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18241 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=3]` | #18029, #18242, #18329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #19129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19134 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Si<=0.9, Type<=1) [RHS<=3]` | #18035, #18041 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18733 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=3]` | #18038, #18129, #18175, #18343, #18747, #18822, #19126 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #18043, #18073 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #18044, #18064, #18071 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #18046, #18435, #19132 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #18047, #18128, #18459, #19119 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18052 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5) [RHS<=3]` | #18130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18153 `Ca <- (K<=0.5, Mg<=1.5, Na<=0.7, Si<=1.5, Type<=4) [RHS<=3]` | #18055, #18136 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19131 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=3]` | #18057, #18074, #19118, #19128, #19130 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18061, #18110, #18144, #18426, #18427 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18840 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.3) [RHS<=3]` | #18063 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18068 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18565 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18075 `Ca <- (Al<=0.2, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #19115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18077 `Ca <- (Al<=0.8, Mg<=1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #18184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18992 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.4, Type<=3) [RHS<=3]` | #18079, #18120 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18952 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #18081, #18752, #18951, #18995 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18941 `Ca <- (Al<=1.2, Mg<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18999 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18092 `Ca <- (Al<=0.7, Ba<=1, K<=0.8, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=3]` | #18083, #18087, #18091, #18095 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18097 `Ca <- (Al<=0.6, Ba<=1, K<=1, Mg<=1.5, Na<=1.5, Si<=0.8) [RHS<=3]` | #18101, #18625 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18104 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.5, Si<=1.2, Type<=1) [RHS<=3]` | #18103, #18127 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #18107, #18611 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #18118, #18124, #18125, #18182, #18826 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18845 `Ca <- (K<=1.2, Mg<=1, Na<=0.1, Si<=1.4) [RHS<=3]` | #18121, #18122 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18795 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18134, #18197, #18198, #18212, #18217, #18791 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18135 `Ca <- (K<=0.6, Mg<=1.5, Na<=1, Si<=1.4, Type<=1) [RHS<=3]` | #18142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18836 `Ca <- (K<=1, Mg<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #18139, #18146, #18178, #18179, #18253, #18833 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #18147, #18151, #18171, #18458, #18624, #19121 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18162, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18875 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18508 `Ca <- (ID<=15, K<=0.4, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18160, #18281 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18500 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=0.2) [RHS<=3]` | #18163 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18173 `Ca <- (K<=0.9, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=3]` | #18983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18176, #18351, #18352, #18743 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188, #18766, #18787 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18189 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18190 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=1.3, Type<=2) [RHS<=3]` | #18207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18206 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.3, Type<=3) [RHS<=3]` | #18191, #18958 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18784, #18959 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18195 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #18798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18196 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #18901, #18905 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18199, #18200, #18906, #18967, #19045, #19051, #19062 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18201 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.3, Type<=1) [RHS<=3]` | #18904 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18202, #18319, #18532, #18533, #18534, #19049 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18203, #18535, #18537, #18908, #18966, #19047, #19050 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18204 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Na<=1.3, Type<=4) [RHS<=3]` | #19048, #19064 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18209, #18790 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18211 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18214 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18215 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #19044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18219 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #18236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #19072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18224, #18232, #18235, #18258, #18516, #19093 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #18233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18240 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18266 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #18272, #18337, #18775, #18944, #18945, #18950, #19053 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18277, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18492 `Ca <- (ID<=13, K<=0.9, Mg<=1, Na<=1.3) [RHS<=3]` | #18286, #18299, #18301, #18304, #18493, #18495, #18696, #18700, #18716, #18718 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #18291, #18703, #18709 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18706 `Ca <- (Al<=0.9, ID<=14, K<=1.5, Mg<=0.8, Na<=1.3) [RHS<=3]` | #18293, #18711 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18512 `Ca <- (ID<=14, K<=0.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18298, #18302, #18510 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18587 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18307, #18308, #18586, #18649 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #18779, #19041 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18315, #19043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18949 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #18318, #18947, #19094 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18797 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #18339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18333 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18767, #18770, #18962 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18334 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18773 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #18336, #18942, #18948 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18340 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18341, #18342, #18745, #18781 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18348 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.1) [RHS<=3]` | #18935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18350 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #19059 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18456 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #18353, #19086 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18354 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #19046 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18403, #18562, #18806 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18404 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #18519, #19035 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18411 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18556 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18558, #19083, #19087, #19088 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18481, #18855, #18887, #18891 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #18857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18496 `Ca <- (ID<=13, K<=1, Mg<=0.9, Na<=1.3) [RHS<=3]` | #18504, #18707, #18708, #18712, #18715, #18760, #18762, #18763 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18870 `Ca <- (ID<=15, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #18497, #18628, #18647, #18883 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18529 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #18801, #19066 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18547 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #18560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19082 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0, Si<=0.8) [RHS<=3]` | #18550 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18582 `Ca <- (Al<=0.3, Ba<=1, ID<=2, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18591 `Ca <- (Al<=1.2, Ba<=0, ID<=13, Mg<=1.5, Na<=1) [RHS<=3]` | #18585, #18588, #18592, #18650, #18764 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18648 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #18617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18608 `Ca <- (K<=0.1, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #18618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18609, #18610 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18621 `Ca <- (Al<=0.9, Ba<=1, K<=0.5, Mg<=1.5, Si<=0.8, Type<=2) [RHS<=3]` | #18627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18626, #18686 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18643, #19012 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18874 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #18638, #18878 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18641 `Ca <- (Al<=0.5, ID<=15, K<=0, Na<=1.1) [RHS<=3]` | #18642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017, #19018 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18676, #18692, #19114 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #18678, #18693 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18680, #18914 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18909 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #18684, #18689, #18910, #18917 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18685 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18698 `Ca <- (Al<=0.3, ID<=15, K<=0.9, Mg<=1, Na<=1.5) [RHS<=3]` | #18697, #18714, #18869 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18717 `Ca <- (Al<=0.8, ID<=15, K<=0.6, Mg<=1.5, Na<=0.7) [RHS<=3]` | #18862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18748, #18782, #18783, #19060, #19061 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18774 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.9, Type<=3) [RHS<=3]` | #18799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18800 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.9, Na<=1.5, Type<=1) [RHS<=3]` | #18968 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18803 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #18805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18897 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=1.2, Si<=1, Type<=3) [RHS<=3]` | #18896, #18898 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18902 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1, Si<=1.1, Type<=3) [RHS<=3]` | #18913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18957 `Ca <- (Ba<=1, ID<=13, K<=1.5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #19032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18976 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19055 `Ca <- (Al<=1.1, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=3]` | #19056, #19125 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19142, #19143, #19155, #19441, #19716, #19719, #19721, #19722, #19733, #19743, #20494, #20495, #20496, #20500, #20891, #20895, #20900, #20935, #21055, #21057, #21154, #21157, #21282, #21397, #21402, #21404, #21412, #21416, #21417, #21467 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #20168, #21268, #21398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19145, #19146, #19150, #19156, #19415, #19416, #19419, #19430, #19432, #19437, #19723, #20441, #20892, #21401, #21405, #21461, #21463 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19147, #19200, #19705, #19709, #19710, #20450, #21522 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21411 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.7) [RHS<=2]` | #19148, #19429, #19720, #19736 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19404 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19151, #19446, #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19403, #19411 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19618 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #21160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #21283 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19163 `Ca <- (Al<=0.5, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.4) [RHS<=2]` | #19176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19730, #19732, #21386, #21388, #21521 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19165, #19167, #19168, #19170 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #21013, #21162 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19172, #19180, #19637, #19717, #19725, #19734, #19735 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19638, #20815, #21167 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19175, #19644, #19646, #19663, #20452, #20630, #20780, #20790, #20816, #21040 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #20472 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #21016, #21163, #21164, #21170 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19181 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #19426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19183 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #19182, #20523, #20528, #20570, #21430 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #20671 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19186 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19189, #19191, #19388, #19389, #19396, #19457, #19458, #19459, #19461, #19462, #19469, #19472, #19476, #19477, #19481, #19488, #19490, #19491, #19498, #19499, #19500, #19505, #19506, #19513, #19517, #19520, #19521, #19522, #19523, #19524, #19531, #19534, #19535, #19536, #19537, #19553, #19557, #19558, #20019, #20020, #20021, #20022, #20023, #20028, #20032, #20033, #20034, #20035, #20036, #20045, #20090, #20091, #20092, #20094, #20096, #20103, #20104, #20105, #20109, #20328, #20331, #20334, #20336, #20337, #20338, #20339, #20348, #20408, #20409, #20410, #20411, #20412, #20414, #20558, #20559, #20560, #20563, #20564, #20572, #20575, #20583, #20584, #20586, #20591, #20593, #20595, #20597, #20624, #20668, #20673, #20677, #20685, #20686, #20687, #20700, #20701, #20702, #20703, #20704, #20709, #20710, #20726, #20727, #20728, #20743, #20750, #20753, #20754, #20756, #20762, #20763, #20765, #20918, #20920, #20921, #20922, #20924, #20925, #20926, #21201, #21202, #21203, #21204, #21209, #21210, #21222, #21225, #21226, #21233, #21239, #21240, #21241, #21242, #21251, #21252, #21254, #21255, #21256, #21335, #21339, #21340, #21341, #21342, #21343, #21345, #21346, #21347, #21432, #21436, #21437, #21438, #21439, #21440, #21445, #21446, #21447, #21449, #21451 | condizione ridondante × 144; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #20342, #20561 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19262, #21376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #20782 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #20794, #21083, #21414 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20985 `Ca <- (Al<=1.3, ID<=11, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19207, #19215, #20171, #20455, #20784, #20913, #21017, #21074, #21081, #21085, #21179 | sbilanciata × 8; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19208, #19427, #19661, #20174, #20369, #20474, #20542, #20838, #20888, #20949, #20991, #21272 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21072 `Ca <- (Ba<=1, ID<=15, K<=1.5, Mg<=0, Na<=0.8) [RHS<=2]` | #19209, #19238, #19660, #20449, #20783, #21284 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19210 `Ca <- (ID<=15, K<=1.1, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #19214, #19301, #19303 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19623 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Na<=1.5) [RHS<=2]` | #19211, #19284, #19614, #19740, #19741, #19742, #20422, #20448, #20547, #20633, #20634, #20814, #20912, #20993, #21073, #21391, #21422, #21558, #21560, #21562 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20652, #21006, #21078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19333 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #19213, #19223, #19331, #20635, #20636, #21035, #21094 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19216 `Ca <- (ID<=13, K<=1.2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=2]` | #20951, #21087 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20994 `Ca <- (Al<=1, ID<=15, K<=1.2, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19217, #19290, #21007, #21462 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19219, #19227, #19305, #21024, #21043, #21044, #21045 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19220 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19221, #19222, #20643, #20646, #20649 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19224, #19412 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20941 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #19225, #21077, #21303, #21308, #21330 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21041 `Ca <- (Al<=1.3, ID<=13, K<=1.1, Mg<=0.6, Na<=0.3) [RHS<=2]` | #19226, #21089 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #19228, #20436, #21033 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19235 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19237, #19245, #19247, #19607 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20463 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #19239, #19244, #19610 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20453 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #19608, #20467, #21304, #21305, #21307 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271, #20003 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19565, #19588, #19593, #19599, #19601, #19761, #19765, #20004, #20006, #20853, #20858, #20869, #21334, #21431, #21442 | sbilanciata × 9; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19600 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #19274, #20013 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19275, #19339, #19580, #19582, #19583, #19589, #19598, #19658, #20480, #20835, #20854 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19281, #20497, #20501, #21281, #21513 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20539, #20821 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19285 `Ca <- (ID<=2, K<=1.2, Mg<=1.5, Na<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21000 `Ca <- (Al<=0.8, ID<=14, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19286, #19666, #19667, #20170, #20437, #20781, #21001 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19696 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.4, Na<=1.4, Si<=1) [RHS<=2]` | #19287, #19292, #19310, #19676, #19697, #19698 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19703 `Ca <- (Al<=1.3, ID<=15, K<=0.5, Mg<=0.8, Na<=1.4, Si<=1.5) [RHS<=2]` | #19288, #19293, #19677, #19682 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19289 `Ca <- (ID<=14, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19291, #19307, #19308, #19309 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19298 `Ca <- (ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #19294, #19296, #19297, #19299, #19302 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20427 `Ca <- (ID<=9, K<=0.4, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19300, #19688, #21034, #21298 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20421 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.4, Si<=1.3) [RHS<=2]` | #19304, #20418, #20429, #20431 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19694 `Ca <- (Al<=1.3, ID<=14, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19306, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19311 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19312 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19316, #19320 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19313 `Ca <- (Al<=0.5, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19319, #19678 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19314 `Ca <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19317 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19323, #19342, #19345, #19346, #19349, #19350, #19354, #19356, #19357, #19586, #19756, #19834, #19835, #19836, #19858, #19862, #19870, #19906, #19912, #19924, #19934, #19936, #19968, #19969, #19970, #19991, #19992, #20320, #20321, #20345, #20359, #20363, #20365, #20386, #20387, #20507, #20612, #20615, #20619, #20761, #20771, #20967, #20978, #21111, #21117, #21312, #21316, #21321, #21324, #21325, #21358, #21365, #21478, #21481, #21484, #21495, #21496, #21497, #21537, #21538, #21555, #21556 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19332 `Ca <- (ID<=15, K<=1.3, Mg<=0, Si<=0.1) [RHS<=2]` | #19654, #19704, #19714, #21372, #21519 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19335 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #19656, #20934, #21415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19659, #19726, #19728, #20417, #20419, #20631, #20989, #21173, #21329 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #20857 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19344 `Ca <- (Al<=0.6, Ba<=1, K<=0.4, Mg<=1, Si<=0.1) [RHS<=2]` | #20860 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #19853, #20100, #20866, #20873 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19348 `Ca <- (Al<=0.1, Ba<=0, K<=0.7, Mg<=0.9, Si<=1) [RHS<=2]` | #20724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19808, #19809, #19829, #20218, #21557 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21130 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=2]` | #19362, #19379 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19363 `Ca <- (Al<=0.8, Ba<=1, K<=0.2, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #19364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19365, #19366, #19367, #20002, #20068, #20070, #20126, #20194, #20333, #20662, #20916, #21182, #21194, #21195, #21196, #21197, #21198, #21224, #21249 | condizione ridondante × 15; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19369 `Ca <- (Al<=1, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #19368, #19370 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20099 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19372 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #20059 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #19377, #19383, #19387, #20079 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19538 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #19378, #19556, #20008, #20051, #20062, #20088, #20101, #20102, #20587, #20588, #20856, #20867, #20906, #20974 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19819 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19380, #19820, #20204, #20222, #20223, #20226, #20286 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20224 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19382 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19821 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19384, #19863, #20077 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19385, #19801, #20219, #20656, #20658, #20692, #20693, #20758, #20759, #21215 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19771 `Ca <- (Al<=0.3, K<=0.8, Mg<=1, Na<=1.4, Si<=0.2) [RHS<=2]` | #19386, #19780, #20012, #20025, #20212 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20138 `Ca <- (K<=0.8, Mg<=0.4, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19390, #20243, #20309, #20594 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20097 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #20295, #20296, #20298, #20312 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #19408, #20529, #20532, #20960, #21514 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19707 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #19399, #19400, #19413, #19440, #19692, #19724, #20176, #20179, #20996, #21004, #21036 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19402, #19423, #21465, #21471 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19405 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #20533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20485 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #19406, #21375 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #21280 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19421 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #19435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #19424, #20438 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428, #21263 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #19431, #20534, #20537, #21277, #21400, #21409 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20899 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.4) [RHS<=2]` | #19445, #20178, #21264 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19447, #20175 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20120 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #19941 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21427 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484, #20325, #21546 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19452 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19921, #20118, #20130 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19454, #20106, #20107, #20585, #21253 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19455 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #20578 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19757, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19464, #21146 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19465, #19492, #19515, #19996, #19998, #20341, #20351, #20352, #20582, #20688, #20927, #21058, #21098, #21133, #21144, #21327 | condizione ridondante × 14; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19467 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #20579, #21238 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19478, #20146, #20150, #20327, #20917, #21136 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19479 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19480, #19510, #19554, #19562, #19890, #20259, #20919, #21114, #21236, #21450 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19542, #20737, #20739, #20977 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19486 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=0) [RHS<=2]` | #19979, #20160 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19487 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.4, Type<=2) [RHS<=2]` | #19547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21490 `Ca <- (Al<=0.4, Mg<=1.5, Na<=0, Si<=0.9) [RHS<=2]` | #19493, #19514, #19846, #20294, #20590 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19822 `Ca <- (Al<=1.1, K<=1, Mg<=1.4, Na<=1.2, Si<=0.1) [RHS<=2]` | #19496, #20290 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19497 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20081 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19501, #19792, #20129 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19887 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19503, #20228, #20229 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19793, #20299, #20580 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19812, #20184, #20217, #20581 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19516 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0.2, Si<=1.4) [RHS<=2]` | #19533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19559, #19561, #20084, #20592 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19525 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #20044, #20060 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19527 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #20057, #20720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19528 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #20722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19543, #20078, #20086, #20087, #20707, #20741, #21223, #21234, #21235 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19551, #20080, #20568 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20617 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0) [RHS<=2]` | #19545, #19790, #20769, #21493 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19546 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #20596 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19548 `Ca <- (Ba<=0, K<=0.9, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #20085, #20706, #20738, #20744, #20757 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19552 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #19982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19563 `Ca <- (Ba<=0, K<=1, Mg<=0.6, Na<=0.3, Si<=1.1) [RHS<=2]` | #20056, #20749 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19569, #19762, #19766, #19828, #19865, #19866, #20302, #20678, #20850, #21530, #21540 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581, #20830 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19611, #21301 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19617, #19655, #20879, #20933, #21413 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19662, #20986, #20988 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #20998, #20999, #21165 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19634, #21014, #21015 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #21011 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #21039, #21385 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #21029, #21168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21038, #21172 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19650 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #21390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #19651, #20820 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19653, #21420, #21561 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19657, #20007, #20477, #20834, #20855, #21541 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19664 `Ca <- (Al<=0.5, ID<=15, K<=1.5, Mg<=1, Na<=1.5, Si<=1.1) [RHS<=2]` | #19681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20173 `Ca <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #19665, #20416, #20609, #20997 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668, #19689, #19691, #21008 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #19669, #19672, #19674, #19708, #21289, #21421 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19670 `Ca <- (Al<=0.5, ID<=15, K<=1.5, Mg<=1.3, Na<=1.5, Si<=0.9) [RHS<=2]` | #19685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19673 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20987 `Ca <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19675, #20990 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20995 `Ca <- (Al<=0.7, ID<=15, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #19679, #19684, #19699, #19700, #19701, #19702 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19687 `Ca <- (Al<=0.8, ID<=13, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19683, #21297 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19686 `Ca <- (Al<=0.8, ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19706 `Ca <- (Al<=0.8, ID<=2, K<=1.1, Mg<=1.5, Si<=0.4) [RHS<=2]` | #21563 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19914 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #19713, #21389, #21512 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21370 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19715, #21406 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19727 `Ca <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.3, Si<=1.5) [RHS<=2]` | #21021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21310 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #19752, #19997, #19999, #20186, #20659, #20666, #20676, #21097 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21311 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19753, #19755, #19920, #19967, #20660 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20981 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #19754, #20001, #20005, #20661, #20667 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #19799, #19868, #19911, #20000, #20073, #20268 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20075, #20260 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19760, #21135 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20517 `Ca <- (Al<=1.1, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19763, #20139, #20141, #20319, #20503, #20848, #20849, #21116, #21129 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19769 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.4, Na<=1.3, Si<=0.2) [RHS<=2]` | #20200, #21189 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19803 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #19770, #20221, #20236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19806 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19772, #20225, #20233, #20234, #20235, #20982 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19882 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19874 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19779 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19782 `Ca <- (Al<=0.3, K<=0.4, Mg<=1, Na<=1.5, Si<=0.2) [RHS<=2]` | #20680, #20682, #20699, #21191, #21221 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19784, #19986, #20024, #20679, #21206, #21482, #21549 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20213, #21550 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20683, #21207 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19788 `Ca <- (Al<=0.4, K<=0.4, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #21192 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971, #20029, #20076, #21211, #21250 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19797 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #20691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19800, #19857, #19893, #20220, #20231, #20267, #20694, #20696, #21216, #21230 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19802 `Ca <- (Al<=1.1, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20657, #20698, #21188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #21220 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19805 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.1) [RHS<=2]` | #20232 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19810 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #20198, #20258 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20134, #20197 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19823 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #20009, #20089 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19824 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19826, #20018 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21527 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #19827, #20031 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19831 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #20042 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #20255 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19838, #19854, #19891, #20216, #20303, #21208 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19840 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.3) [RHS<=2]` | #19848, #19850 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19843 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.3, Si<=1.3) [RHS<=2]` | #21246 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19849 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #20297 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19904 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=0.6, Si<=1.5) [RHS<=2]` | #19851, #19966, #20306 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19852 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.6, Si<=1.3) [RHS<=2]` | #21186 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19855 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #20241 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19856, #19859, #20372, #21528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19860 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #20203, #20211, #21533, #21535 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19861 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.1, Si<=0.3) [RHS<=2]` | #21526, #21539 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074, #20269, #21232 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20378 `Ca <- (Al<=0.2, K<=0.4, Mg<=1, Si<=0.2) [RHS<=2]` | #19871, #21503 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19897 `Ca <- (Al<=0.9, K<=1, Mg<=1.3, Na<=0.4, Si<=0.5) [RHS<=2]` | #19872, #19896, #19898, #20046, #20093, #20270, #20276, #20304 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21366 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #19873, #20964, #21534 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19880 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=2]` | #19978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19881 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.2, Si<=1.4) [RHS<=2]` | #21237 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20350, #21344 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20305 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479, #21502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19922 `Ca <- (Al<=0.5, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19942, #19943, #19976 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21357 `Ca <- (Al<=0.6, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19944 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19946 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #19948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #20246, #21185 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19949 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19950 `Ca <- (Al<=0.5, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #19952 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20251 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21313 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19960, #19980 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21356 `Ca <- (Al<=0.6, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #19975, #21523 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21476 `Ca <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19983 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19985 `Ca <- (Al<=0.8, Mg<=1.5, Na<=0.2, Si<=0.1, Type<=0) [RHS<=2]` | #19989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19988 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20201 `Ca <- (Al<=1.3, K<=0.5, Mg<=1.5, Na<=0.8, Si<=0.3, Type<=4) [RHS<=2]` | #20010, #20202, #20205, #20300 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20324 `Ca <- (K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #20011, #20132, #20137, #20301 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20014 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #20061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20015 `Ca <- (Al<=1.2, Ba<=1, K<=0.4, Mg<=1.3, Na<=0.3, Si<=1) [RHS<=2]` | #20206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20026 `Ca <- (Al<=0.8, Ba<=1, K<=0.5, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #20067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #20037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21107 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20039, #20237, #20862, #20870 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20040 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.1, Si<=0.4) [RHS<=2]` | #20868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20049 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.3, Si<=1.4) [RHS<=2]` | #20050, #20072, #20083 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #20053 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20721 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=0.3, Si<=1) [RHS<=2]` | #20058 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #20064, #20874, #21542 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #20069, #20346, #20681, #21455 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20240 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20095, #20242 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #20098, #21199, #21200 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21453 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20108 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20116, #20395 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20284, #20285, #20287, #20621, #20626, #20851, #21551 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #20121, #20123, #20188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20125 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #20122, #20140, #20159, #20187, #20189, #20191, #20314, #20318, #20574, #20589 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20149 `Ca <- (K<=0.4, Mg<=0.7, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20124, #20190, #20315, #20316, #20317 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20145 `Ca <- (K<=0.4, Mg<=1.3, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #20131, #20135, #20142, #20144, #20155, #20156, #20266 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20133, #20161, #20196, #21128 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20143 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #20254, #20264, #20265 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20162 `Ca <- (K<=0.8, Mg<=0.5, Na<=1, Si<=1.4, Type<=0) [RHS<=2]` | #20147, #20148, #20151, #20244, #20263, #20310, #20311 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20152, #21068, #21122, #21138 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20153 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #20157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #21139 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20164, #20165, #20169, #20425, #21274 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #20177, #21265 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20192 `Ca <- (Al<=0.5, K<=1.5, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20207 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.5, Na<=0.6, Si<=1, Type<=4) [RHS<=2]` | #20208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #20209 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20210 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.5, Na<=0.6, Si<=1.1, Type<=1) [RHS<=2]` | #20261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20238, #21332 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21524 `Ca <- (Al<=1.3, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20239, #20852, #21214 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20277 `Ca <- (Al<=0.4, K<=0.5, Mg<=0.9, Na<=1.3, Si<=1.3, Type<=0) [RHS<=2]` | #20245, #20248 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20247 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21124 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20249 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20252 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20274 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #20271, #20272, #20275 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21120 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20279, #21140 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20280, #20281, #20282 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20283 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.6, Na<=0.8, Si<=0.3, Type<=3) [RHS<=2]` | #20291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20292, #20293, #20625, #21545, #21547 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20307 `Ca <- (Al<=0.2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.1, Type<=0) [RHS<=2]` | #20308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #21213, #21350, #21443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20330 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.3, Na<=1, Type<=3) [RHS<=2]` | #21348, #21444 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20332 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #20665, #20675, #21181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #20343, #21131 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21132 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20347 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #20670, #21456 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20370 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #20384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #21190 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #20385, #20905, #21529 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20396 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=1.1) [RHS<=2]` | #20602, #21505 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #21457 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21353 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #20415, #20928 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20420 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=1.4, Si<=1) [RHS<=2]` | #20433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20426 `Ca <- (ID<=9, K<=1.1, Mg<=0.8, Na<=0.8, Si<=1.5) [RHS<=2]` | #20430, #21027 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20936 `Ca <- (ID<=4, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #20434 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20446 `Ca <- (Ba<=0, ID<=5, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #20807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447, #21517, #21518 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20462 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #20789, #20791, #20819, #21088, #21291 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #20470, #21419, #21424 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #20940, #21276, #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20506, #21104, #21105, #21452 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20508 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0) [RHS<=2]` | #21322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20509, #21434, #21435 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20510, #21106 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20514, #21318, #21328 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20530 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #20531, #20535 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #20562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #20752 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20957 `Ca <- (Ba<=1, ID<=13, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #20606 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #20647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #20648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20725 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #20664, #20711, #20742 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20672, #20684, #20983 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #20689, #20705, #20730, #20734, #20745, #20966 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #21229 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20713 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #21180, #21231 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20802 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20864 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20871 `Ca <- (Al<=0.1, Ba<=1, K<=0.5, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #20872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20894 `Ca <- (Al<=0.3, ID<=2, K<=0.1, Na<=1.5) [RHS<=2]` | #20898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20923 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #21112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20992 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #21009, #21010, #21075, #21084 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21003 `Ca <- (Al<=0.2, ID<=15, K<=0.3, Mg<=1.5, Na<=1) [RHS<=2]` | #21020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21023 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #21025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21031 `Ca <- (Al<=0.3, ID<=10, K<=1.5, Mg<=0.8, Na<=1) [RHS<=2]` | #21169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #21377 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21065 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=2]` | #21113 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #21126 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21123, #21137 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21070 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #21101 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21082 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.6) [RHS<=2]` | #21079, #21093 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21080 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21288, #21299 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21099 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #21121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21102 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #21103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21433 `Ca <- (Al<=1.1, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #21115, #21336 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21119 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #21125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21193 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.9, Na<=1.5, Si<=0.3, Type<=3) [RHS<=2]` | #21205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21212 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21217 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.5, Na<=1.4, Si<=0.2, Type<=2) [RHS<=2]` | #21218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21243 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.7, Na<=1.5, Si<=1.5, Type<=3) [RHS<=2]` | #21244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #21269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21292 `Ca <- (Ba<=1, ID<=15, K<=0.9, Mg<=0.6, Na<=1.4, Si<=1.4) [RHS<=2]` | #21285, #21294, #21296 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21286 `Ca <- (Ba<=1, ID<=14, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21293 `Ca <- (Ba<=1, ID<=15, K<=0.9, Mg<=0.7, Na<=1.4, Si<=1.2) [RHS<=2]` | #21300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21441 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21333, #21337, #21338 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21454 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21349 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21548 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21363 `Ca <- (Al<=0.1, Mg<=1, Si<=1.3, Type<=0) [RHS<=2]` | #21364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21866, #21877, #21878, #21879, #21880, #21881, #21888, #21894, #21895, #21897, #21900, #21902, #22374, #22401, #22431, #22441, #22442, #22443, #22444, #22451, #22457, #22458, #22459, #22528, #22538, #22545, #22551, #22552, #22555, #22573, #22605, #22635, #22707, #22780, #22783, #22798, #22803, #22822, #22823, #22824, #22833, #22905, #22906, #22922, #22924, #22925, #22943, #22944, #22945, #23322, #23323, #23338, #23339, #23341, #23343, #23466, #23559, #23561, #23618, #23619, #23631, #23754, #23766, #23768, #23779, #23780, #23783, #23789, #23817, #23821, #23822, #23830, #23836, #23847 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #21981, #21982, #21983, #21984, #21992, #21994, #21995, #21996, #21997, #22001, #22025, #22030, #22606, #22620, #22621, #22622, #22634, #22640, #22641, #22644, #22645, #22649, #22652, #22653, #22656, #22659, #22663, #22670, #22673, #22675, #22677, #22681, #22685, #22686, #22692, #22701, #22705, #22917, #22918, #23191, #23194, #23207, #23208, #23210, #23226, #23230, #23248, #23262, #23263, #23318, #23324, #23333, #23336, #23400, #23404, #23405, #23523, #23525, #23528, #23626, #23628, #23629, #23735, #23738, #23740, #23741, #23742, #23750 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839, #22243, #23045, #23095 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #21853, #22130, #22226, #22233, #22255, #23415 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21841, #22131 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23483 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #21576, #21577, #21596, #21631, #21642, #21691, #21861, #21909, #21915, #21916, #21920, #21922, #21923, #21930, #21945, #21953, #21955, #21957, #21958, #21959, #22096, #22103, #22267, #22300, #22315, #22369, #22774, #23036, #23120, #23126, #23140, #23185, #23362, #23363, #23572, #23577, #23697, #23702, #23706, #23708, #23709, #23720, #23726, #23729 | condizione ridondante × 44 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #21578, #21627, #21798, #21937, #21954, #22301, #22330, #23141, #23456 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21579, #22065, #23048, #23053, #23679, #23684, #23690, #23721 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22274 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21580, #21581, #22213, #22248, #22261, #22310, #22329, #22365 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21584, #21708, #21843, #22062, #22234, #22242, #22959, #23422 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21613, #21618, #22163, #22215 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629, #22331 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21589, #21602 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #21616, #22142, #22240, #22277, #22278, #22280, #22303, #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22194, #22295, #22328, #22476, #23017, #23060, #23061, #23147, #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21592 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #21634, #22371 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21608 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #23041, #23097 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #21620, #22111, #22127, #22129, #22236, #22241, #22285, #22296, #22967, #23018, #23184, #23429, #23431, #23438, #23444, #23488 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #23049 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21835, #22174, #22190, #22957 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851, #23016, #23050 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21619, #21624, #21625, #21751, #21831, #21844, #22191, #22196, #22974, #22976, #22986, #22992, #22997, #23004, #23027, #23030 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21806, #22182, #22293, #23043, #23055 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21626 `Ca <- (Al<=0.5, ID<=8, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #22144, #22178, #22180, #22222, #22237, #22238, #22239, #23420, #23421 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21628 `Ca <- (Al<=0.2, ID<=12, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22162 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21632 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.7, Type<=0) [RHS<=1]` | #22344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21637, #21905, #22343, #23493 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21689 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.9, Si<=1.1) [RHS<=1]` | #23688, #23693 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #22139, #22167, #23425 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #22110, #23187, #23428, #23443, #23447, #23465 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #21693, #22995 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21814, #21815, #21822, #21830, #22225, #23162, #23163 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #21697, #22117, #22321, #22979, #23168 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #22983, #23023, #23025, #23171, #23176, #23177 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21700 `Ca <- (ID<=5, K<=1.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #22189, #22193, #23088, #23091 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21701 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #21703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #22161, #22164, #22173, #22968, #23032, #23156, #23181, #23436, #23489, #23590 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #21705, #21809, #22135, #22136 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21709 `Ca <- (Al<=1.5, Ba<=1, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #22186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21716 `Ca <- (Al<=0.2, Ba<=0, ID<=4, Mg<=1.5, Na<=0.5, Si<=0.9) [RHS<=1]` | #21718, #21726, #21727, #21729, #21730, #21773, #21775, #22064, #22078, #22081, #23685 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #21779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21740 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #21741, #21747, #21774, #22082, #22091, #23371, #23373, #23376 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #21777, #22084, #22088, #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21785, #22597, #23313, #23334 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #21786, #21970, #21972, #21974, #21976, #21987, #22004, #22595, #22598, #22603, #22607, #22654, #22655, #22679, #22693, #22694, #22700, #22703, #22712, #22716, #22721, #23314, #23325, #23345, #23349, #23406, #23532, #23560 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22106, #23285, #23434 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #21800, #22128, #22319, #22970, #22988, #22989, #23624 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #21801, #21802, #22115, #22972, #23012 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21823, #21836 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21805, #21807, #21808, #21816, #21824, #22216, #23152 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21810, #21811, #21812, #21818 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22985 `Ca <- (ID<=10, K<=1.3, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21819, #23470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22981 `Ca <- (ID<=15, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.1) [RHS<=1]` | #21820, #22188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21821 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22199, #22219 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21829 `Ca <- (ID<=5, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.1, Type<=0) [RHS<=1]` | #21825, #22958, #23164 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #21826 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21828 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #23875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21834 `Ca <- (ID<=11, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22093, #22187, #23161 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21842, #22132, #22292, #22348 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22068 `Ca <- (Ba<=1, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #21845, #22955 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21857 `Ca <- (ID<=8, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #22260, #23002 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22116, #22123, #22124, #23015 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21863 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #21941, #22112, #22332, #22341, #23026, #23169, #23457, #23623, #23876 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #22113, #22323, #22370, #22971, #22999, #23882 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #22418, #22419, #22790 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21871 `Ca <- (Al<=1, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #21873, #21889, #21971, #22380, #22389, #22425, #22467, #22470, #22520, #22592, #22601, #22602, #22722, #23315, #23340 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #21884, #22387, #22434, #22609, #22610, #22702, #22817, #22818, #23312, #23832, #23846, #23872 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #21885, #22631, #23332, #23344, #23469, #23632, #23737, #23753, #23755 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22041, #22462, #22473, #22638 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21891 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #21892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21899 `Ca <- (Al<=0.3, Ba<=1, K<=0.4, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22474, #22533 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21901 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21906 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1]` | #21927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21907 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #22246, #22309 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21908 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=1.4, Si<=0.7) [RHS<=1]` | #21961, #23035 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21910, #21911, #21931, #21962, #22137, #22269, #22286, #22291, #22298, #22334, #22335, #22345, #22351, #23037, #23424, #23494, #23497, #23498, #23499, #23501, #23502, #23512 | condizione ridondante × 22 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21918, #21921, #21938, #21960, #23728 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21919, #21964 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #21929, #22279, #23718 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21932 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.4, Si<=0.7) [RHS<=1]` | #21940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21963 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22100 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #21965, #21966, #21967, #21968, #22143, #22299, #22302, #22324, #23134, #23173, #23433, #23581, #23723, #23730, #23731, #23803 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #21969, #22600, #22614 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21973 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=2) [RHS<=1]` | #21975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21978 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #21977, #21979, #22002 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22015 `Ca <- (Ba<=0, Mg<=1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #21986, #22611, #22664, #23554 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22676 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #21988, #21990, #22704 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22624 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #21991 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22878 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #21993 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22719 `Ca <- (Al<=0.1, Ba<=1, K<=1.3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22003, #22646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22375, #22454, #22540, #22886, #23816 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22718 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #22007, #22008, #22720 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22456 `Ca <- (Al<=0.3, K<=1, Mg<=0.7, Na<=1.4, Si<=0.1) [RHS<=1]` | #22009, #22439, #22706, #22850, #22889, #23564, #23861 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22627 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22765 `Ca <- (K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22020, #22579 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #22055, #22594, #22715, #23346 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23302 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22043, #22044, #22816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22048 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.1, Type<=2) [RHS<=1]` | #22450, #23858 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22294 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.3, Si<=0.3) [RHS<=1]` | #22067, #22210, #23051 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #22098, #23487 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22121 `Ca <- (ID<=10, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22118, #22259 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22119 `Ca <- (ID<=15, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22122, #22126, #22152, #23649 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22361, #22362, #22363, #23874, #23877, #23878 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22125 `Ca <- (ID<=7, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22978, #23001, #23003, #23007, #23020 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22145 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Mg<=1.1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22133, #22206, #23510 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23423 `Ca <- (Al<=0.6, ID<=11, K<=0, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22134, #23640 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22265 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22138, #22244, #22249, #22287, #23418, #23426, #23439, #23440 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22262 `Ca <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=1]` | #22140, #22207, #22211, #22266 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22146 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22160, #22364, #23678 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150, #22253 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22154 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Na<=0.7, Si<=1.3) [RHS<=1]` | #22158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22155 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #22157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22166, #22170 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22168 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23154, #23155 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23587 `Ca <- (Ba<=1, ID<=6, K<=1.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22171, #23589, #23616 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22176 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22183 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22185 `Ca <- (Al<=1.5, ID<=9, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #22198 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23621 `Ca <- (Ba<=1, ID<=3, K<=1.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22200 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23445 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #22205, #23435, #23446 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #22208, #22212 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22209, #22316 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22360 `Ca <- (Al<=1, ID<=11, K<=0.5, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22214, #22217, #22220, #23873 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22221 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22326 `Ca <- (Al<=0.3, ID<=7, K<=1.3, Mg<=1, Si<=0.3) [RHS<=1]` | #22224, #22228 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22229 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22232 `Ca <- (Al<=0.3, ID<=5, K<=1.3, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #22235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22245, #22956, #23158, #23504, #23644 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22251 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.8, Na<=0.4, Si<=1.5) [RHS<=1]` | #22252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22264 `Ca <- (Al<=1.3, ID<=13, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22307, #23503 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #23508 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22271 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.9, Si<=1) [RHS<=1]` | #22281, #22349 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22272 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.9, Si<=1.3) [RHS<=1]` | #22337, #22353, #22358 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22284 `Ca <- (Al<=0.8, ID<=1, K<=1.3, Mg<=0.9, Si<=1.1) [RHS<=1]` | #22366, #22367, #22368, #23879, #23880, #23881 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22313 `Ca <- (Al<=0.8, ID<=4, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22314, #22420, #22485 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22333 `Ca <- (Al<=0.1, ID<=10, K<=0.4, Mg<=0.9, Si<=1.5) [RHS<=1]` | #23496 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22350 `Ca <- (Al<=0.1, ID<=15, K<=1.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #22354, #22355, #22357 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22352 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=1]` | #23490, #23495, #23511 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22381 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=0.8, Si<=0.2) [RHS<=1]` | #22398, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #22382, #22391, #22466, #22471, #22482, #22486, #22487, #22488, #22489, #22503, #22505, #22506, #22507, #22509, #22510, #22511, #22516, #22531, #22532, #22534, #22535, #22536, #22537, #22699, #22851, #22853, #22854, #22888, #22894, #22938, #22946, #22948, #23251, #23254, #23563, #23811, #23813, #23825, #23829, #23857, #23860, #23862, #23869, #23870, #23871 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22386 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=1]` | #22384, #22593, #22795 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22385 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #22596 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22403 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.4, Na<=0.1, Si<=0.2) [RHS<=1]` | #22405, #22407, #22414 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22438 `Ca <- (Al<=0.4, K<=1, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22437, #22481, #22501, #22512, #22840, #22890, #22891, #23565 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #22789, #22791 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #22427, #22618 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22424 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22428, #22779, #22904, #23819, #23820 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22433 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #22879 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22626, #22786, #22811, #22813, #22815, #22830, #22831, #22861, #23854 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22436 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=1]` | #23746, #23748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22446, #22449, #22492, #22636, #22825, #22826 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22542, #22566, #22587, #22827, #23823, #23856 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22828, #23853 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22880, #23547 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22546, #22549, #22574, #22723, #22907, #23851 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22493 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #22461, #23472 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22478 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22484, #23238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22498, #23234, #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22480 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22717, #22819, #23848 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22499 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #22842, #22865, #23625, #23627, #23734, #23867 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #22881 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22517 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23772 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #22526 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22567, #22577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22544 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22547, #22576, #22898, #23809, #23818 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22550 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22559 `Ca <- (Al<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1, Type<=3) [RHS<=1]` | #23220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22575 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.2, Si<=0.4, Type<=3) [RHS<=1]` | #22837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22608 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22612 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22616 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #22623, #22630, #23330, #23331 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22628 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23759 `Ca <- (Al<=0.1, Ba<=1, K<=1.3, Mg<=0.2, Na<=0.3) [RHS<=1]` | #22629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22953 `Ca <- (Al<=0.5, Ba<=0, K<=0, Na<=0) [RHS<=1]` | #22632, #23630, #23756, #23762 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #22691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #22651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23221 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.1, Si<=0.9) [RHS<=1]` | #22657, #23518, #23519, #23551 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22658 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.2, Na<=0.2, Si<=0.8) [RHS<=1]` | #22784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22674, #22684, #23471, #23749 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22678 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #22697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #22682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687, #23842, #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22688 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #23319, #23327, #23337 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23211 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #22689, #23216, #23217, #23232, #23243, #23534, #23555 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22708 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23868 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22709 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23411 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22711, #23530, #23542 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22883, #22897, #22903, #23452, #23453, #23467 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22728, #22738, #22741 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22754 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22742, #22771, #22772, #22899, #22900, #22901, #22902 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22744 `Ca <- (K<=0, Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22752 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22911 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23186 `Ca <- (ID<=2, K<=1.2, Mg<=0, Na<=0.5) [RHS<=1]` | #22773, #23365, #23442, #23575, #23576 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22785 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22794 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.3, Si<=1.3, Type<=0) [RHS<=1]` | #22792, #22892 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22866 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22793, #22844 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22808 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.3, Type<=0) [RHS<=1]` | #22796, #22801, #22805 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23474 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #22797 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23837 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.3, Type<=0) [RHS<=1]` | #22799, #22838 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22800 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22802, #22804, #22806, #23841 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23844 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #22807, #23855 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23845 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #22809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23852 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22814, #22829, #22843, #22885 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22821, #22852, #22856, #22857 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22832 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.2, Si<=0.4, Type<=3) [RHS<=1]` | #22836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22841 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22872 `Ca <- (Al<=0.6, K<=0.2, Mg<=1, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22873 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22895 `Ca <- (Al<=0.6, K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22882, #22896 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23865 `Ca <- (Al<=0.5, K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22884, #23863 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23770 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #22919, #23321, #23788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22969 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #22991, #23031, #23059 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23013 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22982, #22984, #23006, #23021, #23022, #23028 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22990 `Ca <- (ID<=15, K<=1.3, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1]` | #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23000 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #23014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #23011, #23024 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23193 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23781 `Ca <- (Al<=0.4, Mg<=1.4, Na<=0, Si<=0.5) [RHS<=1]` | #23198, #23204, #23219, #23227, #23231, #23250, #23782 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23214 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.7, Si<=0.7) [RHS<=1]` | #23549 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23215 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #23320, #23326, #23347, #23397, #23407, #23552, #23567 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23229, #23544, #23545 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23233 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #23408, #23548 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23574, #23713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23520, #23543, #23557 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23531, #23533, #23537, #23553 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #23441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23514 `Ca <- (Al<=0.6, Ba<=1, ID<=14, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #23491, #23586, #23641 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23505 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23506, #23507 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23521 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23524 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #23527, #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23535 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23760 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23633 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23650 `Ca <- (Al<=1.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23835 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.7, Si<=1.5, Type<=0) [RHS<=1]` | #23840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23890, #23930, #23942, #23972, #23997, #24011, #24016, #24018, #24019, #24020, #24025, #24026, #24028, #24035, #24037, #24040, #24041, #24050, #24053, #24055, #24056, #24057, #24058, #24059, #24060, #24061, #24062, #24071, #24072, #24077, #24080, #24082, #24104, #24111, #24117, #24123, #24133, #24140, #24141, #24143, #24147, #24161, #24183, #24205, #24206, #24207, #24213, #24215, #24216, #24217, #24218, #24220, #24221, #24227, #24236, #24237, #24276, #24277, #24279, #24411, #24412, #24428, #24445, #24450 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 0 | #23893 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #24127, #24162 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23901 `Ca <- (Al<=0.1, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24128 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24204 `Ca <- (Al<=0.8, ID<=3, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #23969, #24134, #24135, #24136, #24142, #24175, #24177, #24189, #24212, #24403, #24408, #24410, #24415, #24423, #24433, #24437, #24441 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=Ca, soglia 0 | #24029 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24148, #24149, #24150, #24151, #24404, #24430, #24431 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24407 `Ca <- (ID<=15, K<=0, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #24119, #24197, #24434, #24438, #24440 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24432 `Ca <- (ID<=3, K<=0, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=0]` | #24139 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24475 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #24254, #24258, #24260, #24304, #24476 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24287 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #24297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24289 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #24310, #24317 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #24510 `Ba <- (Type<=15) [RHS<=3]` | #24502, #24503, #24504, #24505, #24506, #24507, #24508 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24658, #24758, #24867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24515, #24730, #24899 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24624, #24941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24627, #24635, #24678, #24690, #24691, #24706, #24731, #24740, #24789, #24790, #24819, #24843, #24848, #24868, #24870, #24885, #24887, #24893, #24898, #24908, #24910, #24911, #24934, #24958 | condizione ridondante × 24; sbilanciata × 8 |
| RHS=Ba, soglia 2 | #24808 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24535, #24697, #24824, #24912 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24850 `Ba <- (K<=0.1, Mg<=1.5, Type<=2) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24890, #24891, #24900 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24538, #24613, #24689, #24692, #24833, #24907 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24547, #24636, #24680, #24732, #24739, #24857, #24909, #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24719, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24629, #24677, #24679, #24683, #24716, #24767, #24784, #24829, #24830, #24836, #24873, #24875, #24878, #24880, #24881 | condizione ridondante × 17 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24620, #24650, #24672, #24681, #24718, #24761, #24781 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24605 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24669, #24688, #24693, #24694, #24696, #24717, #24775, #24780, #24810, #24825, #24865, #24906, #24913 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24724, #24942, #24946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24557, #24558, #24571, #24628, #24827, #24947 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24565 `Ba <- (Al<=0, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24643, #24704 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24612, #24662, #24701, #24792 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24568, #24580, #24589, #24793, #24795, #24796 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24569, #24647, #24703, #24769, #24828, #24831, #24853, #24862, #24876, #24879, #24882, #24959 | condizione ridondante × 12 |
| RHS=Ba, soglia 2 | #24711 `Ba <- (Al<=0.8, K<=0.7, Si<=1.3, Type<=1) [RHS<=2]` | #24570, #24630, #24698, #24710, #24765 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24572, #24581, #24584, #24585, #24675, #24714, #24791, #24794 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24897 `Ba <- (Al<=0.1, K<=0.3, Na<=1.5) [RHS<=2]` | #24573, #24712, #24837, #24886 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24578, #24590, #24607, #24646, #24664, #24702, #24708, #24768, #24826, #24874 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24593, #24666, #24700, #24715, #24770, #24772, #24855, #24915 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24864 `Ba <- (Ca<=2, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24614, #24631, #24661, #24766, #24776, #24834 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24600, #24609, #24665, #24668, #24707, #24709, #24757, #24759, #24762, #24771, #24777, #24802, #24854, #24859 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24920 `Ba <- (K<=0.8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24599, #24610, #24638, #24644, #24673, #24725, #24760, #24782, #24798, #24803 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24728, #24774 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24608, #24639, #24645, #24799, #24921 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24616, #24674, #24741, #24748, #24847, #24861 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24621, #24670, #24755, #24783 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24872 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24736 `Ba <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=2]` | #24632, #24633 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24863, #24937 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24656, #24773, #24800, #24832, #24945 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24735, #24849, #24948 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24904, #24928 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24705 `Ba <- (Al<=0.2, K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24812 `Ba <- (Al<=0.8, ID<=15, Si<=1.5) [RHS<=2]` | #24713, #24811, #24923, #24943 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24734, #24738, #24749, #24750, #24844, #24884, #24926 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24892 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #24763, #24842 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24818 `Ba <- (ID<=15, K<=0.1, Mg<=1.5) [RHS<=2]` | #24785, #24840, #24852, #24924 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24903, #24935 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25713, #25740, #25802 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #24967, #24997, #25023, #25076, #25077, #25082, #25084, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788, #25816 | condizione ridondante × 23 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25254, #25476, #25569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #24971, #25006, #25007, #25008, #25009, #25060, #25099, #25100, #25108, #25134, #25234, #25239, #25422, #25471, #25483, #25530, #25542, #25545, #25565, #25566, #25616, #25618, #25678, #25688, #25690, #25693, #25697, #25698, #25877, #25878, #25881, #25885 | condizione ridondante × 32 |
| RHS=Ba, soglia 1 | #24996 `Ba <- (Ca<=2, ID<=15, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24972, #24991, #25069, #25111, #25118, #25245, #25264, #25292, #25423, #25479, #25487, #25538, #25617, #25694, #25699, #25887 | condizione ridondante × 8; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #24973, #25135, #25141 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25115 `Ba <- (Al<=0.6, ID<=6, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24974, #25112, #25116, #25248, #25250, #25488, #25491, #25886, #25888 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #24975, #25113, #25114, #25489, #25555, #25806 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24976, #24978, #24979, #24980, #25157, #25294, #25715, #25716, #25739, #25800, #25840 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #24977, #25147, #25155, #25158, #25246, #25256, #25501 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25374, #25375, #25734, #25911, #25913, #25914 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25735, #25915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25262, #25291, #25490, #25493, #25544, #25554, #25700, #25776 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25470 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1) [RHS<=1]` | #24993, #25059, #25102, #25103, #25107, #25233, #25258, #25481, #25492, #25543, #25567, #25614, #25689, #25692, #25775, #25807, #25879, #25880 | sbilanciata × 9; condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #24999, #25000, #25033, #25036, #25057, #25123, #25196, #25197, #25198, #25199, #25200, #25203, #25205, #25208, #25209, #25210, #25212, #25213, #25214, #25218, #25220, #25224, #25317, #25318, #25319, #25332, #25333, #25334, #25338, #25339, #25340, #25341, #25342, #25343, #25345, #25346, #25347, #25348, #25349, #25350, #25351, #25352, #25353, #25355, #25356, #25360, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25395, #25396, #25397, #25399, #25400, #25403, #25405, #25406, #25408, #25410, #25411, #25412, #25413, #25414, #25415, #25429, #25430, #25431, #25434, #25436, #25437, #25439, #25441, #25449, #25451, #25518, #25519, #25520, #25521, #25522, #25526, #25562, #25595, #25623, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25645, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25656, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25673, #25674, #25732, #25766, #25778, #25779, #25783, #25785, #25789, #25790, #25791, #25813, #25848, #25893, #25894 | condizione ridondante × 134; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25460, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25749, #25796, #25797, #25860, #25861, #25862, #25865 | condizione ridondante × 16; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25004, #25863 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25269 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=1]` | #25011, #25012, #25048 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25016, #25049, #25078, #25081, #25174, #25179, #25191, #25225, #25300, #25354, #25582, #25587, #25589 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25021 `Ba <- (Al<=1.3, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #25080, #25283, #25313, #25602, #25625, #25724, #25730, #25818 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25774 `Ba <- (K<=0.1, Mg<=1.5, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25185, #25733, #25824, #25825, #25827 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026, #25428, #25805 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25027, #25067, #25154, #25235, #25252, #25259, #25371, #25373, #25473, #25504, #25570, #25629, #25808, #25868, #25873, #25875, #25876 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25161, #25301, #25897 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25030 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=1]` | #25315, #25444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25448, #25814 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25167, #25168, #25169, #25180, #25902, #25903, #25904, #25939, #25940 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25037, #25073, #25178, #25188, #25190, #25584 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25933, #25941 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25635 `Ba <- (Ca<=1, Mg<=0.3, Si<=1.3, Type<=4) [RHS<=1]` | #25042, #25043 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25050, #25193, #25357, #25358, #25365, #25419, #25527, #25675, #25795 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25051, #25052, #25075, #25087, #25093, #25166, #25176, #25181, #25183, #25335, #25432, #25523, #25571, #25574, #25810, #25898, #25901 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25091, #25092, #25160, #25162, #25175, #25308, #25524, #25583, #25793 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25575 `Ba <- (Al<=1.3, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25055, #25164, #25177 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25475 `Ba <- (Al<=0.7, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25061, #25062, #25063, #25260, #25263, #25478 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25064, #25236, #25251, #25472, #25502, #25506, #25515, #25839, #25850, #25871 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25065, #25131, #25136, #25138, #25139, #25140, #25424, #25426, #25427 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25066, #25128, #25130, #25132, #25685 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25133, #25152, #25261, #25505, #25531, #25686, #25869, #25870 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25935 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25287, #25304, #25306, #25930, #25937 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25581 `Ba <- (Al<=1.3, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #25088, #25089, #25090, #25124, #25172, #25182, #25326, #25327, #25433, #25462, #25464, #25525, #25585, #25661, #25900 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25467 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25469, #25494, #25495, #25496 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25484, #25613 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25109, #25110, #25242, #25482, #25510, #25615, #25680, #25714, #25854, #25857, #25858, #25874 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25148, #25801 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25149, #25369, #25884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25498, #25610, #25924 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25156, #25514 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25786 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #25189, #25192, #25417, #25418, #25586 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #25201, #25215, #25216, #25219, #25221, #25222, #25223, #25359, #25361, #25398, #25401, #25402, #25404, #25416, #25438, #25563, #25564, #25597, #25655, #25657, #25670, #25671, #25731, #25765, #25770, #25771, #25772, #25780, #25794, #25892, #25895 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25226, #25227 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25253, #25500, #25837, #25849 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25828 `Ba <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25274, #25282, #25290, #25466, #25604, #25609, #25932, #25943 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25279 `Ba <- (K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25284, #25285, #25302, #25309, #25927, #25929 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25286 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #25305, #25936 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25558 `Ba <- (ID<=15, K<=1.3, Si<=0.1) [RHS<=1]` | #25295, #25704 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25817, #25832 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25320 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25328, #25445, #25463, #25553, #25588, #25761, #25834, #25906 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330, #25910 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25845 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25528, #25799, #25867 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532, #25853 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25781 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #25763, #25821 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25812 `Ba <- (Ca<=2, K<=1.3, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #25899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25820 `Ba <- (Al<=0.1, Ca<=4, K<=0.2, Type<=0) [RHS<=1]` | #25926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25946 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #26114, #26121, #26246, #26254 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26242 `Ba <- (Al<=0.3, ID<=13, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25950 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #25967, #26178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #25951, #25952, #26034, #26054, #26055, #26057, #26058, #26061, #26102, #26105, #26158, #26159, #26249, #26250, #26264 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26231 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #25953, #26032, #26040, #26100, #26106 | sbilanciata × 5 |
| RHS=Ba, soglia 0 | #25956 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #25958, #26014, #26015, #26090, #26172, #26192, #26211, #26214, #26244, #26245, #26248 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25987, #25992, #25993, #25997, #26002, #26019, #26025, #26031, #26042, #26046, #26047, #26049, #26050, #26073, #26176, #26182, #26219, #26271 | condizione ridondante × 19 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26115, #26117, #26118, #26130 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26126, #26146, #26147 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26081, #26128, #26145 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26174 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26023 `Ba <- (Al<=0, ID<=9, K<=1.3, Mg<=0.6, Na<=0.8) [RHS<=0]` | #26065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26028 `Ba <- (Al<=0.3, ID<=6, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26029, #26060, #26103, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #26048 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #26080, #26127, #26267 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26251 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26099, #26157 | condizione ridondante × 2 |
| RHS=Fe, soglia 1 | #26281 `Fe <- (Type<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26279 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26469, #26470, #26576, #26577 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26284, #26341, #26411, #26423, #26433, #26511, #26543, #26545, #26605 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424, #26494 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26288, #26442 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26290, #26330, #26353, #26356, #26377, #26420, #26531, #26589, #26592 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #26292, #26327, #26332 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26294, #26378, #26541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26331 `Fe <- (Al<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26295, #26314, #26326, #26449 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26537 `Fe <- (Mg<=0.1, Si<=1.2) [RHS<=0]` | #26298, #26574 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26360, #26379, #26405, #26441 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26562, #26593 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26316, #26563 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26329, #26335, #26371, #26406, #26414, #26417, #26418, #26419, #26425, #26446, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 22 |
| RHS=Fe, soglia 0 | #26513 `Fe <- (ID<=9, Mg<=0.5, Na<=1.2) [RHS<=0]` | #26304, #26305, #26338, #26340, #26346, #26460, #26461, #26471, #26500, #26512, #26516, #26556, #26613 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26311, #26337, #26394, #26426, #26457, #26462, #26536, #26552, #26580 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26578 `Fe <- (Al<=0.5, ID<=15, K<=0.7, Si<=0.4) [RHS<=0]` | #26312, #26351, #26427, #26452 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26595 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #26318, #26319, #26344, #26354, #26357, #26374, #26384, #26407, #26540 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26321, #26504, #26533, #26569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26586 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #26323, #26355 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26334 `Fe <- (Al<=0.7, Mg<=1.5, Si<=0) [RHS<=0]` | #26570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26444, #26473, #26483, #26567 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26373, #26376, #26386, #26404, #26436, #26474, #26505, #26506, #26507, #26539, #26560, #26564, #26565, #26568, #26572, #26590, #26591 | condizione ridondante × 18 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26364, #26365, #26548, #26549, #26575 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26347, #26348, #26350, #26367, #26368, #26370, #26391, #26451, #26496, #26498, #26515, #26518, #26546, #26547, #26555, #26557, #26582, #26614 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26349 `Fe <- (Ca<=0, ID<=15, K<=0.7, Si<=0.4) [RHS<=0]` | #26366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26585 `Fe <- (Ca<=0, Na<=0, Si<=1.5) [RHS<=0]` | #26358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26519 `Fe <- (Al<=0.2, Ca<=0, ID<=13) [RHS<=0]` | #26363, #26434 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26455, #26490, #26499 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26402 `Fe <- (Ca<=0, K<=0, Na<=1.5) [RHS<=0]` | #26375, #26594 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26381, #26392, #26421, #26573 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26390 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.4, Si<=1.5) [RHS<=0]` | #26388, #26416, #26525, #26530, #26532 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26448, #26450, #26463, #26481, #26559, #26566, #26571, #26597 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435, #26487 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26398, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26408 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #26485, #26492 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26428, #26429, #26431, #26459, #26501, #26517, #26551, #26553, #26581 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26432, #26477, #26520, #26542, #26544, #26603 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437, #26527 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26440 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26509 `Fe <- (Al<=0, Mg<=1.5) [RHS<=0]` | #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26529 `Fe <- (Al<=0.9, Ca<=0, K<=0.7, Si<=0.4) [RHS<=0]` | #26535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26624 `Type <- (RI<=1.5) [RHS<=6]` | #26619, #26621, #26623, #26625, #26626 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26640, #26642 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #26645 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #26639, #26643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661, #26665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26764 `Type <- (ID<=14, Mg<=1.3) [RHS<=2]` | #26726, #26765 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26774 `Type <- (Al<=0.8, ID<=3, Na<=1.5) [RHS<=1]` | #26775, #26939 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26779 `Type <- (Al<=1.5, ID<=2, Na<=1.4) [RHS<=1]` | #26964, #26980, #27071 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26780, #26968, #26983, #27006, #27075 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #27060, #27082 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26880, #26881, #26947, #26948, #26949, #27026 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #27020 `Type <- (Al<=0.5, Ca<=2, ID<=15, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #27105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819, #27094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26802 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26885 `Type <- (ID<=1, K<=1.3) [RHS<=1]` | #26797, #26804, #26912, #27050 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #27088 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26937, #26938, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27056, #27076, #27101, #27111 | condizione ridondante × 17 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26859, #27000, #27074 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26803, #27012, #27021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26965 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26853, #26924, #27007, #27072, #27085, #27099 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26872, #26992, #26993 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26809, #26811, #26833, #26927 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26931 `Type <- (Al<=1.5, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26810, #26817, #26822, #26856 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26857, #26930, #26936 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #27092 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #26818, #27079, #27093 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #26950, #27011, #27045 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26970 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #26829, #26835 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26920 `Type <- (ID<=13, K<=1, Mg<=1.4) [RHS<=1]` | #26832, #26837, #26844, #26855, #26858, #26929, #26933, #26935, #27016 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26838 `Type <- (ID<=3, K<=0.3, Si<=1.4) [RHS<=1]` | #26961, #26963, #26995, #27033 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #26997, #27003, #27005, #27040 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #26886, #26958, #27036, #27037, #27039, #27043, #27054, #27055 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26843, #26911, #26954, #27015 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26845, #26921, #27018 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26847 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26862 `Type <- (Al<=0.1, ID<=15, K<=0.1, Na<=0.1) [RHS<=1]` | #27042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27061 `Type <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.5) [RHS<=1]` | #26871, #26987 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26887 `Type <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26873, #27046 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26914 `Type <- (Fe<=0, ID<=14, K<=0.1, Mg<=1.4) [RHS<=1]` | #26874, #26915, #27019, #27023, #27025 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26878 `Type <- (ID<=15, K<=0, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26889, #26894 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26899 `Type <- (Al<=1, ID<=3, Si<=1.2) [RHS<=1]` | #26898, #26943 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26900 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #26905, #26944, #27029, #27081, #27087, #27102, #27108 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26902 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #26901, #27028 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #26998, #27096, #27100, #27107 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #27084 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26922, #26923, #27048 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26918 `Type <- (Fe<=0, ID<=15, K<=1, Mg<=1.1) [RHS<=1]` | #26917, #27067, #27069, #27070 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #27064 `Type <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.5) [RHS<=1]` | #26925, #27104 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26957 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #26971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27063 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26972, #26982, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26988 `Type <- (Al<=0.4, Ca<=2, ID<=13, Na<=0.4, Si<=0.8) [RHS<=1]` | #26989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27103 `Type <- (Al<=0.4, Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #26990 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26991 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27313, #27316, #27325, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27134, #27270, #27317, #27412, #27438 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27117, #27318, #27413, #27416, #27439 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27320, #27326, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27139 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=1) [RHS<=0]` | #27120, #27131, #27156, #27242, #27267, #27273, #27338, #27349 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27121, #27186, #27287, #27307, #27309, #27388 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27434 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #27123 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27127, #27147, #27157, #27391 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27133, #27140, #27148, #27189, #27197, #27276 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27160 `Type <- (ID<=4, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27274 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27336 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #27152, #27253, #27402, #27423 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27154, #27335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27158 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.5) [RHS<=0]` | #27159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27185 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27163, #27193, #27198, #27199, #27201, #27248, #27249, #27250, #27251, #27254, #27255, #27294, #27295, #27297, #27298, #27299, #27306, #27322, #27330, #27331, #27332, #27333, #27360, #27378, #27399, #27417, #27420, #27424 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Type, soglia 0 | #27256 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #27165 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27261 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #27187, #27387, #27389 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27268 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27271 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27410 `Type <- (ID<=1, Na<=0.7, Si<=1.4) [RHS<=0]` | #27321, #27346, #27392 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27334, #27379, #27380, #27425, #27426, #27427 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27429 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27430, #27431 | sbilanciata × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26620 | `Type <- (Na<=1.5) [RHS<=6]` | 1122 |
| 26625 | `Type <- (Fe<=15) [RHS<=6]` | 1407 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 78.79%; il minimo è 78.79%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 13882 regole riduce il termine quadratico di circa **3.9 volte** ((27445/13882)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8786 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_1/soglia_15/rfd_potate_glass_43_1_soglia_15.csv`
