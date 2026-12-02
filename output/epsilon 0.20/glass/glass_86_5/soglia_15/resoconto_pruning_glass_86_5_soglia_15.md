# Potatura semantica delle RFD — glass_86_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_86_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 11817 |
| RFD rimosse | 15628 |
| Riduzione | 56.9% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 11817 |
| Cluster con più di una RFD | 3653 |
| Cluster da una sola RFD | 8164 |
| RFD con donor set vuoto (non fuse) | 6430 |
| Stima del fattore quadratico (iniziali/finali)^2 | 5.39x |

## Lettura del risultato

La riduzione è 56.9% (15628 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3653 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 8 regole; rappresentante scelta: #17337 `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17337 | `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | 4 | 633 | 0.6602 | 0.0000 | **rappresentante** |
| 17358 | `Ca <- (Al<=0.9, K<=0.4, Mg<=1.5, Si<=1.5) [RHS<=4]` | 4 | 630 | 0.6633 | 0.0146 | sbilanciata (somma distanze 0.6633 contro 0.6602) |
| 17668 | `Ca <- (Al<=1.2, K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | 5 | 609 | 0.6626 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17668 ha 5 attributi LHS contro 4 di #17337, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 47 regole; rappresentante scelta: #18169 `Ca <- (K<=0.2, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 18169 | `Ca <- (K<=0.2, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=3]` | 4 | 580 | 3.3965 | 0.0000 | **rappresentante** |
| 18172 | `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | 4 | 650 | 6.9096 | 0.1538 | sbilanciata (somma distanze 6.9096 contro 3.3965) |
| 18841 | `Ca <- (K<=0.2, Mg<=1.5, Na<=1, Si<=1.3) [RHS<=3]` | 4 | 566 | 3.7645 | 0.0178 | sbilanciata (somma distanze 3.7645 contro 3.3965) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #18169 ha la somma di distanze minima (3.3965). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #18172 (6.9096). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #349 `Na <- (Al<=1, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #12, #14, #105, #352 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #207 `Na <- (Al<=0.7, Ca<=0, Mg<=0, Si<=0.9) [RHS<=1.5]` | #18, #19, #20, #21, #27, #29, #35, #37, #57, #59, #63, #64, #65, #66, #67, #69, #70, #72, #74, #76, #77, #78, #79, #80, #81, #84, #85, #86, #90, #91, #92, #93, #97, #109, #116, #117, #118, #119, #120, #121, #122, #123, #124, #125, #126, #127, #128, #129, #186, #187, #188, #189, #190, #191, #192, #195, #232, #233, #234, #235, #238, #240, #306, #311, #360, #361 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #32, #33, #38, #237, #239, #321, #374, #380 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #24, #25, #96, #98, #108, #110, #377 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #26, #36, #88, #94, #375 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #28 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0.8, Type<=1) [RHS<=1.5]` | #382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #250 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.5]` | #39, #270 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #249 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.2, Si<=0.8) [RHS<=1.5]` | #40, #44, #266, #269, #278 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #41, #42, #136, #137, #138, #140, #201 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #247 `Na <- (Ca<=1, ID<=13, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #43 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #273, #285 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #338, #373 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #56, #58, #60, #62, #75, #106, #107, #130, #205, #206, #208, #303, #365, #366, #367, #368 | condizione ridondante × 16 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61, #68, #71, #114 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #89 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=1, Type<=1) [RHS<=1.5]` | #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #337 `Na <- (Al<=0.3, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #99, #335 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #100 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1.5]` | #102, #267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #241 `Na <- (Al<=0.9, Ca<=4, ID<=12, K<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #214, #242, #243, #291 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #103 `Na <- (Al<=0.7, ID<=15, K<=0.4, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #113 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #112, #115 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #134, #135, #162 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #147, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #151 `Na <- (Al<=0.4, Ca<=1, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #347 `Na <- (Al<=0.2, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1.5]` | #152, #169, #277 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #157 `Na <- (Al<=0.4, Ca<=1, ID<=15, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #265 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #276 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #160, #161 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #167, #170, #177, #204, #245 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #166 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #172 `Na <- (Al<=0.4, Ca<=1, ID<=4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #261 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #185, #290, #357 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #196, #197 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #200 `Na <- (Ca<=1, ID<=15, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.5]` | #248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #210, #307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #223 `Na <- (ID<=2, K<=0, Si<=0.6) [RHS<=1.5]` | #355 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #259 `Na <- (Ca<=1, ID<=7, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #286 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #372 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #301 `Na <- (Al<=1, Ca<=0, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #302, #304, #305, #309 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #358 `Na <- (Ba<=2, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #427, #432, #553, #610, #661 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #393, #396, #418, #422, #526, #556, #599, #626, #642 | condizione ridondante × 9 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #397, #429, #445, #463, #510, #541, #551 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #431 `Na <- (Al<=0.4, Ca<=0, Mg<=0, Type<=1) [RHS<=1.4]` | #404, #464, #465, #466, #467, #511, #515, #516, #517, #533, #536, #539, #565, #583, #590, #662, #668, #669 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #407, #409, #410, #414, #448, #449, #496 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #447, #561, #562, #563, #612, #613, #614, #622 | condizione ridondante × 10 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #440, #442, #492 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #544 `Na <- (Al<=0.8, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #481 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.4]` | #439 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #443 `Na <- (Ca<=1, Fe<=0, ID<=15, K<=0, Mg<=1.5) [RHS<=1.4]` | #483, #520, #550, #552 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #454 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=0.3, Si<=0.2) [RHS<=1.4]` | #444, #455, #461, #542 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453, #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #468 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Si<=0.5, Type<=1) [RHS<=1.4]` | #694, #702 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #548, #598, #621, #681 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #473, #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #475 `Na <- (Al<=0.2, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #474, #480, #494 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #488 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #476, #477, #487, #495 | sbilanciata × 4 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #619, #680 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #690 `Na <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=1.4]` | #512, #585, #696 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #513, #687 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #518 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #688, #697 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #519 `Na <- (Ca<=2, K<=0, Mg<=1.5, Si<=0.2, Type<=3) [RHS<=1.4]` | #663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #524 `Na <- (Ca<=2, K<=0, Si<=0.1, Type<=3) [RHS<=1.4]` | #664, #699 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #698 `Na <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.4]` | #527, #535 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #531, #534 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #606 `Na <- (Al<=0.2, K<=0.1, Mg<=1.4, Si<=0.1) [RHS<=1.4]` | #566, #701 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #665, #666 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #574, #576, #578, #579, #580, #582 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #575, #581 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #577, #604 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #601, #654, #686 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634, #635 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #695 `Na <- (Al<=0.1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #689, #700 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #704 `Na <- (Ca<=0, Mg<=0, Si<=0.1) [RHS<=1.3]` | #757, #758, #759, #760, #762, #764, #789, #793, #794, #803, #804, #805, #806, #807, #811, #816, #854, #858, #861, #880, #886, #890, #900, #906, #908, #910, #958, #963, #965, #982, #983, #997, #998, #1001, #1003 | condizione ridondante × 35 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #996 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #709, #846, #974, #975, #1038 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #710 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #745, #831, #833 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #749 `Na <- (Ca<=1, ID<=8, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.3]` | #718, #720, #737, #741 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #750 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.3]` | #721, #739 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #722 `Na <- (Ca<=1, ID<=8, K<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.3]` | #770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #723, #784, #787 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #753, #774, #851, #852, #941, #942, #943, #945, #947, #980 | condizione ridondante × 11 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #726, #786 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #955 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #736 `Na <- (Ca<=1, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #748, #801, #830, #842, #843, #844 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #742 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #744 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=0.1, Si<=0.2) [RHS<=1.3]` | #755, #849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #747, #832, #850 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #761, #920, #1008, #1021, #1032, #1033 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #779, #825, #826, #827, #835, #869 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #780 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #838 `Na <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #782 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #839 `Na <- (Al<=0.7, ID<=15, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=1.3]` | #785, #800, #837, #848, #870 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #951 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1029 `Na <- (Al<=0.7, K<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1.3]` | #790, #1013, #1015, #1030 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #961, #968, #988, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #802, #1006, #1007, #1026, #1027 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #815 `Na <- (Al<=0.3, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #808, #813, #817, #819 | sbilanciata × 4 |
| RHS=Na, soglia 1.3 | #823 `Na <- (Al<=0.4, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=1.3]` | #812, #822 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #814, #818, #820, #821 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867, #868 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #828 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #847, #938, #950, #954, #979, #1005 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #876, #877, #878, #879, #881, #887, #892, #893, #894, #897, #899, #907, #984, #985 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #882, #883, #889, #901, #902 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #967 `Na <- (Al<=0.4, Ca<=4, K<=0.1, Si<=0.1, Type<=2) [RHS<=1.3]` | #903, #904, #969, #970, #1002, #1016, #1019 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #937, #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #936, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #939, #1004 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #957 `Na <- (Al<=0.1, Ca<=4, K<=0, Si<=0.8, Type<=1) [RHS<=1.3]` | #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1011, #1020, #1025, #1028 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #1022 `Na <- (Al<=0.3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1031, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1037 `Na <- (Al<=0.2, K<=0, Mg<=0.1, Si<=0.7, Type<=3) [RHS<=1.3]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1299 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1046 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1065, #1082, #1174, #1214, #1225, #1232, #1248, #1258, #1262 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1050, #1052, #1053, #1058, #1066, #1067, #1068, #1154, #1155, #1160, #1163, #1189, #1190, #1222, #1271, #1342, #1350 | condizione ridondante × 17 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1099, #1127, #1162, #1259 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1191, #1244, #1257, #1276, #1344, #1345 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1090, #1130, #1147, #1164, #1187, #1285, #1302, #1304 | condizione ridondante × 9 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1073, #1098, #1156, #1298 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1074, #1104, #1157, #1312 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1306 `Na <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1.2]` | #1075, #1087, #1091, #1182, #1332 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1079, #1267 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1330 `Na <- (Ca<=4, ID<=14, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1105, #1118, #1119, #1148, #1168, #1331 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1101 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1128 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1356 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1112 `Na <- (Al<=0.5, Ca<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1116, #1135, #1137, #1150, #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1171, #1283, #1300, #1305 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1159, #1166, #1281, #1293, #1303 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1338, #1353 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1173, #1213, #1254, #1260, #1261 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1181 `Na <- (Ca<=1, ID<=15, K<=0, Si<=0.1) [RHS<=1.2]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1317, #1333 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1220 `Na <- (Al<=0, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=1.2]` | #1224, #1289, #1336, #1347, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1343 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1266 `Na <- (Al<=0.2, ID<=15, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1249, #1255 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1270 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=1) [RHS<=1.2]` | #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1297 `Na <- (Al<=0, ID<=15, K<=0.3, Si<=0.5) [RHS<=1.2]` | #1340, #1349, #1351 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1357, #1358, #1360, #1414 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1359, #1413 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1451 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #1361, #1363, #1410, #1423, #1442 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1362, #1364, #1407, #1443, #1450, #1453, #1454 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #1366 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #1403, #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1369, #1446, #1447 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1426, #1445, #1482, #1483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1385 `Na <- (Ca<=1, ID<=8, Si<=0) [RHS<=1.1]` | #1398, #1480 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1397 `Na <- (Ca<=1, ID<=14, Mg<=1.3, Si<=0) [RHS<=1.1]` | #1430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1408 `Na <- (ID<=5, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1419 `Na <- (Ca<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #1468, #1487 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1449 `Na <- (Al<=0.3, ID<=11, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1421, #1422, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 8 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #1518 `Na <- (Al<=0.2, Ca<=2, ID<=14, K<=0.4, Si<=0.1) [RHS<=1]` | #1490, #1500, #1520 | sbilanciata × 3 |
| RHS=Na, soglia 1 | #1513 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #1493, #1499, #1503, #1521, #1534 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1 | #1525 `Na <- (ID<=15, K<=0.2, Mg<=1.5, Si<=0) [RHS<=1]` | #1494, #1529, #1536, #1539 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1543 `Na <- (Ca<=0, K<=0.2, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #1498, #1544 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1502, #1507, #1514, #1515, #1522, #1537, #1538, #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1587 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #1548, #1549, #1551, #1552, #1554, #1602, #1604, #1606 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1592 `Na <- (Al<=0.1, ID<=14, K<=0.1, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1594 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 0.9 | #1568 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1578, #1579, #1608 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1651 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #1619 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1621 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #1631, #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #1740 `Na <- (Al<=0.1, Ca<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #1700 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #1744 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #1717, #1718 | condizione ridondante × 2 |
| RHS=Na, soglia 0.5 | #1769 `Na <- (Al<=0.1, ID<=11, K<=1.3, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2103 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1826, #2071 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2120 `Mg <- (Al<=0.1, ID<=14, K<=0, Si<=0.1) [RHS<=1.5]` | #1828, #1886, #2124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1829, #1860, #1915, #2039, #2052, #2069, #2127 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1830, #1957 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1989 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.8, Type<=2) [RHS<=1.5]` | #1831, #1833, #1834, #1988, #2027, #2028, #2029, #2059 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1965, #1972, #1994, #2030, #2082, #2088, #2095 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1840, #1967, #2084 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1856 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1841, #1867, #1889, #1894 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1843 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1859, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1935, #1941, #2022, #2072, #2089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1990, #2055, #2056 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2012 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Si<=0.2, Type<=0) [RHS<=1.5]` | #1855, #1887, #1916, #2009, #2100 | sbilanciata × 5 |
| RHS=Mg, soglia 1.5 | #2123 `Mg <- (Al<=0.5, ID<=2, K<=0, Si<=1.5) [RHS<=1.5]` | #1858 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1866, #2002 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1862, #1871, #1881, #1960, #1961, #1969, #1982, #1992, #2005, #2007, #2037, #2065, #2066, #2067, #2076, #2105, #2106, #2107, #2108, #2111, #2112, #2114, #2115, #2140, #2141, #2142, #2143, #2144, #2145 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #2015 `Mg <- (Al<=0.2, Ca<=2, ID<=15, Na<=0) [RHS<=1.5]` | #1865, #1920, #1921, #1922, #1923, #2023, #2038, #2044, #2049, #2061, #2097 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1869 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1962 `Mg <- (Al<=0.1, Na<=0, Si<=1.5, Type<=1) [RHS<=1.5]` | #1877, #1883, #1996, #2054 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1879 `Mg <- (Al<=0.1, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1.5]` | #2075 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2035 `Mg <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=1.5]` | #1880 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1953, #1959, #2086, #2138 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1899 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1958, #1966, #2118, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1968, #1995, #2000 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1971 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1913 `Mg <- (Al<=0.2, Ca<=0, ID<=4, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #2063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1924 `Mg <- (Al<=0.4, Ca<=1, ID<=10, Na<=0.3, Si<=0.1) [RHS<=1.5]` | #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1938 `Mg <- (Ca<=1, ID<=3, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1929, #2064 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #1930, #2017, #2045, #2062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2018 `Mg <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.2) [RHS<=1.5]` | #1932, #1936 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2101, #2116 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1940, #2113 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1947 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.5, Si<=0.8) [RHS<=1.5]` | #2083 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1950 `Mg <- (Al<=0.7, Ba<=0, Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1.5]` | #1975, #1980, #1987, #1997, #2053 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1951 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.4, Si<=0.3) [RHS<=1.5]` | #1993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1964 `Mg <- (Al<=0.8, Ca<=1, K<=0, Na<=0.8, Si<=0) [RHS<=1.5]` | #1979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2034 `Mg <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1.5]` | #1970, #2135 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1976 `Mg <- (Al<=0.4, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #2047, #2119 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #2014, #2070 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2077 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.1, Na<=0.7, Si<=0.8) [RHS<=1.5]` | #2031, #2085, #2090, #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2148, #2177, #2252, #2261, #2284 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166, #2178, #2192, #2273 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2167, #2168, #2188 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2202 `Mg <- (Al<=0, Na<=0.2, Si<=0.3, Type<=1) [RHS<=1.4]` | #2172 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2260 `Mg <- (Al<=0, ID<=5, Si<=0.5) [RHS<=1.4]` | #2174, #2234, #2281 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2248, #2249, #2256 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2274 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2263 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #2265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2298 `Mg <- (Al<=0.1, ID<=15, Na<=0) [RHS<=1.3]` | #2312, #2317, #2346, #2376, #2380, #2381, #2382, #2399, #2483, #2484, #2506, #2520, #2537, #2589 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2300, #2358, #2372, #2434, #2435, #2444, #2465, #2538, #2540, #2541 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2301, #2305, #2368, #2409, #2436, #2440, #2513, #2529, #2568, #2572 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2626 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.4, Si<=0) [RHS<=1.3]` | #2302, #2514, #2516 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2303 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.8, Si<=0.9, Type<=4) [RHS<=1.3]` | #2306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2308, #2309, #2406, #2447, #2449, #2453, #2458, #2459, #2472, #2517, #2518, #2519, #2547, #2588 | condizione ridondante × 15 |
| RHS=Mg, soglia 1.3 | #2419 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1.3]` | #2310, #2333 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2323 `Mg <- (Ca<=1, K<=0.2, Na<=0.1, Si<=0) [RHS<=1.3]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2324 `Mg <- (Al<=0.2, ID<=10, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2326, #2328 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2620 `Mg <- (ID<=5, Na<=0, Si<=0.3) [RHS<=1.3]` | #2327, #2335, #2356, #2357, #2363, #2366, #2411, #2420, #2422, #2423, #2424, #2439, #2448, #2457, #2463, #2470, #2478, #2490, #2491, #2492, #2524, #2532, #2548, #2554, #2555, #2556, #2566, #2602, #2603, #2604, #2605, #2629, #2630 | condizione ridondante × 33 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2330, #2396, #2479, #2487, #2493, #2611 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2336 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=1.2, Type<=2) [RHS<=1.3]` | #2339, #2545 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2359 `Mg <- (Al<=0.1, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.3]` | #2337, #2421, #2475 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2355 `Mg <- (Al<=0.1, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.3]` | #2452, #2523, #2544 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2412, #2467, #2558, #2559, #2582, #2583 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2374 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.1, Si<=1) [RHS<=1.3]` | #2379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2387 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2388 `Mg <- (Al<=0.1, Ca<=0, ID<=5, Na<=1.5, Si<=0.8) [RHS<=1.3]` | #2508, #2515 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2402 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2389 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2391 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2590, #2591 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2535, #2550, #2551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2401 `Mg <- (Ca<=1, ID<=3, Na<=0.2, Si<=1) [RHS<=1.3]` | #2488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2417 `Mg <- (Ba<=0, Ca<=1, K<=0, Na<=0, Type<=3) [RHS<=1.3]` | #2418, #2497, #2501, #2504, #2505, #2509, #2510, #2511 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2428 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.5) [RHS<=1.3]` | #2429, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2445, #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2450 `Mg <- (Al<=0.6, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=1.3]` | #2580 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2455 `Mg <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=1.1) [RHS<=1.3]` | #2536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534, #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2485, #2557, #2612 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2500 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2531 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.3]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2600 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.4, Type<=3) [RHS<=1.3]` | #2562, #2564, #2627 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2634 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1.2]` | #2689 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2663 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2637, #2648, #2679, #2692, #2708, #2714, #2719 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.2 | #2657 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #2643, #2677, #2687, #2688, #2726, #2737, #2739 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2644 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.3, Na<=0.7) [RHS<=1.2]` | #2645, #2659, #2662, #2720, #2723, #2727, #2734, #2735, #2736, #2744 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.2 | #2647 `Mg <- (Ca<=1, K<=0, Na<=0.3, Si<=0) [RHS<=1.2]` | #2649, #2651, #2652, #2653, #2669, #2670, #2672, #2673, #2695, #2696, #2699, #2704, #2718, #2743, #2745 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2722 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2660 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.6, Si<=0.9) [RHS<=1.2]` | #2661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2728 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2701, #2702, #2703, #2706, #2710 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #2690 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.9, Si<=1.2, Type<=4) [RHS<=1.2]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2707 `Mg <- (Al<=0.8, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=1.2]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2741 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #2716 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2731 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.2, Na<=0.5, Si<=0.4) [RHS<=1.2]` | #2732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2748 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.3, Si<=0.8, Type<=2) [RHS<=1.1]` | #2754, #2822, #2823, #2831, #2833, #2835 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2749, #2783, #2786 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2751 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #2753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2776, #2777, #2778, #2781, #2820, #2844, #2845, #2846, #2851, #2855, #2856 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2771 `Mg <- (Al<=0.3, Ca<=0, ID<=4, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2796, #2797, #2818, #2857 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2815, #2883 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2853 `Mg <- (Al<=0.7, ID<=2, Si<=0.1) [RHS<=1.1]` | #2787, #2824 | sbilanciata × 2 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2933, #2978, #2994, #3090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #3058 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2887, #2903, #2924, #2930, #2935, #2936, #3048, #3050, #3053, #3105 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1 | #2888 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=0) [RHS<=1]` | #2891, #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2970 `Mg <- (Al<=0.5, Ca<=0, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #2890, #2892, #3040 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2942 `Mg <- (Al<=0, Na<=0.2, Si<=0.1, Type<=1) [RHS<=1]` | #2895, #2912, #3012 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #3022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2922 `Mg <- (Al<=0.5, Ca<=0, ID<=13, Na<=0.6, Si<=1.1) [RHS<=1]` | #2925, #2928, #2934, #2937, #3024, #3025, #3026, #3060, #3117 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2946 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #3049, #3069 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2966, #2972 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2974 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #2976, #3059 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #3055 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2993, #2995 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3112 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #2996, #2997, #2998, #3001, #3004, #3009, #3010, #3061, #3071, #3072, #3073 | condizione ridondante × 11 |
| RHS=Mg, soglia 1 | #3070 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #3005 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3017 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3130 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #3124, #3180, #3299, #3392, #3426, #3429 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3144 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3148, #3161, #3173, #3178, #3181, #3363, #3364, #3367, #3409 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3154, #3155, #3221, #3222, #3242 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3167 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3172, #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3240, #3311, #3314 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3183 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3184 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3205 `Mg <- (Al<=0.8, Ca<=0, ID<=15, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3354, #3389, #3421, #3423, #3424, #3425, #3502 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #3206 `Mg <- (Al<=0.8, Ca<=0, ID<=10, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3207, #3208, #3209, #3211, #3214, #3227, #3248, #3249, #3250, #3255, #3372, #3373, #3374, #3375, #3378, #3420, #3422 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #3213 `Mg <- (Al<=0.3, Ca<=0, ID<=13, Na<=0.6, Si<=1.1) [RHS<=0.9]` | #3251, #3254, #3268, #3369, #3371, #3402, #3418, #3419, #3443, #3445, #3452, #3479, #3491 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3236, #3237, #3460 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3269 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3355, #3432, #3433, #3434 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3276 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #3283, #3357, #3440, #3442 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3328 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #3331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3334 `Mg <- (Al<=0, Ca<=1, ID<=14, Si<=0.5) [RHS<=0.9]` | #3464 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3343 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3351 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.9]` | #3352, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3674 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3507, #3591, #3647, #3680, #3741, #3743, #3744 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3679, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3527 `Mg <- (Al<=0.1, ID<=15, K<=0.1, Na<=0) [RHS<=0.8]` | #3529, #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3575 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #3530, #3707 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3554 `Mg <- (Al<=0.5, Ca<=0, ID<=9, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3531, #3532, #3533, #3534, #3535, #3538, #3540, #3541, #3542, #3543, #3545, #3548, #3562, #3596, #3597, #3598, #3599, #3601, #3602, #3640, #3645, #3660, #3661, #3662, #3664, #3668 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3659 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #3539, #3632, #3663, #3666, #3669, #3671 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.8 | #3553 `Mg <- (Al<=0.1, Ca<=0, ID<=15, K<=0.3, Na<=1) [RHS<=0.8]` | #3547, #3600, #3635, #3667 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3560 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #3579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3675 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #3580, #3584 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3683 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #3585, #3590, #3605, #3643, #3709, #3740, #3746 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3616, #3722, #3747 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3650 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #3712, #3727, #3730, #3732 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3681 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3684, #3710 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3785 `Mg <- (Al<=0.1, Ca<=0, ID<=14, K<=0.1, Si<=0.8) [RHS<=0.7]` | #3758, #3771, #3776, #3777, #3779, #3790, #3791, #3792, #3795, #3835, #3844, #3845, #3865, #3879 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.7 | #3783 `Mg <- (Al<=0.5, Ca<=0, ID<=2, K<=0.1, Si<=0.8) [RHS<=0.7]` | #3759, #3775, #3780, #3786, #3820, #3823, #3824 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3869 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3761, #3895 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3803 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3858 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3909 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #3770, #3772, #3774, #3778, #3787, #3818, #3819, #3827, #3828, #3838, #3839, #3847, #3860, #3861, #3862, #3866, #3867, #3868 | condizione ridondante × 18 |
| RHS=Mg, soglia 0.7 | #3810 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3885, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3813 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #3891 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3904 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3849 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3888 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3897 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3900 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3901, #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #4043 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #3930, #3935, #3937, #3938, #3941, #3942, #3944, #3953, #3954, #3960, #3965, #3966, #3968, #3970, #3985, #3993, #4013, #4029, #4030 | condizione ridondante × 19 |
| RHS=Mg, soglia 0.6 | #3934 `Mg <- (Al<=0.8, Ca<=0, ID<=12, K<=0.3, Na<=0.6, Si<=0.5) [RHS<=0.6]` | #3975 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #4051 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #3976 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4061 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #4221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4211 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #4062, #4113, #4192, #4200, #4203 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4067 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #4070, #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4144 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #4071 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4216 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #4074, #4075, #4080, #4082, #4083, #4099, #4104, #4106, #4107, #4110, #4114, #4116, #4117, #4140, #4147, #4150, #4151, #4152, #4159, #4163, #4196, #4217, #4222 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4162 `Mg <- (Al<=0.8, Ca<=0, ID<=5, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #4092, #4129, #4130, #4133, #4134, #4135, #4166, #4183, #4184, #4185, #4186, #4187 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4238 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #4100, #4131, #4146, #4173, #4176, #4178, #4179, #4181, #4188, #4189, #4190, #4205, #4210, #4215, #4223, #4224, #4244 | condizione ridondante × 17 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4111, #4123 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4121 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #4122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4126 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=0.7) [RHS<=0.5]` | #4127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4228 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #4218, #4220, #4229, #4231 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.4 | #4260 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #4248, #4250, #4261, #4302 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4264 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4285 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #4300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4345 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #4311, #4330, #4342, #4346, #4394 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.3 | #4329 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #4312, #4319, #4331, #4358, #4359, #4410, #4412 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4388 `Mg <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0.3]` | #4313, #4335, #4375 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4386, #4387, #4397, #4398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4339 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #4381 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4351 `Mg <- (Al<=0.1, Ca<=1, ID<=5, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4382, #4392 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4384 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4391 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #4401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4417, #4418 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #4451 `Mg <- (Al<=0.2, ID<=2, K<=0.3, Na<=0) [RHS<=0.2]` | #4419, #4426, #4433, #4443, #4452, #4471, #4472, #4484, #4488, #4494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.2 | #4438 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #4432 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4448 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4481 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4475 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #4461, #4462, #4474, #4478, #4500 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #4486 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #4483, #4492 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.1 | #4504 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #4505, #4549, #4560, #4561, #4562, #4568, #4569, #4571, #4572, #4574 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #4565 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4674, #4692, #4709, #4737, #4771, #4785, #4786, #4788, #4791 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4710, #4711, #4716, #4740, #4754, #4798 | condizione ridondante × 11 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4628, #4675, #4799 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4644, #4687 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4787 `Al <- (Ca<=3, ID<=2, K<=1.3) [RHS<=1.5]` | #4601, #4604, #4630, #4655, #4715 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4602 `Al <- (Ca<=5, ID<=1, Mg<=1, Na<=1.2) [RHS<=1.5]` | #4712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4615, #4713, #4714, #4762 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4741, #4747, #4748, #4749, #4813 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4608, #4636, #4637, #4780, #4792 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4694 `Al <- (Ba<=0, Na<=0.7, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4678 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4781 `Al <- (Ca<=0, ID<=15, K<=0.5) [RHS<=1.5]` | #4611, #4619, #4670, #4671, #4725, #4800, #4808, #4820 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4623, #4682, #4683, #4720, #4726 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4618, #4624, #4695, #4752, #4755 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4753, #4756, #4766, #4782 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4691, #4816 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702, #4703, #4705 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4641, #4676, #4699, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661, #4735, #4739, #4778 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4823 `Al <- (Ca<=2, ID<=7, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4765, #4790, #4825 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4653, #4656, #4701, #4718, #4751, #4773, #4789 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4821 `Al <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.5]` | #4657, #4721, #4764 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4663 `Al <- (Ba<=0, Si<=1, Type<=0) [RHS<=1.5]` | #4677, #4761, #4807 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4669, #4673, #4704, #4745, #4809 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4797 `Al <- (Ca<=1, ID<=8, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4697 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4815 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4723 `Al <- (Ba<=0, ID<=8, K<=0.5, Na<=1.5) [RHS<=1.5]` | #4819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4730 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4841, #4845, #4847, #4859, #4860, #4905 | condizione ridondante × 7 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4919 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4955 `Al <- (Na<=0, Si<=0.4, Type<=4) [RHS<=1.4]` | #4843, #4917, #4946, #4947 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4921 `Al <- (K<=0, Na<=0, Si<=0.9) [RHS<=1.4]` | #4844 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4931 `Al <- (Ba<=1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4864, #4867, #4902, #4924 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4927, #4932 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4853, #4913, #4933 | sbilanciata × 3 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4877, #4934, #4941 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4909, #4922 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4918, #4944, #4945, #4948, #4950 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4895 `Al <- (ID<=15, K<=1.5, Na<=0) [RHS<=1.4]` | #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4939 `Al <- (ID<=13, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #4896, #4936 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4912 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.8) [RHS<=1.4]` | #4943 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5066 `Al <- (Ba<=0, Ca<=0, Si<=0.6, Type<=1) [RHS<=1.3]` | #4958, #4959, #5004 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5080 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #4978, #4993, #5007, #5016, #5031, #5033, #5042, #5089 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4975, #4976, #4983, #4987, #4988, #4990, #5013, #5045, #5063, #5065, #5086, #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4995 `Al <- (Na<=0, Si<=0.1) [RHS<=1.3]` | #5001, #5069 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #4998, #5082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #5038, #5047, #5055, #5062, #5078 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5017 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #5012, #5090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5051, #5091 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5155 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #5094, #5131 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5105, #5107, #5108, #5124, #5125, #5143, #5200 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Al, soglia 1.2 | #5103 `Al <- (Ba<=1, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5159 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #5116, #5135, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5219, #5248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5241 `Al <- (Ca<=1, ID<=15, Na<=0.2) [RHS<=1.2]` | #5129, #5157 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5133, #5134, #5190, #5191, #5238, #5239 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5153, #5225, #5229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5185 `Al <- (Ca<=1, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5141, #5154, #5162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5192, #5193 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5234 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #5161, #5233 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5247 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #5182 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5374, #5398, #5401, #5403, #5413, #5465 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5254, #5266, #5325, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5344, #5350, #5454, #5505, #5510 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5260, #5286, #5287, #5299 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5261, #5283, #5387, #5389, #5405 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5489, #5515 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5511 `Al <- (ID<=7, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5443, #5444, #5482, #5483, #5484, #5485, #5490 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5288 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #5358, #5450 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5346 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5486, #5487, #5491, #5493 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5509 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5310, #5411 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5319, #5355, #5370, #5371, #5373, #5407, #5439, #5469, #5470 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5321 `Al <- (Ca<=1, ID<=11, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5326, #5330 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5420, #5429 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5353 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5354 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5357 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.5, Type<=2) [RHS<=1.1]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5365, #5378, #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5363, #5421, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5377, #5379, #5422, #5462 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5504 `Al <- (Ba<=0, Ca<=0, Si<=0.6, Type<=0) [RHS<=1.1]` | #5380 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5386, #5392 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5528 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #5391 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5441, #5442, #5456, #5459, #5508 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415, #5464, #5514 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5658, #5675, #5808, #5861, #5871, #5872 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5600, #5685, #5818, #5841, #5862 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5651, #5695, #5731, #5769, #5789, #5865 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5535 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5536, #5650, #5683, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5537, #5604, #5712, #5718, #5891, #5892, #5893 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5538, #5613, #5656, #5784 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5763, #5848 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5681 `Al <- (Ca<=2, ID<=12, K<=0.7, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5619, #5665, #5673, #5674, #5682, #5797, #5798, #5801, #5825 | sbilanciata × 7; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5620, #5644, #5666, #5668, #5670, #5735, #5736, #5737, #5739, #5747, #5775 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5639 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #5544, #5545, #5570, #5645, #5687, #5700, #5776, #5777, #5840, #5860 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5546, #5578, #5614, #5621, #5667, #5671, #5672, #5738, #5740, #5805, #5807, #5836, #5838, #5859, #5881 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5888 `Al <- (ID<=4, Na<=0.2, Si<=1.4) [RHS<=1]` | #5549, #5584, #5585, #5794, #5858 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5551 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5552, #5593, #5679, #5754, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5822, #5876, #5890 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5555, #5557, #5711, #5713, #5782 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5577 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5580, #5748 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5680, #5690, #5691, #5751, #5760, #5761 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5624 `Al <- (Ca<=0, ID<=13, Si<=0.6) [RHS<=1]` | #5596, #5820 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5752 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693, #5694, #5762 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5599 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #5647, #5722, #5800, #5811, #5815, #5819, #5842 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5601, #5678, #5726, #5757, #5799, #5824 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5615 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5635 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #5664 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5636 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.6) [RHS<=1]` | #5721 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5637, #5640, #5655, #5780, #5786 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5814, #5817 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5719 `Al <- (ID<=9, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #5652, #5696, #5770, #5790 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5657 `Al <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5) [RHS<=1]` | #5662, #5783 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5661 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #5663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5755, #5823, #5844 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5843 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5723 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5724 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=1]` | #5827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5728, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5884 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #5732, #5795, #5868 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5870 `Al <- (Ba<=0, ID<=8, Na<=0.4, Si<=0.6) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5765, #5766, #5767, #5768, #5787, #5788 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #6077, #6151, #6327 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6083 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6137, #6259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5900 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6170 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #5901, #6067, #6068, #6072, #6074, #6165, #6367, #6371 | sbilanciata × 8 |
| RHS=Al, soglia 0.9 | #6376 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6363 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5916, #6070, #6096, #6231, #6300 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #5911, #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5909 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.9]` | #6125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5960, #6210 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6348, #6350 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #5914, #5915, #5997, #6187, #6225, #6236 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5931, #6184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5946, #5957, #5980, #6100, #6194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5940, #5951, #5978, #5981, #6192 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6047 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #5920, #5956, #6264, #6297 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #5922, #5923, #6366, #6381 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #5925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5929 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6232, #6233 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #5932, #6234 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6148 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #5934, #6053 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #6055, #6061 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5995, #5999 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6064, #6175, #6180, #6310 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6146 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #5938, #6204, #6247, #6305, #6308, #6336, #6339 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5952 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #5953, #5961, #5979, #6114, #6359, #6360 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5994, #6038, #6102, #6263, #6296, #6322 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5984 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5963 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #5965, #5985 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5964 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5986, #6048, #6112, #6244 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5971 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5972, #6016, #6017, #6018, #6122, #6162, #6182, #6189, #6217, #6317 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #5977 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #6113 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #5987 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6164 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5988, #5989 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6195, #6196 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5996 `Al <- (ID<=15, K<=0, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #6223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5998 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #6219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6374 `Al <- (ID<=2, Na<=0.2, Si<=1.4) [RHS<=0.9]` | #6002, #6266, #6269, #6342 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6285, #6287, #6354 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6013 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6014 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6015 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #6181, #6313 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6019, #6020, #6201, #6239, #6318 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6379 `Al <- (ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #6023, #6105, #6206 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6031, #6193 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6309 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6041, #6389 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6045 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #6292 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6054, #6056 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6059, #6203, #6208 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6062, #6134, #6250 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6172, #6173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6073 `Al <- (Ca<=2, ID<=13, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6081, #6253, #6254 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6080 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6255, #6258 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #6082, #6256, #6260 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6087 `Al <- (Ba<=0, ID<=8, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6301, #6303 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6109 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #6190, #6276, #6277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6119 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6245, #6388 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6369 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138, #6368 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #6294 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6188, #6218, #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6167 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6185 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6343 `Al <- (Mg<=0.1, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.9]` | #6200, #6241 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6212 `Al <- (Ca<=1, ID<=12, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6228 `Al <- (K<=0.4, Si<=0, Type<=0) [RHS<=0.9]` | #6340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6375 `Al <- (ID<=4, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6270, #6365 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6283 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6286 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6387 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6372, #6373 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6391 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #6432, #6433, #6635, #6723, #6726 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6580 `Al <- (ID<=9, K<=0, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #6395, #6396, #6539, #6584, #6681 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6455, #6540, #6541, #6629 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6583, #6624, #6647 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6410, #6420, #6427, #6465, #6469, #6609 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6408, #6421, #6466, #6467, #6601, #6602, #6642 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6611 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6453, #6471, #6519, #6520, #6521, #6589, #6615 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6468 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6429, #6470, #6644 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6412 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #6414, #6448, #6451, #6566, #6623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6413, #6415, #6450, #6506, #6565, #6567, #6622 | condizione ridondante × 7 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6418, #6598, #6607, #6643 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6525, #6543, #6544, #6588, #6728 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6446, #6460, #6542, #6571, #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6517 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #6447, #6491, #6573, #6619, #6620, #6698 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6452, #6691, #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6473, #6477, #6502, #6503, #6504, #6616, #6617, #6639, #6672, #6677, #6678, #6693, #6731, #6737, #6742 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6586, #6630, #6636, #6683, #6707 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6669, #6682, #6688, #6733, #6743 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6690, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6487 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6486, #6500, #6556, #6569, #6640, #6673, #6686, #6738 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6679 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.8]` | #6488, #6576, #6582 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6739 `Al <- (Ba<=1, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6489, #6736 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6497, #6498, #6515, #6667, #6695, #6697, #6702, #6719 | condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568, #6660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6508, #6633, #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6522, #6610, #6613 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6534, #6535, #6614 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6597 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6529, #6548 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6550 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #6532, #6533, #6551 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6538 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6555, #6705 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6552 `Al <- (Ba<=0, ID<=4, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=0.8]` | #6654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6553 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.1, Si<=1.5) [RHS<=0.8]` | #6572, #6574, #6627, #6628, #6651, #6652, #6653, #6656, #6664 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6578 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #6648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6637 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6704 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6680 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6638 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6747 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #6748, #6764, #6778, #6781, #7116 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6868, #6869, #6916, #6920, #7102, #7124 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7077 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6752, #6808, #6854, #6963, #6973, #6974, #7017, #7031 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #6753 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6849, #6983 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769, #6906 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6773 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6812 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #6825, #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6766 `Al <- (ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #6777, #7036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7004 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6771 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6772, #6775, #6810, #6850, #6921, #6987, #7107 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6899, #6913, #6928, #6929, #6993, #7119 | condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6788, #6815, #6875, #6879, #6922, #6951, #6970, #6971, #6975, #7016, #7042, #7046, #7049 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6792, #6873, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6816 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.7]` | #6793, #6871, #6883 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6794, #6795, #6814, #6817, #6831, #6872, #6884, #7100, #7101 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #6942 `Al <- (Ba<=0, ID<=13, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6888, #6889, #6910, #6939, #6998, #7001 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Al, soglia 0.7 | #6798 `Al <- (Ca<=1, K<=0, Na<=0, Si<=0.1) [RHS<=0.7]` | #6860, #7011, #7012 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6824, #6900, #6965 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #7019, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7010, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6896, #7088, #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6838, #7026, #7082, #7086, #7090, #7132, #7134 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7018 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #6843, #7076, #7079, #7080, #7095, #7129 | sbilanciata × 6 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6901, #6961, #7081 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7084 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6855, #6902, #7083 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6865 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #6866, #6890, #6891, #6949, #6950, #6976, #6977, #6978, #7020 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6912 `Al <- (ID<=8, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6880, #6924, #6925, #6947, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6885, #6945 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6892 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6980 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #6894, #6982, #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6898, #6915 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6904, #6917, #6926, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6999 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6908, #6934 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6909 `Al <- (ID<=10, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #7000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7117 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7122 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6937 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6941, #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7013 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #6968, #6972, #7142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7021 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #6979, #7025, #7037 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7023, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7144, #7145, #7146, #7147, #7150, #7151, #7153, #7154, #7214, #7236, #7309, #7374, #7375, #7376, #7401, #7409, #7412, #7413, #7453, #7464, #7537 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #7156 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #7221, #7336, #7337, #7386, #7387, #7469, #7471, #7552 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #7159 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #7482, #7496, #7510, #7511, #7513, #7522 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7355 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7160, #7161, #7235, #7245, #7248, #7252, #7255, #7259, #7260, #7276, #7277, #7364, #7476 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7208, #7253, #7473, #7550 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7173 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #7175, #7179, #7210, #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7185, #7187, #7257, #7258, #7261, #7274, #7354, #7356, #7452, #7479, #7481 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7209 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #7516 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7215 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #7549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7220, #7506, #7526, #7527 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7237, #7239, #7297, #7303, #7377, #7382, #7402, #7406 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7240, #7294, #7295, #7372, #7410, #7430, #7431 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7241, #7292, #7293, #7298, #7304, #7308, #7313, #7370, #7380, #7403, #7408, #7415, #7416, #7417, #7421, #7422, #7426, #7427, #7434, #7499, #7543 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7436, #7441 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7243, #7404, #7405, #7419, #7541 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #7249 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=1.4, Si<=0.4) [RHS<=0.6]` | #7256, #7388, #7519 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7505 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7296, #7302, #7330, #7331, #7381 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7301 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #7440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7539 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7503 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7307, #7310, #7373, #7432, #7507, #7509 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7362 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7554 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7361 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #7465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7517 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #7371 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7435, #7520 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7443 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #7540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7466 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #7467, #7494 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7492 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7495, #7497 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7639 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #7568, #7571, #7576, #7577, #7651, #7652, #7668, #7669, #7670, #7683, #7692, #7711, #7742, #7743, #7746, #7747, #7751, #7754, #7756, #7767, #7768, #7775, #7776, #7777, #7787, #7790, #7818, #7820, #7824, #7877, #7878, #7882 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7593, #7594, #7641, #7765, #7779, #7783, #7841 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7731 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7598, #7671, #7672, #7734, #7757, #7780, #7873, #7874 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7812, #7840 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7629 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #7807, #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7687 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #7702, #7706, #7707, #7710, #7712, #7720, #7763, #7773, #7786, #7833, #7876, #7880 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705, #7771 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7708 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #7806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7770, #7793 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7849, #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7887 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7869 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=1, Si<=0.1) [RHS<=0.5]` | #7890 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035, #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7966 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.1) [RHS<=0.4]` | #8011, #8013, #8022, #8043, #8045, #8046, #8084 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8074 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #8075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8615 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=1.1) [RHS<=1.5]` | #8259, #8380, #8433, #8591 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8363, #8370, #8371 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8262 `Si <- (Al<=0, Ca<=1, Mg<=0.7, Na<=1.1, Type<=3) [RHS<=1.5]` | #8298, #8299, #8303, #8364, #8553 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8271, #8413, #8576 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8414, #8478, #8479 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8282, #8454, #8494 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8492, #8538, #8567, #8568, #8623 | condizione ridondante × 8 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8286, #8443, #8580, #8602 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8389, #8473, #8638 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8635 `Si <- (Al<=1.4, Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8291, #8409, #8637 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574, #8575 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8295, #8319, #8327, #8328, #8337, #8374, #8376, #8377, #8423, #8427, #8503, #8518, #8519, #8525, #8527 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8639, #8641, #8642 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8300, #8383, #8426, #8428, #8469, #8529, #8610 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315, #8481 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8360, #8362, #8392, #8393, #8394, #8416, #8419, #8420, #8421, #8422, #8501, #8502, #8517 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8317 `Si <- (Al<=1.3, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #8318, #8513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8614 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8324, #8333, #8338 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8378 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.5) [RHS<=1.5]` | #8336, #8339, #8340, #8547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8551 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8345 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8347 `Si <- (Ca<=3, ID<=6, K<=0, Mg<=0.4) [RHS<=1.5]` | #8477 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8387, #8590 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8356, #8475 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8396, #8402 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8368 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8395 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369, #8386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8398, #8399, #8400, #8554, #8555, #8556 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8425 `Si <- (Al<=0.2, K<=0.1, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8472, #8570, #8571, #8636 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8431 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8592, #8609 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8448, #8496, #8582, #8588 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8495, #8537, #8573, #8622 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655, #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8535, #8542, #8625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8566, #8624, #8626 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8558 `Si <- (Al<=0.3, Ba<=2, Ca<=1, Mg<=0, Na<=1.1, Type<=1) [RHS<=1.5]` | #8572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8581 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8658 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8660, #8670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8679, #8680, #8712, #8824 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8688 `Si <- (Al<=0.2, Ba<=0, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8900, #8907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8696, #8861 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8698 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.4]` | #8770 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8701, #8702, #8705, #8713, #8727, #8732, #8752, #8828 | condizione ridondante × 8 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8822 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8733 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1, Na<=0.9) [RHS<=1.4]` | #8710, #8734, #8735, #8736 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8846 `Si <- (Al<=1.3, Ca<=0, K<=0, Na<=0.4) [RHS<=1.4]` | #8714, #8723, #8848, #8859, #8860 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8715 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8892 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #8728, #8749, #8753, #8852, #8853 | condizione ridondante × 5 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729, #8891 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8730, #8836, #8839, #8845 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8731 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #8827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8763, #8765, #8868 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8781, #8787, #8879 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8841 `Si <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8764, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8775 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=0.3, Na<=1) [RHS<=1.4]` | #8825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8789 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8819 `Si <- (K<=0.1, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8887 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8873 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8857 `Si <- (Al<=0.4, Ba<=0, Ca<=1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #8858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8870, #8871 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8901 `Si <- (Al<=1, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8917 `Si <- (Al<=0, ID<=15, Na<=0.3) [RHS<=1.3]` | #8976, #9015, #9016, #9019, #9264, #9269 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9040 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8932, #8934, #8998, #9039, #9049, #9056, #9058, #9090, #9091, #9102, #9145, #9177, #9213, #9214, #9254, #9293, #9321 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9020, #9104, #9105, #9113, #9114, #9115, #9153, #9165, #9170, #9202, #9208, #9316 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #8942, #8977, #8980, #8983, #8984, #8985, #9052, #9183, #9187, #9240, #9248, #9281 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8957, #8958, #8960, #8962, #8970, #8974, #9167 | condizione ridondante × 7 |
| RHS=Si, soglia 1.3 | #8959 `Si <- (Al<=0.1, Ca<=1, ID<=11, K<=0, Mg<=0.5) [RHS<=1.3]` | #8971, #8972, #9146 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9236, #9237, #9257 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8969 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966, #9097, #9228 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967, #9314 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9027 `Si <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8975, #9285, #9286 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9218 `Si <- (Al<=0.2, Ca<=0, K<=0, Na<=0.8) [RHS<=1.3]` | #8990, #8991, #8992, #8997, #8999, #9219, #9220, #9222, #9245, #9247 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #8993, #9005, #9175, #9279, #9280 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8994 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #9009, #9031, #9129, #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9000 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=1.3]` | #9010, #9180, #9186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9292 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9231 `Si <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.3]` | #9014, #9050, #9053, #9062, #9101, #9164, #9319 | condizione ridondante × 7 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124, #9276 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9024, #9073, #9191 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9029, #9192 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9033 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.1, Na<=0.8, Type<=3) [RHS<=1.3]` | #9041, #9043, #9044 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9224, #9304, #9305 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9142 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9055, #9059, #9063, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9076 `Si <- (Al<=0.2, K<=0.4, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9193, #9201, #9275 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #9077, #9267, #9291 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9078 `Si <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094, #9234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9147, #9163 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9118 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.3]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9120 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9252 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #9185 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9270, #9273, #9274 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9141 `Si <- (Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9272 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209, #9313 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9171 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9169, #9235, #9251 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174, #9189, #9200 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9227 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9243 `Si <- (Al<=1.4, Ba<=0, Ca<=1, K<=0.1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9324 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #9325, #9368, #9370, #9405, #9406, #9408, #9409, #9434, #9500, #9641 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426, #9624, #9626 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9329 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9330 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.2, Type<=3) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9333 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9334, #9696, #9747 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9403 `Si <- (Al<=1.1, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9337, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9410, #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9635 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9340 `Si <- (Al<=1, Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.2]` | #9551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9343, #9346, #9347, #9360, #9373, #9387, #9540, #9592, #9596, #9604, #9652, #9682, #9725 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621, #9628 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9397 `Si <- (Ca<=4, ID<=1, K<=0, Mg<=0.4) [RHS<=1.2]` | #9352, #9353, #9354, #9363, #9562, #9586 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9411 `Si <- (Ca<=0, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9365, #9647, #9650, #9719, #9734 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9375, #9657, #9707, #9750 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9382 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9595, #9684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9651 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #9385 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9600 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.2]` | #9390, #9601 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9395 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9448 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9400 `Si <- (Ca<=3, ID<=2, K<=0, Mg<=0.4) [RHS<=1.2]` | #9510, #9565, #9585, #9746 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9591 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9660 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9415, #9416, #9469, #9475, #9606 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9612, #9631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9522 `Si <- (Al<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=1.2]` | #9427, #9430, #9431, #9432, #9433 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9613 `Si <- (Ba<=0, ID<=15, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9441, #9675 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9443 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=1.5, Mg<=0.8, Na<=0.3) [RHS<=1.2]` | #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452, #9454 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549, #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9456, #9506 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9457, #9483, #9547, #9559, #9593, #9597, #9680, #9687, #9710, #9754 | condizione ridondante × 10 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9698 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9467 `Si <- (Al<=1.1, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9468, #9480 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9470 `Si <- (Al<=0.5, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9622 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9619 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9472, #9474 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9534, #9610, #9673, #9702 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508, #9557 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9530 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9542, #9618, #9723 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9755 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9553 `Si <- (Al<=0.7, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | #9550, #9561 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9556 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #9564, #9639 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9579 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9583, #9584 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676, #9689 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9701 `Si <- (Al<=0.7, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1.2]` | #9629 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #9859, #9862, #9868, #9928, #9945, #9946, #9950, #9952, #10080 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9784, #9792, #9964, #10002, #10028, #10029, #10081 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9884 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #10034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9793 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #9982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9940 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9935, #10016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9795, #9798, #9800, #9802, #9803, #9831, #9838, #9842, #9872, #9873, #9898, #9900, #9903, #9906, #9958, #9959, #9968, #9969, #9974, #10000, #10003, #10006, #10007, #10009, #10062, #10063, #10075, #10088, #10097, #10104 | condizione ridondante × 30 |
| RHS=Si, soglia 1.1 | #9863 `Si <- (Al<=1.1, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9796, #9808, #9869, #9931 | sbilanciata × 4 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937, #9979 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9941, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9818 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9821, #9983, #9984, #9988, #9993 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #10012, #10014, #10036, #10040 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #10015, #10043 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879, #10032 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9895 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9965, #10055, #10092 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9930 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #9902, #9989 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9955 `Si <- (Ca<=1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9910, #9927, #10010 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911, #9954 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9918 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #9980 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9924, #9981 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9948 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9951 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9966 `Si <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #9967, #10008 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10057 `Si <- (Ba<=2, Ca<=1, ID<=15, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10076, #10077 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10108 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #10135, #10136, #10206, #10208, #10266, #10366, #10367, #10373, #10374, #10378, #10381, #10382, #10385, #10386, #10392, #10435, #10492 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10370, #10375, #10389, #10437, #10439, #10565 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10198 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10194, #10249, #10250, #10251, #10257, #10275, #10305, #10347, #10403, #10422, #10461, #10467, #10468, #10469, #10496 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10567 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #10112, #10123, #10130, #10132, #10146, #10148, #10152, #10187, #10195, #10238, #10240, #10241, #10243, #10255, #10258, #10260, #10287, #10288, #10294, #10298, #10299, #10316, #10337, #10338, #10340, #10341, #10342, #10352, #10355, #10357, #10360, #10416, #10418, #10447, #10449, #10458, #10470, #10480, #10481, #10487, #10501, #10506, #10508, #10517, #10520, #10521, #10522, #10523, #10525, #10526, #10528, #10529, #10538, #10547, #10549, #10561 | condizione ridondante × 56 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10292 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10129, #10163, #10165, #10516, #10524 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10133, #10166, #10174, #10175, #10177, #10281, #10322 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10138 `Si <- (ID<=7, K<=1.5, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10268, #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10364 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #10140, #10267, #10455 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10142, #10143, #10144, #10180, #10270, #10454 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10209, #10380, #10390 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10154 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #10280 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383, #10563 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10168, #10345, #10350, #10406 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10276, #10531 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10196 `Si <- (Al<=0, Ca<=2, K<=0.1, Na<=0.2, Type<=3) [RHS<=1]` | #10431 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10234, #10327, #10329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10200 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #10201, #10246, #10293, #10326, #10331, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10207, #10211 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10204, #10348, #10358, #10361 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #10210 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=1.1) [RHS<=1]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10387 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10213 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10244 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10490 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10289 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10247 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10290 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.3) [RHS<=1]` | #10510 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10324 `Si <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10365 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #10335 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10354 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10457 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10415 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10546 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10405, #10560 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10436 `Si <- (ID<=1, Mg<=1.2, Na<=0.1) [RHS<=1]` | #10491, #10495 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10579 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #10578, #10660, #10668, #10765, #10770, #10772, #10773, #10775, #10776, #10815, #10828, #10831 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10593, #10604, #10605, #10671, #10762, #10769 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602, #10608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10875 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #10582, #10697, #10747, #10748, #10801, #10827, #10843, #10847, #10848 | condizione ridondante × 9 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10683, #10755 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592, #10726, #10777, #10872 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10589, #10607, #10620, #10621, #10663, #10675, #10689, #10693, #10694, #10728, #10732, #10778 | condizione ridondante × 12 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10597 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10591, #10598, #10610, #10763 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10599, #10741, #10752 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10595 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10606, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10611, #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10796 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10600, #10753, #10757, #10867 | sbilanciata × 4 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609, #10764, #10774 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10717, #10718, #10735 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10719 `Si <- (Al<=0.2, ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.9]` | #10652 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10782 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10657, #10711, #10794, #10806, #10812 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10659 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #10740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10698, #10699, #10829, #10832, #10837, #10838 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10830 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10767 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10687, #10725 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10723 `Si <- (Al<=0.2, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10874 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #10727 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10890 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11067 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10903, #10972, #11105 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10916, #10919, #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10917, #10918 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11085 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #10925, #10980, #10993, #11029 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944, #10988, #10989, #11022, #11024, #11030, #11031, #11081, #11209, #11211 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10945, #10952, #10953, #10956, #10968, #10971, #11066, #11069, #11073, #11074, #11075, #11076, #11077, #11079, #11080, #11082, #11083, #11084, #11087 | condizione ridondante × 19 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #10946, #10954, #11013, #11059, #11065, #11164 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11016, #11057 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #10949, #10951, #11099, #11123, #11168 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10950 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #11124 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11180 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #10970 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10990 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #11025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11000 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #11088, #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11063, #11125, #11165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11017 `Si <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11201, #11206 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11131 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11225, #11230, #11253, #11298, #11301, #11302, #11303, #11304, #11305 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11226 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11228, #11233 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11285, #11286, #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.7 | #11276 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11322, #11326, #11339, #11346, #11347, #11348, #11370, #11372, #11381, #11386 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11360 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11373 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #11374, #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11416 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #11427, #11428, #11429, #11430, #11431, #11445, #11497, #11499, #11500, #11501 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450, #11463, #11498 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11442 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #11456, #11467, #11473, #11475, #11479, #11483 | condizione ridondante × 6 |
| RHS=Si, soglia 0.5 | #11452 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #11482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11464 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #11471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #11534 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #11521, #11544, #11545, #11546, #11547, #11548, #11549, #11550, #11551, #11552, #11553, #11554 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Si, soglia 0.3 | #11569 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #11570, #11580, #11581, #11582, #11583, #11589, #11590, #11591, #11592, #11593, #11594, #11595, #11596 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #11601 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #11603 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11642, #11658 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11613 `K <- (Ca<=3, ID<=2, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #11684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11627, #11662, #11666, #11674 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11626 `K <- (Al<=0.6, Na<=0, Type<=4) [RHS<=1.5]` | #11668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11628 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Type<=2) [RHS<=1.5]` | #11629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11630 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11631 `K <- (Al<=1, Ba<=1, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11635, #11644 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11636, #11637 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11650 `K <- (Al<=1.5, Ca<=2, ID<=10, Na<=0.6) [RHS<=1.5]` | #11652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11676 `K <- (Ca<=2, Na<=0.3, Type<=1) [RHS<=1.5]` | #11660, #11671 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11665 `K <- (Al<=0.4, Ba<=0, Na<=0.1) [RHS<=1.5]` | #11667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #11849 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11693 `K <- (Al<=0.6, ID<=7, Na<=0.1) [RHS<=1.4]` | #11691, #11737, #11782, #12175 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12003, #12179 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11870, #11980 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11696, #12185 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11745, #11772, #11773, #11774, #11830, #11834, #11954, #12010, #12044, #12045, #12046, #12053, #12054, #12115, #12116 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11754, #11829, #11969, #11971, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12068 `K <- (Al<=0.6, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=1.4]` | #11700, #11701, #12090 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11702, #11732, #11760, #11826, #12029, #12048, #12065, #12117 | condizione ridondante × 8 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #11703, #12103, #12154 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12164 `K <- (Al<=0.5, Mg<=0.7, Na<=0.5, Si<=1) [RHS<=1.4]` | #11704, #11835, #12169 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11706, #11866 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #12177 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11713 `K <- (ID<=7, Si<=0) [RHS<=1.4]` | #12182 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11725, #11731, #11888, #11889, #11960, #12009, #12084, #12086, #12127, #12172 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #11727 `K <- (ID<=1, Na<=0.3) [RHS<=1.4]` | #11716 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11794 `K <- (Al<=1.2, ID<=2, Mg<=1.5, Na<=1.5) [RHS<=1.4]` | #11717, #11961, #11972, #11993, #12171, #12187 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11925, #12070, #12100, #12162 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11721 `K <- (Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1.4]` | #11758, #11919, #12022, #12088, #12110, #12135 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12076 `K <- (Al<=0.7, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #11722, #11751, #11752, #11753, #12078 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867, #11938 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #12059, #12113 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11949, #12012, #12049, #12089, #12114, #12141 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11807, #11906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11739, #11742, #11749, #11815, #11816, #11824, #11887, #12023, #12027, #12028, #12064, #12072 | condizione ridondante × 12 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12147, #12148 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12149 `K <- (Al<=1.5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #11743, #11746, #11747, #12150 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12122, #12155 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11755 `K <- (Al<=0, Ca<=2, Si<=1.5) [RHS<=1.4]` | #11820, #11943, #11985 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11756 `K <- (Al<=0.6, Ca<=3, Si<=0.1) [RHS<=1.4]` | #12019 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11895 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11855, #11940, #11944, #11951, #12081, #12158, #12160 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #12082 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11892, #12157 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12151 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12024 `K <- (Ca<=3, Na<=0.1, Si<=1, Type<=3) [RHS<=1.4]` | #11771, #12121 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11775, #12043 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11776, #11804, #12034 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11929 `K <- (Al<=1.1, Ca<=4, Fe<=0, ID<=4, Na<=0.2) [RHS<=1.4]` | #11777, #11779, #11805, #11848, #11868, #11932 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11809, #11890, #11903, #11930, #11931 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #12124, #12126, #12183 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11783, #11902, #11933, #11934, #11935, #11962 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11791 `K <- (Al<=0.9, ID<=15, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11786, #11793, #11881 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11879, #11912, #11978, #11992, #12083, #12170 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11792 `K <- (Al<=1.1, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11840, #12033, #12035 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11871 `K <- (Al<=0.7, ID<=3, Mg<=1.5) [RHS<=1.4]` | #11795 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #12073, #12129, #12130 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11987 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11869, #12000, #12123 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11872 `K <- (Al<=0.4, ID<=4, Mg<=1.4) [RHS<=1.4]` | #11801, #11873, #12001 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11810 `K <- (Al<=0.8, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913, #12176 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11814, #11833, #11894, #11896, #11947, #11974, #11976, #12077, #12167 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11821, #11822, #11886, #11941, #12060, #12079, #12091 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11823, #11958, #12031, #12166 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11846 `K <- (Ca<=2, ID<=15, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11878, #11997, #12005, #12085 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11845, #12008 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12080 `K <- (Al<=0.6, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=1.4]` | #11832, #11885, #11946, #12075 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11959, #11998, #12032 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847, #12030 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11909 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=1.4) [RHS<=1.4]` | #12125, #12133 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146, #12165 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11914 `K <- (Al<=0.4, Ca<=2, ID<=15, Si<=1.5) [RHS<=1.4]` | #11937 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11957 `K <- (Al<=1.1, Ca<=2, Na<=0) [RHS<=1.4]` | #11918, #11950, #11964, #11968, #12013, #12014, #12056 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12069 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11942 `K <- (Al<=0.6, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11952 `K <- (Al<=1.1, Ca<=0, Na<=1.1, Type<=3) [RHS<=1.4]` | #12131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11963 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3, Na<=1.2) [RHS<=1.4]` | #12036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #12186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #12132 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12006 `K <- (Al<=1.4, Ba<=1, Ca<=2, ID<=12, Si<=1.4) [RHS<=1.4]` | #12007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12025 `K <- (Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1.4]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12026 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12050 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12071 `K <- (Ba<=1, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.4]` | #12051 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12057 `K <- (Al<=0.8, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=1.4]` | #12063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12067 `K <- (Al<=1, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=1.4]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #12094, #12163 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12105 `K <- (Al<=0.5, Ca<=6, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12191 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12196, #12204 | condizione ridondante × 2 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12278 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12248, #12251 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12223, #12244, #12261, #12267, #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12221 `K <- (Al<=0.5, Mg<=1.2, Si<=0) [RHS<=1.2]` | #12222, #12250, #12266, #12274 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12228 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1.3) [RHS<=1.2]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12243, #12264, #12270 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12273 `K <- (Al<=0.8, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12240, #12257 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12254 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12370 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12280, #12346, #12380, #12381 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12384 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12299, #12392 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12454 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #12284, #12292, #12294, #12295, #12296, #12310, #12323, #12324, #12371, #12446 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12314, #12450 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12328, #12378, #12426, #12437 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12405 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #12291, #12406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12300, #12307, #12330, #12331, #12334, #12335, #12358, #12361, #12369, #12395 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #12305 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.1]` | #12301, #12306, #12374, #12393, #12410 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12333, #12336, #12338, #12391, #12394, #12397, #12434 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442, #12445 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12366, #12441 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12317 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12421, #12447, #12452 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12320 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=1.1]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12436 `K <- (Al<=0, Ca<=2, Mg<=1.5, Na<=0.5) [RHS<=1.1]` | #12327 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12337, #12367, #12377 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12342, #12344, #12407, #12408, #12409 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12348 `K <- (Al<=0.6, Ca<=3, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #12440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12423 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12360 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12375, #12414, #12415 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12376 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6) [RHS<=1.1]` | #12398, #12417 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12379 `K <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #12387, #12435 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12385 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=4) [RHS<=1.1]` | #12416 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12432 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=1.4) [RHS<=1.1]` | #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12466, #12478, #12479, #12480, #12518, #12519, #12639, #12650, #12682, #12689, #12698, #12699, #12701 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12474, #12476, #12484, #12485, #12508, #12513, #12516, #12535, #12537, #12538, #12539, #12555, #12614, #12615, #12671, #12673, #12675, #12696 | condizione ridondante × 21 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12599, #12605, #12683 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12459, #12460, #12507, #12540, #12623, #12687 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12547 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=1]` | #12461, #12655 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12715 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12495, #12510, #12657 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12551, #12552, #12563, #12616, #12637 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12509, #12548 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12664, #12665, #12667 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12659 `K <- (Ca<=0, Na<=1.4, Type<=1) [RHS<=1]` | #12477, #12660, #12661, #12670, #12674, #12705 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12500, #12632 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12562 `K <- (Ba<=0, Ca<=2, ID<=8, Type<=0) [RHS<=1]` | #12486, #12520, #12521, #12607, #12681 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12542, #12580, #12581, #12582, #12638, #12669, #12694, #12708, #12723, #12724 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12491, #12720 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12501 `K <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1]` | #12493, #12587, #12588, #12598, #12600, #12633, #12635 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12517 `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.6) [RHS<=1]` | #12532 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12522 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.3) [RHS<=1]` | #12609, #12706 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12523 `K <- (Ba<=1, Ca<=1, ID<=15, Na<=1.3) [RHS<=1]` | #12559, #12560, #12608, #12640, #12643, #12646, #12676 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12679 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663, #12668, #12691 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12526, #12624 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12528 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12545 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1]` | #12546, #12652, #12653 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12553 `K <- (Al<=0.7, Ca<=1, Na<=0.9, Si<=1.2, Type<=4) [RHS<=1]` | #12554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12565 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12697 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12561, #12641 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12592, #12601, #12602, #12603, #12613 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12575 `K <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1]` | #12693 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12647, #12648, #12649, #12680, #12709 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12593 `K <- (Al<=1.5, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.2) [RHS<=1]` | #12606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12597 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Type<=1) [RHS<=1]` | #12651, #12654, #12684 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12642 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=11, Na<=1) [RHS<=1]` | #12610, #12644, #12677 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12620, #12625, #12688 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12703, #12704, #12716 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12754, #12777, #12927, #12930, #12966, #12967, #12970 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #13001 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #12727, #12729, #12743, #12749, #12933, #12975 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12750, #12752, #12755, #12759, #12760, #12772, #12778, #12801, #12802, #12804, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12903, #12905, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #13002, #13014, #13015, #13016 | condizione ridondante × 33 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12731, #12780, #12797, #12799, #12800, #12816, #12818, #12819, #12821, #12827, #12829, #12830, #12831, #12832, #12871, #12881, #12897, #12899, #12916, #12931, #12974, #12999, #13017 | condizione ridondante × 21; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12809 `K <- (Al<=0.8, Ba<=1, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12762, #12817 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12736, #12739, #12776, #12791, #12792, #12794, #12826, #12846, #12847, #12850, #12851, #12887, #12888, #12890, #12921, #12924, #12928, #12963, #12964, #12965, #12968, #12969, #12998 | condizione ridondante × 23 |
| RHS=K, soglia 0.9 | #12925 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=14, Si<=1) [RHS<=0.9]` | #12737, #12786, #12926 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12957 `K <- (Al<=0.4, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12738, #12769, #12884, #12910, #12941 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12763 `K <- (Al<=0.5, Ca<=0, Si<=1.3) [RHS<=0.9]` | #12740, #12770, #12771, #12782, #12785, #12825, #12833, #12852, #12857, #12863, #12883, #12902, #12911, #12920, #12939, #12985, #12986, #13004 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.9 | #12853 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1) [RHS<=0.9]` | #12741, #12787, #12789, #12790, #12854, #12856, #12889, #12922, #12923, #12971 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12908 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #12748, #12751, #12904 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12765, #12766, #12773, #12774, #12775, #12886, #12912, #13005, #13008, #13009 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #12864 `K <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=0.9]` | #12756, #12758, #12907, #12953, #13000, #13019 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12810, #12836, #12849, #12944, #12955, #12977, #12992, #12995, #12996 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13012 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=0.9]` | #12761, #12764, #12779, #12869, #12987, #12989 | sbilanciata × 6 |
| RHS=K, soglia 0.9 | #12867 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12767, #12873 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12811, #12958 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12855 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12795 `K <- (Ca<=1, ID<=13, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12796, #12858, #12859, #12984 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12979 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12878, #12898, #12901, #12956, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12961 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #12807, #12808, #12838, #12839, #12841, #12943, #12982 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12842, #12994 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12822, #12935, #12937 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #13018 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12868 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12872 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #12870, #12874, #12895, #12918, #12919, #12932 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12917 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12885 `K <- (Al<=0.5, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12942 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12900 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.6) [RHS<=0.9]` | #12936, #12976 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12909 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #13006, #13010 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12938 `K <- (Ca<=0, Na<=0.8, Type<=3) [RHS<=0.9]` | #12954 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12962, #12983, #12997 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13007, #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13024, #13063, #13087, #13143, #13182, #13226, #13244, #13246, #13250, #13428, #13453, #13484, #13485, #13495, #13532 | condizione ridondante × 15 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13025, #13048, #13049, #13062, #13227, #13230, #13252, #13338, #13345, #13426 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13026, #13050, #13052, #13086, #13144, #13260 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13027 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.3) [RHS<=0.8]` | #13051 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13053, #13056, #13085, #13232, #13254, #13255, #13423, #13424, #13493, #13524 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13061 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13029, #13060, #13066, #13152, #13256, #13339, #13342, #13346, #13494, #13525, #13527, #13528, #13559 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13247 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13290, #13545 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13032, #13277 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13072, #13324 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13134, #13211, #13272 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13073, #13091, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 18 |
| RHS=K, soglia 0.8 | #13404 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #13040, #13498 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13469 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13202 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=0.5, Type<=3) [RHS<=0.8]` | #13044, #13081, #13216, #13370, #13458 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13045, #13186, #13187, #13190, #13192, #13212, #13307, #13317, #13371, #13401, #13406 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13064, #13065, #13150, #13289, #13335, #13336, #13434 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13047 `K <- (Al<=0.4, Ba<=0, ID<=14, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13098 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #13058, #13059, #13088, #13197, #13198, #13265, #13278, #13279, #13284, #13287, #13388, #13393, #13422, #13443, #13446, #13447, #13454, #13467, #13509, #13510, #13520, #13521, #13529, #13530, #13531, #13537, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13071, #13078, #13234, #13294, #13376, #13475, #13505 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13075, #13168, #13188, #13482 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13076 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=0.8]` | #13222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13082, #13097, #13139, #13387, #13471, #13517 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13171, #13295 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13275 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #13089, #13203, #13302, #13312, #13367, #13463 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13305, #13353, #13362, #13368, #13420 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13296, #13357 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13236 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13099, #13391, #13511, #13512, #13515, #13564, #13565 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13204, #13209, #13217, #13303, #13304, #13382, #13567 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13563 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13102, #13417 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13136, #13137, #13194, #13195, #13348, #13390, #13557 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13153, #13412 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13114 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #13116, #13306, #13350, #13386, #13496 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13298 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3) [RHS<=0.8]` | #13115, #13355, #13361 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13118, #13140, #13141, #13351 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13560 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13555 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13221 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13219, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13347 `K <- (Ba<=0, Ca<=2, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13126, #13310, #13384, #13421, #13461 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127, #13349, #13398 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13142, #13196, #13239, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13583 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #13145, #13148, #13157, #13163, #13437, #13488, #13489 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13147, #13452 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13438 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13311 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.9) [RHS<=0.8]` | #13165, #13207, #13297, #13309, #13369, #13457 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13507 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13173, #13541 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13174 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #13408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429, #13450 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13486 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13440 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=11, Na<=0.8) [RHS<=0.8]` | #13177, #13178, #13490, #13492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13491 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=0.8]` | #13179, #13344, #13439 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13579 `K <- (Ca<=1, ID<=15, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13334, #13427, #13435, #13487 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13200, #13243, #13257, #13285, #13337, #13425, #13483, #13582 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13220 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13208, #13460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13536 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13372 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13214, #13373 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13472 `K <- (Ca<=2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13223, #13240 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13241 `K <- (Ba<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13224, #13242 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13553 `K <- (Al<=0.5, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13228 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13248 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #13326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13253 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13258, #13259 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13282 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=1.1) [RHS<=0.8]` | #13267, #13431, #13449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13550 `K <- (Al<=0.4, Ca<=1, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13269, #13270, #13433, #13552 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13356 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13360, #13366, #13419 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13286 `K <- (Al<=0.4, Ca<=1, ID<=13, Si<=1.1) [RHS<=0.8]` | #13451 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13539 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #13288, #13538 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13321 `K <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13477, #13508 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13331, #13375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13534 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13332, #13374, #13533 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13574 `K <- (Ba<=0, ID<=4, Na<=1.4, Si<=1.4) [RHS<=0.8]` | #13340 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13354 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13385 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13377 `K <- (Al<=0.6, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13503 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13379 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #13464, #13504 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13513, #13514, #13569 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13473, #13570 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13400 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Si<=1.5, Type<=3) [RHS<=0.8]` | #13409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13418 `K <- (Ba<=0, Na<=1.1, Si<=0) [RHS<=0.8]` | #13474, #13478, #13479 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13544 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13448 `K <- (Al<=0.7, Ca<=1, ID<=3) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13568 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #13584, #13596, #13601, #13602, #13603, #13604, #13635, #13638, #13639, #13640, #13642, #13643, #13644, #13645, #13646, #13686, #13688, #13690, #13697, #13698, #13699, #13713, #13714, #13717, #13741, #13756, #13757, #13758, #13759, #13760, #13761, #13780, #13784, #13811, #13821, #13824, #13828, #13844, #13847, #13852, #13864, #13865, #13867, #13873, #13899, #13920, #13922, #13940, #13941, #13942, #13944, #13962, #13991, #13992, #14002, #14014, #14021, #14024, #14031, #14043, #14047, #14048, #14051, #14057, #14058, #14067, #14111, #14116, #14147, #14150, #14152, #14154, #14216, #14219, #14220, #14222, #14223, #14224, #14225, #14227, #14228, #14235, #14251, #14267, #14274, #14300, #14301, #14305, #14306, #14307, #14308, #14309, #14311, #14324, #14327 | condizione ridondante × 87; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #14003, #14198 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13586, #13592, #14004, #14218 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13594, #13637, #13684, #13740, #14005, #14119, #14221 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13748 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13747, #14090 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13595, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #13598, #14202 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14132 `K <- (Al<=0.7, ID<=13, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #13606, #13607 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13703, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13610 `K <- (Al<=0.5, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13611, #13725, #13731, #14059, #14269, #14283 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13839, #13886, #13943, #13947, #14041, #14139, #14243 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13749, #13752, #13753, #13770, #13772, #13939, #13972, #14112, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 22 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13619 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=3) [RHS<=0.7]` | #13910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14025 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #13620, #13782, #14153, #14298 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13692, #13718, #13789, #13790, #13889, #13901, #13921, #13950, #14079, #14188, #14256, #14302 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13949, #14007, #14077 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13678 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13623, #13634, #13654, #13945, #13951, #13975, #14230 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #13745, #14232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13767 `K <- (Al<=1, Ca<=1, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.7]` | #13625, #13632, #13977, #13982, #13983, #14052 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13830 `K <- (Al<=0.3, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.7]` | #13626 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13848 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.7]` | #13627, #13764, #13765, #13791 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #13978, #14192 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13630 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13766, #13799 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13633, #14260 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13641, #14255 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647, #14242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14317 `K <- (Ba<=0, ID<=2, Na<=1.1, Si<=1.4) [RHS<=0.7]` | #13649, #13788, #14187 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13650, #13651, #14126 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14323 `K <- (Al<=0, Si<=0) [RHS<=0.7]` | #13655, #13662, #13705, #13723, #13778, #13810, #13812, #13822, #13842, #13845, #13871, #13936, #13964, #14012, #14032, #14034, #14065, #14190 | condizione ridondante × 18 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #14174, #14203 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017, #14164 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13659, #14044, #14045, #14247 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13961, #14053, #14102, #14171, #14172, #14204, #14207, #14212, #14248, #14292, #14293 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #13832 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #13661, #13814, #13829, #13843, #13846, #13883, #13946, #14030, #14033, #14056, #14068, #14262 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #13928, #14266 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13882 `K <- (Al<=1.1, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #13880, #14040, #14237 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13976 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13674 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #13675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13676 `K <- (Al<=1.1, Ba<=0, ID<=3, Mg<=0.7) [RHS<=0.7]` | #13980 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14148, #14193 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13953, #13979 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13681 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.4) [RHS<=0.7]` | #13968, #14086, #14279, #14281 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13682 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=4, Na<=1.5) [RHS<=0.7]` | #14089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14120 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #13683, #13967, #14280 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13744, #14027, #14217 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13691 `K <- (Al<=0.5, Ca<=1, ID<=13, Na<=1.5, Si<=0.4) [RHS<=0.7]` | #13981 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14081, #14082, #14252 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146, #14253 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711, #13773 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712, #13783, #14049, #14076 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13715 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13786, #13887 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13797, #13896, #14006 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13800, #13801, #13893, #13984, #13985, #13986 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13798, #13894 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13804, #13891, #14127, #14129 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #13732, #13877, #14114, #14166, #14236 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14113 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #13769, #13841, #13905, #14069, #14158, #14169 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13735, #13874, #14028, #14063, #14064, #14282, #14287, #14296 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #14072, #14097 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13755 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=0.7]` | #14124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13781 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #13763, #13851, #13897, #13903, #13923, #14026, #14110, #14151, #14186, #14249, #14258, #14299, #14303 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13768 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #14101 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13879 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #13774, #13912, #14099 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13775, #13866, #13881, #13884, #13913, #14273, #14290, #14314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13785 `K <- (Ba<=0, ID<=4, Mg<=0.7, Na<=1.5, Si<=1.4) [RHS<=0.7]` | #13854, #13902 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #14229 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13888 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13793, #13794, #13795, #13796, #14078, #14195 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14074, #14085, #14087, #14088, #14122, #14125 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13816 `K <- (Ba<=0, ID<=2, Si<=1.4, Type<=0) [RHS<=0.7]` | #14123 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13820 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=1.5) [RHS<=0.7]` | #14259, #14297 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #14084 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #13995, #14080, #14254, #14261 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #13925, #13930, #14009, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13862, #13878, #13908, #13916, #14115 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14149 `K <- (Al<=1, Ba<=0, Ca<=2, ID<=6, Type<=0) [RHS<=0.7]` | #13855, #13898, #13973 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #14143 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13857 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #13859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14170 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #13904, #14179, #14244 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14177 `K <- (Al<=1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13907, #14155, #14165 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14205 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13909, #14036, #14159, #14163, #14183 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #13914, #13934, #13935, #13966, #14013, #14066, #14096, #14138, #14271, #14278, #14291 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13929 `K <- (Al<=1.1, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14011 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #13931, #14265 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13932, #13960, #14019, #14023, #14118, #14275 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13933, #14022, #14276 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13955 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.5, Si<=0.8) [RHS<=0.7]` | #13957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13974 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14286 `K <- (Al<=0.6, Ba<=2, Ca<=1, Si<=0.1) [RHS<=0.7]` | #13989, #14270 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14018, #14061, #14062, #14313 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14162 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #14035, #14161, #14173, #14211, #14213 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #14241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #14042, #14294, #14295 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14094 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #14109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14105 `K <- (Ba<=0, Na<=0, Si<=1.5, Type<=0) [RHS<=0.7]` | #14142, #14316, #14320 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #14121 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #14130 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14215 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14136, #14167, #14176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #14137, #14160, #14206 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #14145 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14180 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.3) [RHS<=0.7]` | #14214 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14185 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.3, Na<=1.1) [RHS<=0.7]` | #14189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14329, #14373, #14454, #14458, #14624, #14695, #14698, #14777, #15033 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14955, #14956, #15193 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15372 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14485, #14578, #14583, #14981, #15165, #15207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #14614, #15369 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449, #14613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14381, #14487, #14492, #14493, #14494, #14499, #14504, #14520, #14536, #14537, #14543, #14547, #14561, #14562, #14563, #14566, #14567, #14568, #14621, #14627, #14631, #14725, #14732, #14741, #14742, #14782, #14793, #14797, #14800, #14801, #14802, #14803, #14806, #14807, #14815, #14892, #14901, #14902, #15063, #15064, #15066, #15067, #15068, #15069, #15070, #15077, #15092, #15093, #15099, #15140, #15141, #15142, #15144, #15149, #15151, #15153, #15154, #15223, #15226, #15234, #15236, #15238, #15240, #15253, #15264, #15265, #15266, #15269, #15283, #15285, #15288, #15289, #15290, #15329, #15330, #15344, #15350, #15358 | condizione ridondante × 69; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.6 | #14507 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #14337, #14344, #14387, #14438, #14461, #14470, #14471, #14484, #14486, #14491, #14530, #14533, #14573, #14592, #14615, #14616, #14617, #14618, #14905, #14907, #14914, #14915, #14924, #14926, #15026, #15050, #15051, #15052, #15080, #15097, #15336, #15345, #15351, #15360, #15361, #15362, #15373 | condizione ridondante × 37 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14554, #14623, #14625, #14726, #14798, #15333 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15357, #15359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14921, #14987 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14343 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15335 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14371 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5) [RHS<=0.6]` | #14345, #14450, #14451, #14560, #14620, #14692, #14980, #15034, #15053, #15256, #15257, #15323, #15342 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #15209 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9, Type<=0) [RHS<=0.6]` | #14346, #14510, #14538, #14719, #15133, #15137, #15183, #15191, #15211 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14558 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #14347, #14509, #14515, #14714, #14715, #15087, #15134, #15135, #15136, #15182, #15190, #15210 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15032 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #14348, #14421, #14423, #14424, #14428, #14431, #14432, #14435, #14443, #14444, #14445, #14489, #14490, #14519, #14524, #14525, #14526, #14557, #14580, #14610, #14611, #14668, #14674, #14713, #14911, #14912, #14919, #14920, #14999, #15042, #15048, #15055, #15231, #15242, #15243, #15251, #15254, #15258, #15270, #15271, #15279, #15379, #15380, #15382, #15384 | condizione ridondante × 45 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14867 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14350, #14356, #14645, #14877, #15001, #15371 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14352 `K <- (Al<=0.2, ID<=8, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14353, #14369 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14354, #15124 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14646, #15123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14414, #14481, #14599, #14647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14836 `K <- (Ba<=1, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #15003 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14360, #14388, #14455, #14518, #14686, #14693, #14712, #14776, #14849, #14856, #14860, #14862, #14866, #14917, #14977, #14979, #14988, #14990, #15095, #15098, #15118, #15131, #15252, #15299, #15376 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #14881 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14361 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14831 `K <- (Ba<=1, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14362, #15000 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14482, #14653 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14365 `K <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14366 `K <- (Al<=0.5, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14673, #14840, #14843, #15172 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14417, #15208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15041 `K <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14375, #14459, #14462, #14691, #14931, #15035, #15164, #15199, #15200, #15331 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14633 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14378, #14701, #14702, #15076, #15163, #15339 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14379, #14389, #14521, #15030, #15108, #15224 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14380, #14402, #14667, #14826, #15175, #15180, #15206, #15248, #15287 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14425, #14464, #14523, #14581, #15107, #15244, #15272 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14392, #14463 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14386, #14679, #14996, #15171 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14994 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14390, #14413, #14760, #14817, #14819, #14992, #15047 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14768, #14839, #15007 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14393 `K <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14411 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15225 `K <- (Al<=1, Ba<=0, Ca<=1, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #15295 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14993 `K <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #14395, #14416, #14579, #14600, #14758, #14767, #14769, #14818 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14396 `K <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14761 `K <- (Al<=0.7, Ca<=1, ID<=6, Mg<=0.3, Si<=1.5) [RHS<=0.6]` | #14397, #14765, #15293 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14398, #14437, #14582, #14587, #14589 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14399, #14763, #14825, #15016, #15017, #15294 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14400, #14638, #14764, #14822, #14823, #14995, #15019, #15028, #15116, #15119, #15169, #15178, #15246, #15291 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15247 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14401, #14814 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15009 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Na<=0.8) [RHS<=0.6]` | #14404, #14596, #14757, #14816, #14847, #14991, #15010, #15012, #15021, #15044 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14405, #14848, #15045 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14406 `K <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14598, #15046 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14410 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14407, #14408, #14409 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14641 `K <- (Al<=0.5, Ca<=1, ID<=5, Na<=1.5, Si<=0.4) [RHS<=0.6]` | #14412 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14415, #14771, #14846, #15013 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14717 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14426 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14429, #14591, #14675, #14820, #14835, #15008, #15105, #15109, #15126, #15167 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14427, #14766, #14821, #15106, #15229, #15232, #15245 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14436, #14590, #14671, #14682, #15280 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14593, #14676, #14680, #14705, #14706, #15110 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14885, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #14439, #14440 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #15084, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14469 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #14446, #14468, #15365 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15081 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14478 `K <- (Al<=1.4, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #14448, #14594, #15177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14528 `K <- (Al<=0, Ca<=1, Si<=0) [RHS<=0.6]` | #14452, #14529, #14572, #14619, #14880, #14882, #14910, #14913, #14922, #14978, #14982, #14989, #15059, #15113, #15128, #15148, #15156, #15168, #15179, #15262, #15263, #15327 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15159 `K <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=0.6]` | #14466, #14894 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #15368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14864, #14879 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14505, #14893, #14950, #14984, #15212, #15310 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14953, #15037 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14498, #14809, #14944, #14951, #14983, #14985, #14986, #15307, #15308, #15309 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14787, #15155 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14501 `K <- (Ca<=2, Mg<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14976, #15343 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #15220 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #14970 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15296 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #14508, #14928, #15094 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14735, #14738, #14743, #14755, #15184, #15185 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14512, #14606, #15090, #15302 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14513, #15083, #15181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14604 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14516, #14929 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14550 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #14517, #14607, #14736, #14943, #14947, #15038, #15039, #15101, #15186, #15189, #15213 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14527 `K <- (Al<=0.3, Ca<=0, Si<=0) [RHS<=0.6]` | #14612, #14884, #14886, #14896, #14932, #15079, #15096, #15201, #15337, #15346, #15355 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14559, #14711, #15049, #15054, #15273, #15277 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #15060 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14544, #14555, #14791, #14795, #15143, #15147, #15150, #15188, #15233, #15235, #15237, #15239, #15241, #15281, #15284, #15286 | condizione ridondante × 16 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14786, #14788, #14890, #15216, #15219 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14546, #14551, #14570, #14663, #15217 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #14754, #15198 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14794 `K <- (Ba<=1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14728 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14749, #14779 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14916 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #14565, #14774, #15102 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14830, #14832, #14833, #14834 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14601 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14603, #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160, #15161, #15378, #15385 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14605, #14939, #14971 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14730 `K <- (Al<=0.1, Na<=0.1, Si<=0.6, Type<=3) [RHS<=0.6]` | #14630, #15349 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14635 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #15145, #15146 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14824, #14997, #15020, #15025, #15120, #15170, #15292 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14828 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14640, #14689, #14998, #15014, #15015, #15121 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14648 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14643, #15125 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15364 `K <- (Ba<=0, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869, #14875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14659 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #15311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14665, #15320 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14709 `K <- (Ca<=2, ID<=15, Si<=0) [RHS<=0.6]` | #14672, #14678, #14690, #14694, #14775, #14790, #14796, #14852, #14853, #14855, #14857, #14861, #14865, #14871, #14887, #15078 | condizione ridondante × 16 |
| RHS=K, soglia 0.6 | #15363 `K <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14683, #14684, #15375 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14710 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #14685, #14844, #14854, #15174 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #15176 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14780, #14959, #15192 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15139 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #14704 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #15086 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14720, #14941, #14949, #15089, #15259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14729 `K <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=4) [RHS<=0.6]` | #15202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14731, #14968, #15322 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15088 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Si<=1, Type<=3) [RHS<=0.6]` | #14737, #15187 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744, #15074 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14783 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #14745, #14960 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14781 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14746, #14957, #14961 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14747, #14778, #15194, #15214, #15218 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14748 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=5) [RHS<=0.6]` | #15195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15072 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15085 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Si<=0.1, Type<=3) [RHS<=0.6]` | #14751 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14753, #14967, #15196, #15197, #15319 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15103 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #14756, #14799, #14859, #14863, #15058, #15082, #15111, #15112, #15114, #15115, #15127, #15132, #15138, #15205, #15230 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14762, #14851, #15227, #15228 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14927, #15297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #15305, #15306 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15005, #15006 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14842, #14889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14873 `K <- (Al<=0.2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15267 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #14918, #15011, #15018, #15023, #15117 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15300 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14933, #14937, #15304 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14936 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #14938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14946 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14966, #15315, #15316, #15318 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #15040, #15325 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #15326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15347 `K <- (Al<=0.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15388, #15453, #15621, #15647, #15648 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15391 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #15389, #15455, #15491, #15510, #15638, #15657 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15658 `K <- (Al<=0.1, ID<=8, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #15392, #15503, #15526, #15530, #15595 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15394, #15429, #15522, #15599, #15615, #15637, #15654 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15399 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #15395, #15400, #15405, #15407, #15409, #15411, #15413, #15423, #15436, #15445, #15452, #15456, #15461, #15469, #15470, #15472, #15476, #15481, #15487, #15498, #15502, #15506, #15513, #15523, #15527, #15540, #15548, #15555, #15557, #15564, #15575, #15590, #15620, #15623, #15626, #15627, #15628, #15631, #15646, #15651, #15652, #15655, #15659, #15660, #15661, #15662 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15656 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15396, #15428, #15434, #15528, #15591, #15600, #15612 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15622, #15630, #15649 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15406, #15408, #15410, #15412, #15419, #15432, #15444, #15451, #15467, #15475, #15477, #15480, #15482, #15493, #15515, #15516, #15534, #15551, #15556, #15563, #15565, #15576, #15577, #15579, #15587, #15593, #15596, #15601, #15607, #15609, #15616, #15617, #15636 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15464, #15478, #15558, #15580, #15588, #15604, #15605, #15608, #15633, #15634 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15479 `K <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0.5]` | #15403, #15490, #15500, #15504, #15511, #15514, #15524, #15535, #15541, #15549, #15559, #15571, #15586, #15594, #15639, #15640, #15641, #15642, #15643, #15644, #15645, #15667, #15668, #15669 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15447 `K <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15404, #15416, #15417, #15418, #15421, #15424, #15426, #15427, #15437, #15438, #15449, #15450, #15460, #15465, #15466, #15468, #15483, #15484, #15485, #15496, #15507, #15508, #15509, #15517, #15518, #15519, #15529, #15542, #15543, #15546, #15550, #15561, #15562, #15567, #15568, #15572, #15573, #15574, #15582, #15583, #15584, #15585, #15589, #15597, #15598, #15610, #15613, #15614, #15665, #15666 | condizione ridondante × 45; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15443, #15499, #15520, #15537, #15538 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15433, #15495, #15611 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422, #15431, #15560, #15581 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15446 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #15425, #15459, #15471, #15473, #15494, #15501, #15505, #15512, #15521, #15525, #15536, #15544, #15553, #15554, #15566, #15578, #15592 | condizione ridondante × 17 |
| RHS=K, soglia 0.5 | #15448 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #15430, #15462, #15474, #15570 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15569 `K <- (Al<=0.1, Ba<=0, ID<=1) [RHS<=0.5]` | #15439, #15440, #15458, #15492 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #15488 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15441, #15442, #15489, #15497 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15618, #15625, #15629, #15653 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15664 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #15606, #15632 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15673 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #15674, #15676, #15677, #15679, #15683, #15684, #15688, #15689, #15695, #15696, #15697, #15698, #15699, #15700, #15703, #15704, #15705, #15706, #15718, #15719, #15720, #15721, #15726, #15731, #15736, #15737, #15738, #15746, #15747, #15755, #15756, #15758, #15759, #15762, #15773, #15774, #15780, #15781, #15784, #15785, #15786, #15787, #15788, #15790, #15804, #15807, #15808, #15812, #15813, #15814, #15817, #15818, #15820, #15821, #15822, #15831, #15832, #15833, #15846, #15849, #15850, #15852, #15853, #15856, #15858, #15859, #15860, #15861, #15862, #15863, #15864, #15865, #15866, #15874, #15877, #15878, #15880, #15881 | condizione ridondante × 73; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #15752 `K <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.4]` | #15675, #15680, #15681, #15685, #15710, #15712, #15714, #15722, #15724, #15735, #15741, #15743, #15748, #15750, #15754, #15761, #15767, #15770, #15772, #15776, #15778, #15782, #15794, #15796, #15798, #15801, #15803, #15816, #15819, #15823, #15824, #15825, #15826, #15827, #15828, #15829, #15830, #15834, #15835, #15836, #15837, #15838, #15839, #15840, #15841, #15843, #15845, #15867, #15868, #15869, #15870, #15871, #15873, #15875, #15876, #15883 | condizione ridondante × 55; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15707, #15711, #15713, #15715, #15723, #15739, #15742, #15744, #15749, #15751, #15753, #15765, #15768, #15771, #15775, #15777, #15779, #15792, #15795, #15797, #15799, #15802, #15805, #15806, #15809, #15810, #15811 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.4 | #15692 `K <- (Ca<=0, ID<=15, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15686, #15708, #15717, #15728, #15732, #15745, #15760, #15766, #15793, #15842, #15857, #15885 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15687 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15882 `K <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.4]` | #15690, #15691, #15693, #15694, #15701, #15702, #15709, #15716, #15725, #15727, #15729, #15730, #15733, #15734, #15757, #15763, #15764, #15769, #15800, #15815, #15844, #15884, #15886 | condizione ridondante × 23 |
| RHS=K, soglia 0.4 | #15740 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #15847, #15851, #15854 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15848 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #15789, #15791 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15855 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15872 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #16006 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #15887, #15925, #15946, #15960, #16034 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #15904 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #15889, #15890, #15892, #15896, #15901, #15902, #15903, #15910, #15912, #15913, #15919, #15922, #15926, #15930, #15933, #15935, #15938, #15939, #15940, #15942, #15943, #15944, #15945, #15948, #15951, #15954, #15957, #15962, #15965, #15969, #15972, #15974, #15976, #15978, #15984, #15987, #15999, #16000, #16012, #16013, #16014, #16021, #16033, #16035 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #15964 `K <- (Al<=0, Ca<=0, Na<=0.4, Si<=0) [RHS<=0.3]` | #15891, #15905, #15911, #15917, #15918, #15924, #15927, #15931, #15936, #15941, #15950, #15953, #15956, #15961, #15968, #15971, #15973, #15975, #15977, #15983, #15988, #15989, #15990, #15991, #15992, #15993, #15996, #15998, #16002, #16004, #16010, #16015, #16023, #16024, #16025, #16027, #16028, #16029, #16030, #16038 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15894, #15895, #15929, #15986 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #15908 `K <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.1) [RHS<=0.3]` | #15897, #15921, #15967, #16018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15906 `K <- (Ca<=0, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.3]` | #15898, #15907, #15915, #15932, #15947, #15980, #15981, #15982, #16008, #16019 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #15934 `K <- (Ca<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15899, #15900, #15914, #15920, #15928, #15937, #15949, #15952, #15955, #15959, #15963, #15966, #15970, #15979, #15985, #15994, #15995, #15997, #16001, #16003, #16005, #16011, #16017, #16032 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.3 | #16036 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #15909, #15916, #15923 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16016 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #16007, #16009, #16026, #16037 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #16039 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #16061, #16144, #16149, #16150, #16152, #16270, #16278 | condizione ridondante × 7 |
| RHS=K, soglia 0.2 | #16040 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #16041, #16042, #16043, #16044, #16045, #16046, #16047, #16048, #16050, #16052, #16054, #16055, #16056, #16057, #16059, #16062, #16063, #16064, #16065, #16066, #16067, #16068, #16069, #16070, #16071, #16076, #16080, #16081, #16083, #16085, #16086, #16088, #16090, #16092, #16094, #16097, #16100, #16101, #16103, #16104, #16105, #16106, #16108, #16110, #16112, #16116, #16117, #16120, #16124, #16126, #16128, #16130, #16132, #16134, #16135, #16140, #16143, #16145, #16146, #16147, #16148, #16154, #16156, #16158, #16160, #16162, #16164, #16166, #16168, #16170, #16172, #16174, #16176, #16178, #16180, #16182, #16184, #16186, #16188, #16190, #16192, #16194, #16196, #16198, #16199, #16202, #16204, #16206, #16209, #16211, #16213, #16215, #16217, #16219, #16221, #16222, #16224, #16225, #16226, #16227, #16228, #16229, #16231, #16232, #16233, #16234, #16235, #16237, #16239, #16240, #16241, #16243, #16244, #16246, #16247, #16250, #16254, #16258, #16260, #16261, #16262, #16263, #16264, #16266, #16267, #16268, #16269, #16271, #16273, #16274, #16275, #16276, #16277, #16280, #16282, #16284, #16286 | condizione ridondante × 130; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #16072 `K <- (Ca<=0, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16051, #16058, #16060, #16073, #16075, #16096, #16109, #16119, #16122, #16151, #16201, #16236, #16252 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #16074 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0) [RHS<=0.2]` | #16053, #16077, #16087, #16089, #16091, #16093, #16095, #16099, #16107, #16111, #16114, #16118, #16121, #16125, #16127, #16129, #16131, #16133, #16136, #16141, #16153, #16155, #16157, #16159, #16161, #16165, #16167, #16169, #16171, #16173, #16175, #16177, #16179, #16181, #16183, #16185, #16187, #16189, #16191, #16193, #16195, #16197, #16200, #16203, #16205, #16208, #16210, #16212, #16214, #16216, #16218, #16220, #16223, #16238, #16245, #16249, #16253, #16259, #16265, #16272, #16279, #16281, #16283, #16285 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=K, soglia 0.2 | #16098 `K <- (Ca<=2, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #16078, #16079, #16082, #16084, #16102, #16113, #16115, #16123, #16137, #16138, #16139, #16142, #16163, #16207, #16242 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #16290 `K <- (Ca<=0, ID<=8, Na<=0) [RHS<=0.2]` | #16230, #16248, #16251, #16255, #16256, #16257, #16287, #16288, #16289, #16291, #16292, #16293 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #16294 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #16296, #16297, #16298, #16299, #16300, #16301, #16302, #16303, #16304, #16305, #16306, #16307, #16308, #16309, #16310, #16311, #16312, #16313, #16314, #16315, #16316, #16318, #16321, #16322, #16323, #16324, #16325, #16326, #16327, #16328, #16329, #16330, #16331, #16332, #16333, #16334, #16335, #16336, #16337, #16338, #16339, #16340, #16341, #16342, #16343, #16344, #16345, #16346, #16347, #16348, #16349, #16350, #16351, #16352, #16353, #16354, #16356, #16357, #16358, #16359, #16360, #16361, #16362, #16363, #16364, #16365, #16366, #16367, #16368, #16369, #16370, #16371, #16372, #16373, #16374, #16375, #16376, #16377, #16378, #16379, #16380, #16381, #16382, #16383, #16384, #16385, #16386, #16387, #16388, #16389, #16390, #16391, #16392, #16393, #16394, #16395, #16396, #16397, #16398, #16399, #16400, #16401, #16402, #16403, #16404, #16405, #16406, #16407, #16408, #16409, #16410, #16411, #16412, #16413, #16415, #16417 | condizione ridondante × 112; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #16320 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #16317, #16416, #16418, #16419, #16420, #16421 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #16319 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #16355, #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #16422 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #16424, #16425, #16426, #16427, #16428, #16429, #16430, #16431, #16432, #16433, #16435, #16436, #16437, #16438, #16439, #16441, #16443, #16444, #16445, #16446, #16448, #16450, #16451, #16452, #16453, #16455, #16456, #16457, #16460, #16463, #16464, #16465, #16466, #16467, #16468, #16469, #16470, #16471, #16472, #16474 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #16423 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #16454, #16458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #16447 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #16434, #16440, #16442, #16449, #16459, #16461, #16462, #16473, #16476, #16477, #16478 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #16484 `Ca <- (Type<=15) [RHS<=11]` | #16479, #16480, #16481, #16482, #16483 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16490 `Ca <- (Type<=4) [RHS<=10]` | #16485, #16489 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502, #16504, #16506 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16496, #16497, #16498, #16499, #16501, #16503, #16505, #16507 | condizione ridondante × 10 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16519, #16520, #16524, #16525, #16533 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16512, #16513, #16515, #16528, #16535 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16514, #16516, #16521, #16527, #16530, #16531 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16539, #16540, #16558, #16559, #16594, #16597 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16561, #16573, #16602, #16611 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16584, #16586, #16608, #16614, #16628 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16547, #16589 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16577 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16551, #16554, #16557, #16574, #16600, #16601 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16572, #16578, #16603, #16612 | condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16564 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #16596, #16598 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16565, #16587, #16617, #16625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16618, #16620 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16581 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #16606, #16607 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16683 `Ca <- (Al<=0.1, Si<=1.1, Type<=4) [RHS<=6]` | #16630, #16756 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16674, #16751, #16752, #16754, #16808 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16669, #16686, #16760, #16765 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16638, #16670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16684, #16699, #16733, #16766, #16793 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640, #16757 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16678, #16716, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16710, #16729, #16730, #16784 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16653, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16780, #16782, #16788 | condizione ridondante × 14 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16655 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #16680, #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656, #16663, #16777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16657, #16658, #16661, #16723, #16738, #16739, #16741 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16736, #16742, #16763, #16774 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662, #16737, #16747 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16664, #16675, #16735, #16740 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16667, #16767, #16768, #16775, #16799, #16800 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16672, #16677, #16693, #16709, #16711, #16712, #16786 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16749 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.1, Type<=0) [RHS<=6]` | #16673, #16748 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16676, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16694, #16714, #16746, #16776, #16811 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16794 `Ca <- (Al<=0.7, K<=0.3, Si<=1.5, Type<=0) [RHS<=6]` | #16745, #16796 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16764 `Ca <- (Al<=1.1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16750, #16789 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753, #16781 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16815 `Ca <- (Al<=0.5, ID<=13, Na<=0) [RHS<=5]` | #16816, #17114, #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16817, #16959, #16960, #17115 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17116, #17192 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17072 `Ca <- (K<=0.4, Na<=0) [RHS<=5]` | #16825, #16863, #17045, #17147, #17184 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16846 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #16826, #16827, #16933, #17004, #17006, #17007, #17020, #17065, #17081 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #17061, #17148 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #16830, #16831, #16853, #16917, #16932, #16943, #16992, #17019, #17076, #17079, #17137 | condizione ridondante × 12 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16842, #16871, #16872, #16883, #16884, #16901, #16905, #16907, #16908, #16910, #16911, #16955, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17075, #17092, #17094, #17098, #17107, #17143, #17160, #17168, #17175, #17197, #17198, #17199 | condizione ridondante × 34; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16869, #16870, #16886, #16906, #16909, #16924, #16925, #17106, #17109, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17031, #17154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16898, #16997, #17125, #17159 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16847 `Ca <- (Al<=0.2, Ba<=0, Si<=0) [RHS<=5]` | #17003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16848, #16973, #16978 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16851, #16856, #17131, #17178 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16850, #16975 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #16852, #16874, #16877, #16974, #16976, #16977, #16981, #17132 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127, #17179 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17100, #17129, #17172 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16971 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #16967, #16969, #16970, #17049, #17052 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17046 `Ca <- (K<=0.5, Na<=1.5, Si<=0, Type<=0) [RHS<=5]` | #16893 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17071, #17088, #17171, #17173 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16930, #16946, #16994, #17078, #17156 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16902 `Ca <- (Al<=1.5, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #17121, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16998 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16903, #16947 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16939 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #16912, #17024, #17034, #17133 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #16913, #17021, #17029, #17134 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #16914, #17135 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17136 `Ca <- (Al<=0.3, Ba<=0, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17018 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16918 `Ca <- (Al<=0.8, Na<=1.5, Si<=0, Type<=0) [RHS<=5]` | #16922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17030, #17140 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #16926, #16954, #17093, #17105, #17144, #17146, #17165, #17169, #17176 | sbilanciata × 9 |
| RHS=Ca, soglia 5 | #16927 `Ca <- (Al<=1.5, ID<=10, Mg<=1.5) [RHS<=5]` | #16958, #17099, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16929, #17033, #17141, #17142 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #17023, #17032, #17037, #17038 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17080 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17027, #17035, #17036, #17039, #17042, #17120 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16945 `Ca <- (K<=0.3, Na<=0.4, Si<=1.4) [RHS<=5]` | #16944, #17070, #17157 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145, #17167 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #16950, #17102 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055, #17117 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17118, #17193 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17086 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043, #17151 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044, #17139 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17158 `Ca <- (Mg<=0, Na<=0.6, Si<=1.2) [RHS<=5]` | #17067, #17108 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17442 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0) [RHS<=4]` | #17206, #17220, #17364, #17499, #17577 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17370, #17429, #17533 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17365, #17431, #17535, #17607 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17213 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17448, #17457, #17460, #17558, #17565, #17617, #17619, #17621, #17649, #17667 | condizione ridondante × 15 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17284, #17332, #17356, #17512, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471, #17548 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17477 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.2) [RHS<=4]` | #17221, #17287, #17349, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17594 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #17222 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224, #17515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17269 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17226, #17401 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17228 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17626 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=1) [RHS<=4]` | #17230, #17259, #17317, #17394, #17520 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396, #17503 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236, #17239, #17240, #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400, #17658 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17237, #17270, #17272, #17402, #17584, #17585 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17371, #17475, #17478, #17480, #17486, #17534, #17591 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17245 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17246, #17248, #17276, #17278, #17280, #17283, #17335, #17342, #17445, #17447, #17450, #17459, #17461, #17464, #17467, #17468, #17501, #17529, #17531, #17564, #17638, #17666, #17671 | condizione ridondante × 17; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17250, #17456, #17466, #17532 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17251 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #17595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17321, #17322, #17324, #17325, #17326, #17330, #17338, #17443, #17444, #17446, #17451, #17469, #17510, #17530, #17543, #17544, #17545, #17555, #17556, #17561, #17563, #17598, #17601, #17611, #17615, #17636, #17637, #17669, #17672 | condizione ridondante × 18; sbilanciata × 14 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253, #17465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17376, #17387, #17388, #17416, #17549, #17562, #17603, #17644, #17653 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17256, #17279, #17420, #17472, #17473 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17337 `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | #17258, #17358, #17360, #17362, #17470, #17654, #17668 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17550 `Ca <- (K<=1.3, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #17281, #17511, #17551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17484 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17306, #17347, #17487 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17350 `Ca <- (Al<=0.3, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17291, #17305 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17300, #17500 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17309, #17656 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315, #17675 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17357, #17449, #17458, #17527, #17528, #17652 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17580 `Ca <- (ID<=14, K<=0.2, Na<=1.1, Si<=1.5) [RHS<=4]` | #17329, #17579, #17581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17604 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #17340, #17375, #17379, #17383, #17391, #17546, #17640 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17341, #17361, #17380, #17382, #17462, #17553, #17605, #17641, #17642, #17646, #17655, #17670 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613, #17674 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17479, #17481, #17483 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386, #17497 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17435 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #17393 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17540 `Ca <- (Al<=0, ID<=14, Si<=1.1) [RHS<=4]` | #17409, #17628 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17413, #17541, #17665 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17664 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #17411, #17663 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17542 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #17412 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17623 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17418, #17622, #17639 | sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17425, #17474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17590 `Ca <- (ID<=15, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=4]` | #17657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #17996, #17999, #18397 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #17758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18724 `Ca <- (Al<=0, ID<=15, Si<=1) [RHS<=3]` | #17680, #18000, #18398, #18634, #18639, #19011, #19014 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681, #18632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17682, #19009 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17769, #17770, #17771, #17776, #17777, #17959, #17995, #18293, #18298, #18302, #18304, #18473, #18512, #19032, #19104, #19111, #19112 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17685, #17712, #17713, #17773, #17774, #17775, #17986, #17990, #17994, #18286, #18292, #18299, #18495, #18762, #18861, #18863, #18957 | condizione ridondante × 17 |
| RHS=Ca, soglia 3 | #18506 `Ca <- (ID<=15, K<=1.5, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17686, #17980, #17981, #17984, #18300, #18303, #18508, #18511, #18713, #18860, #18864 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18753 `Ca <- (ID<=1, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17687, #17963, #18490 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #17699, #18210, #18334, #18338, #18773, #18793 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #17783, #17788, #18012, #18028, #18029, #18078, #18213, #18241, #18242, #18244, #18316, #18329, #18336, #18514, #18687, #18938, #18939, #18942, #18948, #18977, #19042, #19116, #19122, #19123 | condizione ridondante × 29 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18079, #18120, #18121, #18122, #18269, #18348, #18353, #18415, #18455, #18558, #18730, #18845, #18935, #18943, #18992, #18996, #19086, #19087, #19088 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #18688, #19080 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17696, #17697, #17701, #17830, #17932, #17942, #17943, #18115, #18209, #18216, #18276, #18344, #18346, #18410, #18424, #18425, #18432, #18546, #18547, #18559, #18560, #18742, #18780, #18790 | condizione ridondante × 16; sbilanciata × 8 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17698, #17700, #17955, #18270, #18271, #18272, #18337, #18550, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18944, #18945, #18950, #18994, #19052, #19053, #19054, #19082 | condizione ridondante × 24 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18406, #18417, #18567 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #18301, #18307, #18308, #18309, #18493, #18585, #18588, #18592, #18716 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17707 `Ca <- (Ba<=0, ID<=13, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18591, #18650 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17709 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17857, #17858, #17998, #18003, #18483, #18664, #18667, #18721, #18872, #18886, #19007, #19022, #19099, #19107 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18295, #18296, #18491, #18502, #18589, #18701, #18702, #18704, #18858 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #18607, #18997 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #18138, #18166, #18180, #18835, #18998 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #17794, #18980, #18991 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #18077, #18173, #18184, #18983, #18989, #18990 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17779 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #17720, #18228, #18356, #18573 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18229 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #17723, #18659 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18660 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #17724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #17725, #18161, #18163 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17726, #17835, #18002, #18666, #19021 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17727, #17728, #18162, #18364, #19095 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17729, #17732, #17733, #17838, #17839, #17840, #18368, #18390, #19024 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17730 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #17731, #18005, #18669, #19023, #19026, #19028 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18006, #18484, #18670, #19098 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #17753, #17849, #17850, #17851, #17853, #18373, #18383, #18384, #18880, #19100, #19101 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #17738, #18374, #18671, #19029 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #17739 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19019 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=0.7) [RHS<=3]` | #17740, #17846, #18001, #18377, #18665 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #18849 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17852, #17854, #17855, #17856, #18155, #18284, #18311, #18371, #18372, #18385, #18386, #18387, #18388, #18389, #18728, #18871, #18881 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #17752, #18399, #19109 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18313, #18370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18488 `Ca <- (ID<=3, K<=1.5, Si<=0.3) [RHS<=3]` | #17756, #17792, #18263, #18889, #19102 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #17974, #19033, #19113 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17901, #18243 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17766, #17768, #17880, #17893, #17908, #17909, #18598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17764 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #18234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17772, #18291, #18703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18239 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17784, #17789, #18577, #19124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786, #18518 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18521 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #17787, #18515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18479 `Ca <- (ID<=4, K<=1.5, Si<=0.2) [RHS<=3]` | #17791, #18262 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #17795, #17958, #18074, #18118, #18182, #18459, #19118, #19128, #19131 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17796, #17834, #17939, #18026, #18049, #18089, #18090, #18108, #18170, #18430, #18431, #18457, #18458, #18623, #18624, #18678, #18683, #18684, #18910, #19037, #19038, #19121 | condizione ridondante × 19; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18040 `Ca <- (Al<=1.3, K<=0.9, Mg<=1.1, Na<=1, Si<=0.9) [RHS<=3]` | #17797, #17798, #17806, #17807, #18032, #18044, #18064, #18147, #18151, #18183, #18187, #18682, #18893, #18895 | sbilanciata × 10; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17929, #18031, #18113, #18114, #18819 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062, #18412 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17952 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=1.4, Si<=1.5) [RHS<=3]` | #17802, #17803, #17824, #18192, #18194, #18549, #18557, #18566, #18900, #18961 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #17804, #17810, #17937, #17940, #18021, #18030, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18153, #18436, #18810, #18812, #18840, #18928 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #18517, #19040 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17808, #17818, #17819, #17820, #18061, #18110, #18144, #18405, #18411, #18426, #18427, #18428, #18438, #18555, #18556, #18820, #18831, #18924 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17809, #17925, #17951, #18058, #18116, #18140, #18444 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18803 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #17811, #17923, #17930, #17938, #18048, #18084, #18085, #18098, #18171, #18437, #18441, #18551, #18552, #18554, #18804, #18805, #18919, #19034, #19039 | condizione ridondante × 14; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17813, #17815, #17816, #18137, #18250, #19001 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18248, #18404, #18440, #18463, #18464, #18519, #18830, #19035 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18599, #18648 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #17821, #18214, #19063 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17822, #17944, #18047, #18057, #18112, #18124, #18125, #18128, #18433, #18460, #18826, #18920, #18921, #18922, #18926 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #17825, #17829, #17831, #17832, #17833, #18095, #18894, #18899, #18907, #18911 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18102, #18274, #18335, #18350, #18779, #18802, #18827, #19041, #19058 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837, #17848, #18165, #18391 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17842, #17844, #17860 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18282, #18635, #19067, #19068 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17847, #19015 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18482 `Ca <- (ID<=14, K<=0.5, Si<=0) [RHS<=3]` | #17859, #18008, #18672, #18722, #18757, #19030, #19031 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18236 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18235 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18975 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #17866, #17898, #17900, #18933 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18361, #18608 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17879, #17888, #18605 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #17877, #18080, #18081, #18604, #18952, #19000 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18984 `Ca <- (Al<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #17878, #17897, #18107, #18692 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17881, #18231, #18602 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18733 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=3]` | #17882, #17884, #18129, #18175, #18323, #19126 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934, #18655 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18610 `Ca <- (K<=0.3, Na<=1.4, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18230, #18609, #18615 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18572 `Ca <- (Al<=0.1, K<=0, Na<=1.2, Si<=0.5) [RHS<=3]` | #17899, #18576 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17911, #18617 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #17914, #17917, #18150, #18249, #18252, #18255, #18971, #18978, #18982, #18985, #19074, #19089, #19090 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #18257, #18981, #19081 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17924, #17945, #17947, #17956, #18083, #18086, #18087, #18091, #18092, #18093, #18103, #18104, #18127, #18135, #18142, #18181, #18185, #18429, #18527, #18541, #18543 | sbilanciata × 12; condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18821 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #17920, #17921, #18036, #18037, #18066, #18072, #18123, #18132, #18328, #18333, #18345, #18736, #18746, #18748, #18767, #18782, #18783, #18789, #19060, #19061 | condizione ridondante × 14; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17922, #18038, #18279, #18747, #18822 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17927, #17941, #18046, #18435, #18553, #18689, #18815, #18917, #19132 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #17928, #18076, #18111, #18524, #18525, #18526, #18539, #18548, #18918 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18143 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.3, Type<=1) [RHS<=3]` | #17935, #17936, #18134 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18169 `Ca <- (K<=0.2, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=3]` | #17946, #18016, #18017, #18018, #18019, #18020, #18025, #18041, #18045, #18050, #18051, #18065, #18071, #18096, #18097, #18101, #18105, #18106, #18131, #18133, #18136, #18152, #18172, #18197, #18198, #18621, #18625, #18627, #18751, #18769, #18770, #18788, #18791, #18809, #18841, #18842, #18896, #18897, #18898, #18903, #18904, #18962, #19119, #19120, #19127, #19134 | condizione ridondante × 41; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18069, #18141, #18445, #18446, #18564, #18923, #18927 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18068 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17961 `Ca <- (ID<=14, K<=0.2, Na<=0.1, Type<=1) [RHS<=3]` | #17962, #18287, #18499, #18699 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985, #19002, #19005, #19069, #19070 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #19004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17969, #17973, #18305, #18468, #18470, #18471, #18584 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17976 `Ca <- (Al<=0.5, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17972, #18500, #19071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18496 `Ca <- (ID<=13, K<=1, Mg<=0.9, Na<=1.3) [RHS<=3]` | #17975, #17992, #18492, #18503, #18504, #18696, #18700, #18705, #18706, #18707, #18708, #18711, #18712, #18715, #18718, #18760, #18763, #18764, #18859 | condizione ridondante × 14; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17983, #18586, #18587, #18649, #18709 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18288, #18289, #18710 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18510 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.7) [RHS<=3]` | #17988, #17989, #18160, #18280, #18281, #18509, #18590, #18717, #18862 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17991 `Ca <- (Al<=1.4, ID<=15, Mg<=1.5, Na<=0) [RHS<=3]` | #18474, #18633, #18877 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #19006 `Ca <- (Al<=0.3, ID<=11, K<=1.5, Si<=0.3) [RHS<=3]` | #17997, #18663 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #18004, #18668 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18456 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #18009, #18866 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18949 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #18011, #18033, #18075, #18088, #18203, #18318, #18535, #18537, #18620, #18685, #18908, #18936, #18947, #18964, #18966, #18979, #19047, #19050, #19094, #19115 | condizione ridondante × 15; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18013, #18014, #18024, #18191, #18199, #18204, #18206, #18322, #18331, #18354, #18765, #18771, #18772, #18774, #18799, #18800, #18906, #18958, #18963, #18965, #18967, #18968, #19045, #19048, #19051, #19062 | condizione ridondante × 23; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18022 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1, Si<=1.1) [RHS<=3]` | #18023, #18027, #18035, #18190, #18200, #18201, #18207, #18626, #18694, #18768, #18792 | sbilanciata × 10; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18545, #19129 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #18042, #18059, #18690, #19130 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18794 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18052, #18130, #18195, #18211, #18212, #18217, #18795, #18796, #18798, #18901 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18067, #18925 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18439, #18565, #18915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18745 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.5, Type<=4) [RHS<=3]` | #18073, #18205, #18315, #18317, #18781, #19043, #19059 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18836 `Ca <- (K<=1, Mg<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #18139, #18146, #18178, #18179, #18253, #18833 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18156 `Ca <- (ID<=15, K<=0.3, Na<=1.4, Si<=0.6, Type<=1) [RHS<=3]` | #18158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18285, #18369 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18176, #18326, #18462, #18691, #19055, #19056, #19057, #19065, #19125 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188, #18208, #18676, #18787, #18956, #18974, #18976, #19114 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18215, #18324, #18651, #18652, #18735, #18784, #18797, #18959, #18960, #19044 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18196, #18681, #18902, #18905, #18913, #18914, #19046, #19064 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18418 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #18218, #18225, #18264, #18593 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18594 `Ca <- (K<=1.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18220, #18267 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18222 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #18265, #18595, #18993 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18807 `Ca <- (K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=3]` | #18240, #18254, #18256 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18516 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #18258, #19078, #19093 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #18568 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18741 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=4) [RHS<=3]` | #18273, #18332 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18275, #18351, #18352 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18277, #18278, #18340, #18342 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18310, #19103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18532, #18533, #18536, #18540, #18544 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18382 `Ca <- (Al<=0.6, ID<=15, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18727 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #18407, #18528, #18530, #18531, #18801, #19066 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #18622, #18686, #18693 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937, #19076 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18855, #18887, #19012 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18645, #18888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #18857, #19110 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18726, #18891 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18628, #18641, #18642, #18647, #18870, #18883, #19018 | a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18507 `Ca <- (ID<=15, K<=1.5, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18865 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520, #18523, #18677 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18529 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #18542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18988 `Ca <- (Mg<=1.5, Na<=0.4, Si<=1, Type<=0) [RHS<=3]` | #18603, #18931 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18613 `Ca <- (K<=0.1, Na<=0.5, Si<=0, Type<=3) [RHS<=3]` | #19091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18638 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #18874, #18878 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18643 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=1.4) [RHS<=3]` | #19013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #19072, #19083 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19117 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Si<=0.7, Type<=3) [RHS<=3]` | #18679, #18909 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18808 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #18852, #18885 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18890 `Ca <- (ID<=12, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=3]` | #19097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19135 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #19136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19149, #19152, #19153, #19420, #19718, #20439, #20440, #20877, #20882, #20883, #20887, #20896, #21047, #21395, #21403, #21459, #21460, #21466, #21468, #21469 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19140 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #19321, #19737 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19141 `Ca <- (Al<=0.1, ID<=15, Na<=0) [RHS<=2]` | #19425, #19648, #20839, #20954, #21042 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #20168, #20931, #21268, #21398 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #19154, #19403, #19738, #20606, #20957 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19148, #19223, #19225, #19399, #19400, #19413, #19423, #19429, #19440, #19692, #19720, #19724, #20176, #20179, #20941, #20943, #20947, #21004, #21035, #21036, #21094, #21303, #21308, #21410, #21411 | condizione ridondante × 23; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19416, #19437 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19157, #19618, #19619, #19659, #20417, #20419, #20782, #20989 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19209, #19238, #19660, #19675, #20449, #20783, #20987, #20990, #21072, #21284 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21090 `Ca <- (Ba<=1, ID<=15, K<=0.4, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19159, #19218, #19219, #19227, #19305, #20791, #21024, #21160, #21302 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #19709, #19710, #20450, #21174, #21420, #21522, #21561 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19162 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #19235, #20792 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19163, #19236, #19602 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19717, #19727, #19730, #19732, #19734, #19735, #21021, #21374, #21386, #21388, #21521 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19165, #19167, #19168, #19170, #19310, #19311, #19312, #19313, #19315, #19664, #19668, #19670, #19678, #19681, #19685, #19689, #19691, #21288, #21299 | condizione ridondante × 19 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19680, #19690, #21003, #21013, #21020, #21162 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19171 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19644, #19663, #20816, #21040 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #19176, #20471 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #19715, #20472, #21370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19251, #19295, #20459, #20800, #21016, #21164 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20523 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #19182, #19183, #20528, #20570, #21430 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #20671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20524 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19185, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #20564, #20762, #20925, #21100, #21131, #21332, #21336 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19187, #20345, #20507, #21134, #21316, #21321, #21325, #21497 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #19192, #19493, #19514, #19544, #19545, #19790, #19846, #19910, #20294, #20342, #20561, #20590, #20751, #20764, #20928 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19189, #19348, #19351, #19352, #19851, #19852, #19853, #19904, #19966, #20306, #20330, #20708, #20723, #20724, #21186, #21348, #21444 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19190, #19932, #20340, #20407, #20413, #20514, #20518, #20519, #20688, #21318, #21448, #21457, #21475 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19492, #19515, #19552, #19880, #19905, #19978, #19981, #19982, #19996, #20341, #20352, #20571, #20576, #20582, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19194 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0) [RHS<=2]` | #19198, #19199, #19334, #21331 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19261, #21376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #19336, #19337, #21329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #20794 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19201, #19706, #21423, #21563 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19202 `Ca <- (Al<=0.8, Ba<=0, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=2]` | #21517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19203 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20165 `Ca <- (ID<=12, K<=0.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19204, #19714, #20169, #20534, #20535, #21519 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19205, #19711 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #19206, #19704, #21372 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19215 `Ca <- (ID<=12, K<=1.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19207, #19665, #20780, #20801, #20913, #20985, #20997, #20999, #21017, #21085, #21165, #21179 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19208, #19417, #20369, #20838, #20888, #20890 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21075 `Ca <- (Ba<=1, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19210, #19214, #20788, #20795, #20992, #21009, #21010, #21076, #21084 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #21391 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1.1) [RHS<=2]` | #19211, #19284, #19614, #19623, #19740, #19741, #19742, #20422, #20448, #20547, #20633, #20814, #20912, #20993, #21073, #21422, #21558, #21560, #21562 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20652 `Ca <- (ID<=7, K<=0.6, Mg<=1.3, Na<=0.7) [RHS<=2]` | #19212, #19638, #20639, #20640, #20650, #20807, #20811, #21006, #21028, #21078, #21167 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19216, #19217, #19290, #19317, #20998, #21087 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19220, #20799, #21015, #21023, #21163, #21170 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #19222, #19300, #19318, #19640, #19688, #21029, #21032, #21034, #21168, #21298 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20946 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #19224, #19409, #19410, #19411, #19412, #20945 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21095 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=2]` | #19226, #20462, #20469, #20475, #20812, #20817, #20818, #21041, #21043, #21044, #21045, #21089, #21096 | sbilanciata × 13 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19228, #20797, #21012, #21014, #21025, #21026, #21093 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19361 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #19229, #19230, #19231, #19267, #19270, #19745, #19749, #19750, #19751, #19915, #20113, #20115, #20117, #20181, #20182, #20183, #20353, #20354, #20367, #20368, #20397, #20398, #20399, #20401, #20489, #20491, #20540, #20541, #20545, #20546, #20598, #20599, #20600, #20601, #20603, #20604, #20605, #20653, #20655, #20901, #20902, #20903, #20914, #20915, #20930, #21046, #21051, #21053, #21175, #21176, #21177, #21270, #21271, #21383, #21506, #21510, #21516 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19288 `Ca <- (ID<=15, K<=0.5, Mg<=0.8, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19232, #19259, #19260, #19287, #19291, #19292, #19293, #19309, #19676, #19677, #19679, #19682, #19701, #19702, #19703, #21292, #21293, #21294, #21296, #21300 | sbilanciata × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19233, #19276, #19408, #20532, #21394, #21518 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19234, #19669, #19672, #19674, #19708, #20451, #20468, #21289, #21520 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20456 `Ca <- (Ba<=0, ID<=15, Mg<=0.6, Na<=0.8, Si<=1.4) [RHS<=2]` | #19237, #19241, #19244, #20457, #20785, #20995, #21002 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20798 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19240, #19256 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19248 `Ca <- (Al<=0.8, Ba<=0, ID<=13, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19242, #19245, #19246, #19247, #19298, #19608, #19686 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19249, #20810, #21031, #21169 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19250, #19252, #19253, #19254, #19693, #19697, #19698, #20453 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19255, #19258, #19307, #19696, #19700, #21285, #21306 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19257, #19289, #19294, #19308, #19603, #19604, #19605, #19606, #19613, #19684, #19699, #20390, #20454, #21295 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19263 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #20569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20355 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #19264, #19265, #19571, #19916, #19917, #19918, #20358, #20364, #20403, #21158, #21159, #21458 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20394 `Ca <- (Fe<=0, ID<=9, K<=1.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20111, #20443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19274, #19761 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19589, #19658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19277, #19407, #20166, #20172, #20530, #20533, #20543, #20544, #20960, #21509 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19279 `Ca <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=2]` | #20473, #20787, #20889, #20958, #21086 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #19281, #20114, #20779 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21353 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #19283, #20822 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21414 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #19285, #21559 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19286, #19666, #19667, #20170, #20436, #20437, #20607, #20781, #21000, #21079, #21178, #21286, #21287, #21290, #21309, #21465, #21471 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19296, #19297, #19299, #19302, #19607, #19610, #19612, #19683, #19687, #20463, #20465, #21297 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19320 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19301, #19303, #19316, #19319 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19304, #19611, #20429, #21301 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19306 `Ca <- (ID<=15, K<=1.1, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19694, #19695, #20628, #20629, #21304, #21305, #21307 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19322 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #19329 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19323 `Ca <- (Al<=0, K<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19586, #21473 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #21111, #21324, #21365 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19326 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #20845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19328, #19574, #20617 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19338, #19342, #20836 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19340, #19380, #19382, #19384, #19769, #19819, #19820, #19821, #19823, #19863, #20009, #20077, #20089, #20200, #20204, #20222, #20223, #20224, #20226, #20286, #20674, #20689, #20705, #20752, #20768, #20857, #21189, #21217, #21218, #21219 | condizione ridondante × 29; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20375 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.5, Si<=0) [RHS<=2]` | #19341, #19358, #19789, #20379, #20669, #20773, #20861, #21392, #21474 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #20554 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=0) [RHS<=2]` | #19343, #19353, #19550, #19767, #19768, #19774, #19775, #19876, #19877, #19883, #19884, #19928, #19929, #19930, #19931, #19939, #19940, #20227, #20288, #20289, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20865, #20875, #20876, #20969, #20970, #20971, #20972, #20973, #20980, #20984, #21258, #21426, #21525, #21553 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19383, #19387, #19822, #20079, #20225, #20235, #20730, #20733, #20734, #20745, #20860, #20966, #21187 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19355, #19357, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #19924, #19991, #19992, #20389, #20715, #20716, #20766, #20978, #21358, #21538, #21555, #21556 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20871, #20872, #20873, #20963, #21243, #21244, #21257 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20386 `Ca <- (Al<=0, K<=0.4, Mg<=1.4, Si<=0.9) [RHS<=2]` | #19356, #19756, #19870, #19936, #20320, #20381, #21478, #21537 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19360, #19829, #20005, #20239, #20553, #20623, #20777, #21429 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19362, #19546, #20035, #20049, #20050, #20072, #20081, #20082, #20083, #20095, #20106, #20107, #20585, #20596 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19363, #19373, #19393, #19507, #20026, #20044, #20060, #20067, #20711, #20713, #21180, #21231 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19525 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #19364, #19381, #19526, #20052, #20725, #20742, #21183, #21184 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #19365, #19367, #20068, #20069, #21182, #21194, #21195, #21197, #21198, #21199, #21200, #21249 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #19366, #20070, #20104, #20194, #21196, #21224 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19368, #19369, #19370, #19372, #19388, #19491, #19513, #19557, #20091, #20094, #20099, #20591, #20595, #20673, #20677, #20687, #20704, #20743, #20756, #21233, #21241 | condizione ridondante × 12; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #19371, #19389, #19498, #20020, #20092, #20329, #20331, #20584, #20586, #21213, #21346, #21347, #21350, #21438, #21443 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059, #20196 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19378, #19538, #19556, #19559, #19561, #19763, #20006, #20051, #20062, #20084, #20088, #20101, #20102, #20587, #20588, #20592 | condizione ridondante × 11; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19385, #19770, #19801, #19803, #20219, #20221, #20236, #20776, #21190, #21215 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20377, #20729, #21191, #21221, #21528 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20148 `Ca <- (K<=0.5, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #19390, #19454, #19946, #19948, #19950, #19952, #20122, #20124, #20125, #20138, #20140, #20143, #20145, #20147, #20149, #20151, #20155, #20156, #20159, #20162, #20187, #20189, #20190, #20191, #20243, #20244, #20245, #20248, #20249, #20252, #20254, #20263, #20264, #20265, #20266, #20277, #20278, #20279, #20309, #20310, #20311, #20314, #20315, #20316, #20317, #20318, #20574, #20589, #20594, #21225, #21226, #21227, #21242, #21253 | condizione ridondante × 35; sbilanciata × 19 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19391, #19517, #19759, #20075, #20090, #20260, #20702, #21239, #21333, #21337, #21341, #21436, #21451 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19394, #19548, #20078, #20085, #20087, #20706, #20707, #20741, #20744, #21223, #21235 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19527 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19490, #19528, #19529, #19530, #19553, #19563, #19840, #19841, #19843, #19847, #19848, #19849, #19850, #19894, #20015, #20056, #20057, #20058, #20206, #20295, #20296, #20297, #20298, #20312, #20720, #20721, #20722, #20749, #21246 | sbilanciata × 18; condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19396, #19472, #20163, #20313, #20597, #21066, #21126, #21139, #21255, #21256 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19397 `Ca <- (Al<=0.8, ID<=8, K<=1.5, Na<=0.4, Si<=0.2) [RHS<=2]` | #20529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19401, #19448, #20850, #20942, #21408 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #19402, #20438, #20608 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19404 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19739 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #20944 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #19418, #19442, #19443, #19731, #20884, #21005 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21462 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.2, Type<=1) [RHS<=2]` | #19421, #20951 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19422, #19433, #21470 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20955 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19424, #20950, #20956 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174, #20542, #20949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428, #21406 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21409 `Ca <- (Al<=0.5, ID<=13, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #20164, #21261, #21274, #21400 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19432 `Ca <- (Al<=0.1, ID<=9, K<=1.5, Na<=0.5, Si<=0.5) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20173, #20609, #20940 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441, #21402 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21265 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #19444, #20177, #20645, #20898 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19445, #20178, #20961 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20120 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #19941 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19450, #20153 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20130 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #19921 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19453, #20121, #20126, #20188 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #19806, #20290, #20982, #21536 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #19457, #19481, #20108, #20336, #20337, #20575, #20593, #20763, #20922, #21201, #21202, #21339, #21340, #21342, #21343, #21344, #21345, #21437, #21439, #21453 | condizione ridondante × 11; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #19469 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=1, Type<=2) [RHS<=2]` | #19458, #19459, #19499, #19500, #19521, #19522, #20019, #20022, #20023, #20045, #20103, #20583, #20709, #21203, #21204 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #19461, #19476, #19477, #19479, #19972, #20338, #21122, #21138, #21251, #21252, #21254 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19462, #19534, #19889, #20098, #20334, #20350, #20572, #20701, #20727, #20765, #21118, #21222 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19510, #19757, #20695 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19495, #19516, #19533, #19551, #19837, #19881, #19900, #20055, #20080, #20579, #20755, #21237, #21238 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19468, #19485, #19817, #19878, #19994, #20128, #20158, #20556, #21147, #21151, #21152, #21491, #21498 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21071 `Ca <- (K<=1.3, Mg<=1.5, Na<=0, Type<=0) [RHS<=2]` | #19473, #20335, #20929, #21323 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19478, #19956, #19960, #19961, #19980, #20146, #20150, #20327, #20917, #21062, #21108, #21136, #21313 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19480, #19554, #19562, #19890, #20259, #20410, #20563, #20726, #20919, #20923, #21112, #21114, #21236, #21450 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #19815, #20040, #20047, #20197, #20199, #20273, #20737, #20739 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19483, #21070 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19486, #19979, #20160 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19497, #19816, #19885, #20209, #21103 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20557 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #19504, #19807, #20831, #21149, #21488, #21489 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #19895, #20408, #21434 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19506, #19753, #19755, #20333, #20660, #20662 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19555, #19791, #19793, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19520, #19535, #19811, #20262, #20512, #20522, #20558, #20685, #20703, #20754, #20924, #20926, #21101, #21102, #21104, #21105, #21106, #21119, #21125 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19523 `Ca <- (Ba<=0, K<=1.5, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=2]` | #20668, #20753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #20344, #21132, #21449 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #19537, #20013, #20096, #20109, #20411, #20503, #20517, #20858, #20869, #21334, #21335, #21431, #21432, #21442, #21445, #21447 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19569, #19766, #19773, #19781, #19828, #19856, #19859, #19865, #19866, #19867, #19882, #20302, #21530, #21540 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19896, #19897, #19898, #19901, #20093, #20270, #20304, #20736, #20740 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #19813, #19830, #19832, #20086, #20271, #20272, #20274, #20275, #20738, #20757, #21234 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19549, #20385, #20905 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #19911, #20700 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19560, #20549 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19565 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #19588, #20906 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20356 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19570, #20357, #20844, #20909 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19572, #19576, #20481, #20841, #21382 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20827 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #19575, #20910 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21492 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.8, Si<=0) [RHS<=2]` | #19579 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581, #20830, #20911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21145 `Ca <- (K<=1.3, Mg<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #19584 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20362 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #19590, #20405, #20840, #20907 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20620 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #19591, #19879, #19993, #20415, #20508, #20616, #21322, #21490, #21493, #21499 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20832 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #19592, #19597, #20502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19596, #19907, #20478, #20826 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19600, #19601, #20139, #20141, #20319, #20849, #21116 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19617, #19655, #20501, #20634, #20879, #20933, #21156, #21413, #21418 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19662, #20986, #20988 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #20994, #21007, #21074, #21081 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20796, #21011, #21161 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21385 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19636, #19721, #21039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #20802, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19661, #20474, #20991 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21390 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19650, #19716 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19651, #19673, #20789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19657, #19824, #20823 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435, #20893, #21262 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19719 `Ca <- (Al<=0.1, ID<=6, K<=1.5, Mg<=1.5, Si<=0.8) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21397 `Ca <- (Al<=0.1, ID<=4, K<=1.5, Si<=0.5) [RHS<=2]` | #19743, #20494, #20939 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19752 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.4, Si<=1.5) [RHS<=2]` | #19999, #20659, #20666, #20676, #21097 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001, #21214 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20000, #20002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #19908, #20003, #21135 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19772, #19788, #20232, #20233, #20234, #21192, #21529 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19873 `Ca <- (Al<=0.7, K<=1, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19778, #19783, #19861, #19874, #20010, #20011, #20066, #20201, #20202, #20205, #20283, #20284, #20285, #20287, #20291, #20292, #20293, #20300, #20301, #20859, #20868, #20964, #20976, #20977, #21193, #21205, #21526, #21534 | condizione ridondante × 19; sbilanciata × 10 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207, #21359 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19971 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #19794, #20029, #20076, #21211, #21250 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20656 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19798, #19808, #19809, #20218, #20658, #20692, #20758 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #20694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19802, #19893, #20657, #20696, #20698 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #20697, #21220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19810, #19838, #19854, #19888, #19891, #20207, #20208, #20210, #20216, #20261, #20303, #21208 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #20578, #21245 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #20039, #20198, #20258 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #19818, #19902, #20016, #20017, #20032, #20305 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21527 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #19827, #20031, #20863, #20975 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #19964, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20718 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.3, Si<=1.5) [RHS<=2]` | #19839, #21248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215, #20719, #21212 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19855 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #20041, #20043 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19857, #20220, #20228, #20229, #20231, #21188, #21216 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20073, #20268 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19871, #20378, #20965, #21503 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20847 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #19899, #19919, #20127, #21148, #21153 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19903 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=2]` | #19927, #20760 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19912 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19968, #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21311 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19920, #19967, #20123, #20916 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20144 `Ca <- (K<=0.5, Mg<=1.3, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #19926, #20131, #20135, #20142 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19934, #20731, #20825, #20967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #19935, #19955, #20054 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19953, #19959, #20246, #20251, #21185 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20237, #20256, #20257, #20308, #21107 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19973 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=2]` | #20573 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20154 `Ca <- (K<=0.4, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19977, #20152 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21146 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #20555, #21150, #21476 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19997 `Ca <- (Al<=0.9, Ba<=2, K<=1.3, Mg<=0, Na<=0.4, Si<=0.4) [RHS<=2]` | #20186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20856 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=2]` | #20007, #20008, #20855, #20867 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #20021, #20028, #20033, #20034, #20036, #20105, #20686, #21209, #21210, #21240 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20974, #20983 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #20097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20116, #20395, #20396, #20602, #21505 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20323, #20324, #20621, #20625, #20626, #20851, #21356, #21366, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20132, #20137, #20192, #20193 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20133, #20282, #21128 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20161, #20240, #20241, #20242, #20280, #20281, #21130 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20167 `Ca <- (ID<=15, K<=0.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=2]` | #20531, #20537 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #20238, #20728, #21433 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #20247, #20253, #21109, #21124, #21127, #21228 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20269 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20328, #21099, #21120, #21121, #21140 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20332 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #20675, #21181 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21123, #21137 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #20681, #21455 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21486 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.5) [RHS<=2]` | #20347, #20505, #20670, #20672, #21319, #21456 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21113, #21338, #21440, #21441 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #20418, #20426, #20427, #20809, #21027, #21030 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20421 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.4, Si<=1.3) [RHS<=2]` | #20420, #20430, #20431, #20433 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21464 `Ca <- (Al<=0, ID<=14, K<=0.3, Na<=0.4, Type<=1) [RHS<=2]` | #20442 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #21541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #21282, #21512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #20500, #20891, #21412 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21349, #21452, #21454 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #20761, #21495 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #21171 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #20642 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20805 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649, #20806, #21091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21088 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21524 `Ca <- (Al<=1.3, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20661, #20678, #20852 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20667 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20981, #21557 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20693, #20699, #20759 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20684 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20771 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #21481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20803, #21166 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20804 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #20808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #21033, #21092 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20819 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.3, Na<=1.3) [RHS<=2]` | #21291 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20837 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.1) [RHS<=2]` | #20878, #20880 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21361 `Ca <- (Al<=0.8, Mg<=0.7, Si<=0, Type<=1) [RHS<=2]` | #20962, #21367, #21552, #21554 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21080 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21008, #21082 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21312 `Ca <- (Al<=0, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #21117 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #21419 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21399 `Ca <- (Al<=0, ID<=9, K<=0.2, Si<=0.7) [RHS<=2]` | #21472 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21564 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #21565, #21566, #21572, #21797, #21837, #22099, #22109, #22541, #23150, #23274, #23275, #23277, #23287, #23357, #23358, #23620 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23252 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #22608, #22629, #22639, #23207, #23222, #23560, #23633, #23760 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21569 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.4, Na<=0) [RHS<=1]` | #21854, #21903, #22058, #22061, #22413, #22920, #23099, #23104, #23203, #23377, #23468, #23476, #23763 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #22414, #23197, #23221, #23244, #23551, #23758, #23786 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #22919, #23205, #23561 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #21853, #22130, #22255 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21708, #21841, #22131, #22242 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21576 `Ca <- (Al<=0.2, ID<=3, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #23284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #23126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21579 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #22065, #22308, #23048 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21581, #21850, #22066 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21843 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21618, #21835, #21844, #22093, #22174, #23599 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21845, #22068, #22955 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21848 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #22070 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22969, #22991, #23031, #23059 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23127 `Ca <- (Al<=0, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #21594, #21598, #21599, #21603, #21605, #21917, #22149, #22305, #22338, #23705 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21595 `Ca <- (Al<=0.5, ID<=9, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #22075 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21597 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #23042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21934 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #21607, #22981, #23111, #23114 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #21608, #21612, #21620, #21751, #22062, #22105, #23041, #23043, #23488 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21610, #22010, #22580, #23774, #23793 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23178 `Ca <- (ID<=3, K<=1.3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21611, #21799, #22074, #22104, #22987, #23065, #23068, #23281, #23462 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21613 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21615, #22187, #22190 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #23049 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21616 `Ca <- (Al<=0.6, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21766, #21851 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #23002, #23016, #23050, #23054 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21624 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #21619, #21625, #21626, #23088, #23091 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22990, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21623 `Ca <- (Al<=0.2, ID<=5, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=1]` | #21852 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21906, #21907, #22261, #22290 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21631 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #21916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #21632, #21705, #21809, #22140, #22266, #22344, #22352, #23490, #23491, #23492, #23513, #23586, #23641, #23660, #23671, #23674 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23165 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #21633, #21645, #21650, #21859, #21860, #21924, #22268, #22288, #22289, #22306, #22342, #22750, #22775, #22915, #23361, #23451, #23569, #23579, #23681, #23682, #23683, #23699, #23712, #23727, #23807, #23808, #23850, #23864 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21634 `Ca <- (Al<=0.1, ID<=11, K<=0, Si<=1.4, Type<=0) [RHS<=1]` | #22137, #22345, #22371 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21635, #21637, #22343 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21790, #21904, #21946, #23038 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21644 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #21647, #21858, #21862, #23621, #23622, #23624 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21649 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=1.1) [RHS<=1]` | #21863, #22332, #23623 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21686, #22331 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21652 `Ca <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1]` | #21683, #22317 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666, #23494 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21654, #22292, #22348, #23374 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21656, #21665, #22269 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22122 `Ca <- (ID<=15, K<=1.3, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=1]` | #21658, #21764, #21768, #22119, #22213, #22274, #22310 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675, #22276 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #21661, #21662, #22271, #22272, #22281, #22333, #22337, #22349, #23367 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21664 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21663, #21715, #22277, #22278 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21668 `Ca <- (Al<=0.2, Ba<=0, ID<=4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21669 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21670 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Mg<=1.5, Si<=0.9) [RHS<=1]` | #22267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22101 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #21671, #21674, #23272, #23381, #23427 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22304 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=0.9, Si<=1.5) [RHS<=1]` | #21673, #22300, #22336 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #22113, #22324, #22325, #22369, #22370, #23696, #23882 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21689 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21679, #22284, #22341, #22366, #22367, #22368, #23026, #23089, #23688, #23693, #23694, #23876, #23879, #23880, #23881 | condizione ridondante × 8; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21680, #21748, #21762, #21765, #22210, #23014, #23084 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21681 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #21684, #22326, #23085, #23616 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #21685 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21687 `Ca <- (Al<=0, Ba<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1]` | #22339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21688 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=0.4, Si<=1) [RHS<=1]` | #21714, #22282, #22340, #23270, #23369 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21794, #21965, #21966, #21968, #22110, #22112, #23187, #23273, #23286, #23356, #23364, #23382, #23428, #23443, #23463, #23465, #23574, #23713, #23723, #23730 | condizione ridondante × 14; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21695, #21739, #21815, #21822, #21830, #22063, #22163, #22237, #22239, #22957, #23162, #23163, #23420, #23516, #23672 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21697, #21908, #21961, #22117, #22127, #22296, #22321, #22979, #23018, #23184, #23438 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23176 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.3) [RHS<=1]` | #21698, #21699, #22983, #23175, #23177 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21701, #21737, #21759, #22205, #23011, #23435 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23181, #23489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23445 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21703, #21738, #23024, #23082, #23282, #23359, #23446 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #22139, #23423, #23425, #23514 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23134 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #21706, #23447, #23581, #23803 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #22778, #22932, #22963, #22966, #23149, #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22364 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21712, #22160, #23375, #23495, #23678 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23044 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #21713, #21733, #21828, #22090, #22236, #22960, #23612, #23617, #23658, #23668, #23689 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #21718, #22148 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21820 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #21721, #22223, #23598 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21722, #21724, #21725, #21726, #21727, #21728, #21729, #21730, #21781, #23157, #23304, #23646, #23647, #23677 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #21779, #22153 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21736, #23023, #23025 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22175 `Ca <- (Al<=0.3, ID<=15, K<=1.3, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #21740, #21747 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21742, #22178, #22196 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21753, #21756, #22183, #22195, #22200, #23005, #23008, #23078 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23075 `Ca <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #21744, #22072 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23283 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #21745, #22999, #23360 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #21746, #21760, #22177, #22206 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #21752 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750, #22188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23027 `Ca <- (ID<=6, K<=1.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754, #23079 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21755, #22197, #23080 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21838 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Na<=0) [RHS<=1]` | #21757, #21758, #21817, #22085, #22179, #22192, #22202, #22203, #22204, #22973, #23087, #23121, #23276, #23350, #23515, #23603 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21763 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=1]` | #21761, #21770 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21769 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21771, #21819, #21831, #22086, #22222, #22238, #22997 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23012 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #21772, #22228 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23608 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #21774, #22230, #23613 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23441 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #21777, #22235 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23006 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #21778, #22198 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21780, #22226, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785, #21969, #21971, #22041, #23315 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #21786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23733 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #21787, #21789, #22696 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21791, #21944, #23122, #23722 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23064 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #21802, #22115, #22293, #22294, #22972 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #21803, #22073, #22077, #22151 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21804 `Ca <- (ID<=15, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #21833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22088 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21805, #21825, #21829, #22078, #22081, #22084, #22958, #23164, #23685 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21806 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22079, #22182, #23686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21807 `Ca <- (ID<=6, K<=1.1, Mg<=0.6, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #21808, #22080, #23152, #23687 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21810 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21812, #21818, #22091, #23650 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21814 `Ca <- (ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22144, #23595 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21816, #22216 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22219 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165, #22199 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21823 `Ca <- (ID<=15, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #23642, #23675, #23676 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21824 `Ca <- (ID<=7, K<=0.4, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #22087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21826 `Ca <- (ID<=15, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22956, #23160, #23644 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21827 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21834 `Ca <- (ID<=11, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22180, #22225, #23161, #23615 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21836 `Ca <- (ID<=15, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #23653, #23654 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21842 `Ca <- (Al<=0.2, ID<=13, Mg<=1.5, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21846, #21847, #22980, #23063, #23113, #23136 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #21872, #22470, #23236 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #21870, #21875, #21887, #21893, #21898, #22392, #22393, #22394, #22410, #22432, #22465, #22513, #22521, #22522, #22523, #22525, #22588, #22604, #22950, #22951, #23247, #23264, #23266, #23316, #23317, #23348, #23402, #23792, #23814, #23838, #23866 | condizione ridondante × 26; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #21873, #22385, #22389, #22425, #22596, #22600, #22601, #22602, #22638, #22722, #23313 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #21885, #22387, #23312, #23737 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21877 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=0.4, Si<=0.7) [RHS<=1]` | #21878, #22707, #23321 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22943 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21879, #22059, #22401, #22431, #22573, #22783, #22905, #23107, #23338, #23341, #23393, #23817, #23830 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21880, #21895, #21902, #23209, #23322, #23323, #23631, #23754 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21881, #21894, #21900, #22441, #22442, #22443, #22444, #22457, #22458, #22459, #22528, #22545, #22780, #22822, #22823, #22824, #22833, #22944, #22945, #23256, #23343, #23396, #23766, #23822 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21883 `Ca <- (Al<=0, Ba<=1, K<=0.1, Mg<=1.3, Si<=0.9) [RHS<=1]` | #22714 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21897 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=1.1, Si<=0.9) [RHS<=1]` | #21886, #22605, #22635, #22708, #23339, #23559 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22922 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #21888, #22451, #23768 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21889, #22467, #22473 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #22427, #22617, #22789 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #21892, #22003, #22618, #22791 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23108 `Ca <- (Al<=0, K<=0, Si<=1, Type<=0) [RHS<=1]` | #21896, #22046, #22056, #23831 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22456, #22474, #22706, #22850, #22889, #23218, #23246, #23412, #23564, #23861 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21905 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21909 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.2, Si<=1.5) [RHS<=1]` | #21910, #21932, #23590 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #21911, #21927, #21929, #22240 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21920, #21959, #22143, #23036 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21918 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=1]` | #21921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21919, #21964, #22286, #22291, #23424, #23500, #23511 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21930 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=1.5) [RHS<=1]` | #22967, #23017, #23460, #23592 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21940 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.5, Si<=0.7) [RHS<=1]` | #22134, #22135, #23640 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #21941, #23576, #23720 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21945, #23697 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21962, #23512 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21963 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21967, #23285, #23731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #21970, #21972, #22004, #22593, #22603, #22693, #22694 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #21975, #22645, #23213, #23248, #23539 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23625 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #21976, #22700, #23627 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #21984, #21996, #22628, #22642, #22678, #22713 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #22002, #22616, #22691 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #21979, #22625, #22650, #22661 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #21980, #22651, #23328 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21981 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5, Type<=1) [RHS<=1]` | #21982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22704 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #21983 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #21985, #21986, #22664, #22668, #22689, #23761 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #21987, #21997, #22001, #22655, #23628 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988, #21990, #22676, #22682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989, #22659 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22433 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #21992 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #21999, #22000, #22623, #22630, #22631, #22688, #23206, #23208, #23330, #23331, #23332, #23337, #23632 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #22937, #23198, #23541, #23819 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #22720, #23214, #23319, #23327, #23540, #23549 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22913 `Ca <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #22017, #22560, #22568, #22569, #22570, #22745, #22746, #22747, #22748, #22749, #22914, #23637, #23638, #23732, #23833, #23849 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22018 `Ca <- (Ba<=1, Mg<=1.4, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #22556, #22756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22923 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #22019, #22027, #22036, #22039, #22379, #22557, #22769, #22928, #23298, #23308, #23355, #23782 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22765 `Ca <- (K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22020, #22579 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22095 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #22022, #22032, #22038, #22390, #22931, #22953, #23100, #23102, #23289, #23297, #23301, #23354, #23634, #23756, #23762 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22023 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #22026, #22412, #22582, #22632, #22662, #22757, #22762, #22855, #22860, #22862, #22867, #22869, #23204, #23250, #23630, #23745, #23781 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22043, #22436 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22044 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #22744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22045 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #22053, #22736 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22048, #22382, #22391, #22450, #22487, #22489, #22505, #22536, #22853, #22854, #22894, #22949, #23293, #23813, #23825, #23858, #23871 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22052 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.5, Type<=3) [RHS<=1]` | #22378, #22383, #22599 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23051 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22067 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22083 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Na<=1.4, Si<=0.4, Type<=0) [RHS<=1]` | #22082, #22209, #22220 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22108, #23487 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22116, #22295 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121, #22246, #22309 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22360, #22361, #22362, #22363, #23371, #23376, #23505, #23506, #23691, #23873, #23874, #23877, #23878 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23015 `Ca <- (ID<=7, K<=1.3, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #22124, #23086 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22125 `Ca <- (ID<=7, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22152, #22248, #22329, #22365, #23649 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22136 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=1]` | #23037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22265 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22138, #22249, #22287, #23035, #23426, #23439, #23464, #23610 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23417 `Ca <- (Al<=0, ID<=15, K<=1.3, Mg<=0.6, Na<=1.5) [RHS<=1]` | #22141, #22156, #22356 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22280 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #22142, #22279, #22303, #22322 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22251 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.8, Na<=0.4, Si<=1.5) [RHS<=1]` | #22146, #22252, #22253 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22154, #22155, #22157, #22158 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22297 `Ca <- (Al<=0, ID<=15, K<=0.1, Mg<=1.3, Si<=0.9) [RHS<=1]` | #22159 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22166 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #22169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22167, #22171, #22185, #22218, #22245, #22984, #23021, #23153, #23158, #23587 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22168 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23664 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22170 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23657, #23659, #23666 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #22184 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23004 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22191 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23061 `Ca <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22194, #23594, #23597 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22207 `Ca <- (Al<=0.4, ID<=10, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22212 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #22208, #22214 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22217 `Ca <- (Al<=1, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #23661, #23662, #23665 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22221 `Ca <- (Al<=1.5, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23614, #23656 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23155, #23670 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #22227, #23606, #23655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23418 `Ca <- (Al<=1.5, ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #22244 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247, #23609 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23437 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22256 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22257, #22633, #22816, #22817, #22818 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22318, #23372, #23373 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22334 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0, Si<=0.4) [RHS<=1]` | #23159 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23422 `Ca <- (Al<=0.6, ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22346, #22347, #23510, #23591 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22350, #22354, #22355, #22357, #22358, #23366, #23368, #23370, #23496, #23497, #23498, #23499, #23501, #23508 | sbilanciata × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22372, #22388, #22496, #22497, #22849, #23744 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461, #23194 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #22454, #23816 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22381 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=0.8, Si<=0.2) [RHS<=1]` | #22398, #22594, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #22396, #22397, #22430, #22502, #23480, #23791 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23778 `Ca <- (Al<=0.2, Mg<=1.1, Na<=0.3, Si<=0) [RHS<=1]` | #22402, #22519, #22561, #22571, #22781, #22782, #23784, #23785 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22429, #22437, #22438, #22466, #22481, #22512, #22514, #22627, #22840, #22851, #22890, #22891, #23211, #23216, #23217, #23232, #23548, #23565, #23862 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416, #22575 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22418, #22419, #22480, #22647, #22717, #22790, #23245 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22420 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #22615 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #23329 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22486 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #22424, #22509, #22510, #22535, #22619, #22646, #22695, #22699, #23857, #23869, #23870 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22566, #22587, #22702, #22827 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22449, #22626, #22636, #22826, #22829, #23318, #23320, #23537 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23777 `Ca <- (Al<=0.4, Mg<=1, Na<=0.4, Si<=0) [RHS<=1]` | #22440, #22529, #22539, #22572, #23202 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22715, #22828, #23219, #23346 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23233, #23547 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22665, #23234 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613, #22614, #22666, #23335 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22478 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22484, #23238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22495 `Ca <- (Al<=0.2, K<=1, Mg<=0.6, Na<=0, Si<=0.9) [RHS<=1]` | #22848 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22501, #23243, #23251 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22532 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=1]` | #22503, #23860 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22531, #22533, #22534, #23254 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22888, #23563 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22543, #22565 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23809 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #22547, #23389 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #22551 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23827 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1]` | #22552, #22810, #23399, #23847 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23770 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #22567, #22589 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898, #23394, #23818 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22947 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1]` | #22585, #23342, #23403, #23413, #23568, #23839 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22929 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #22590, #23309 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22595, #22687, #22703 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22597 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=1]` | #23334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23347 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1]` | #22598, #22716, #22721, #23314, #23349 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22606 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22607, #22634, #22654, #23324, #23325, #23326, #23333 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22620 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22622, #22670, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22624 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #22648, #22698 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22677 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22641, #22705 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23746 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22652, #22675, #22685, #23750 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22653, #22663, #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23227 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #22657, #23543 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22671, #22672, #22684 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23779 `Ca <- (Al<=0, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22690 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #22719, #23400 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #22724, #23267, #23799 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22726 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22961, #22962, #23148, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22795, #22897, #22903, #23452, #23467, #23867 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22772 `Ca <- (K<=0.1, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=1]` | #22728, #22729, #22741, #22742, #22766, #22771, #22873, #22877, #22882, #22895, #22899, #22900, #22901, #22902 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #23471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22785, #22896 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22739 `Ca <- (K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22787 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23848 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #23863, #23865 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22754, #22844, #22881 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22842, #22865, #22875, #22883 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22792, #22871, #22872, #22876 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23575 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22773 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22811 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=0.8, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22831 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22892 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22793, #22794, #22845, #22866 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23841 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22802, #22804, #22805, #22806, #22807, #22808, #22838, #23404, #23405, #23406, #23411, #23475, #23528, #23530, #23542, #23826, #23835, #23837, #23840, #23844, #23845, #23855 | condizione ridondante × 15; sbilanciata × 12 |
| RHS=Ca, soglia 1 | #22916 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.5, Type<=0) [RHS<=1]` | #22798, #22803, #23398, #23466, #23526, #23529, #23836 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809, #23832 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22814 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22813, #23532 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23535 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22820, #22847, #23550 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22830, #22861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863, #22864, #23520, #23557 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22841, #23545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23552 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.1, Na<=1.5, Si<=0.7, Type<=0) [RHS<=1]` | #22843, #22885, #23517 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22911 `Ca <- (K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23868 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22918, #23473, #23474, #23524, #23525, #23527, #23567 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22968 `Ca <- (ID<=10, K<=0, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=1]` | #23033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22974 `Ca <- (ID<=10, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22975 `Ca <- (ID<=10, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=1]` | #23067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #23013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22986 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23001 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23007, #23607, #23611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #23053, #23679, #23684, #23690 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23129 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #23585, #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23154 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #23669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23280, #23458 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23191 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=1]` | #23742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23192 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23199, #23212, #23536 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23225 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23271 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23278 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #23279, #23432 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23407 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #23397, #23823, #23856 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23852, #23854 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23493 `Ca <- (Al<=0.3, Ba<=1, ID<=15, K<=0.4, Mg<=0.7, Si<=0.3) [RHS<=1]` | #23507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23741 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23643 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #23645, #23663 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23651 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23695 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23875 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23740 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #23748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23810 `Ca <- (Al<=1.5, K<=0.1, Mg<=1.5, Si<=0, Type<=1) [RHS<=1]` | #23859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23883 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #23884, #23885, #23981, #23982, #23984, #23985, #23987, #23988, #24106, #24108, #24109, #24110, #24112, #24113, #24114, #24363, #24367 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23986 `Ca <- (Ba<=1, ID<=2, Mg<=0, Na<=0.1) [RHS<=0]` | #23890, #23891, #23893, #23942, #24102, #24103, #24104 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24486 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #23896, #23951, #23959, #24169 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #23946 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #23897, #23898, #23903, #23905, #23926, #23927, #23928, #24010, #24145, #24146, #24181, #24306, #24333, #24394, #24399, #24409, #24416, #24418, #24435, #24461, #24465, #24469 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24004, #24006, #24067, #24178, #24222 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24361, #24471 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #23933 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23940 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #24443, #24473 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24107 `Ca <- (Al<=0, ID<=3, Mg<=0.6, Na<=0.5) [RHS<=0]` | #23948, #23979, #23980, #23983, #24023, #24033, #24219 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #23949 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0, Si<=0.7) [RHS<=0]` | #24220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23952 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23953 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.1, Si<=0.2) [RHS<=0]` | #24070, #24075 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24464 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24177 `Ca <- (Al<=0.4, ID<=11, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23969, #24353 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24179 `Ca <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23970, #24198 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23975 `Ca <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24105 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #24024 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24027 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24039, #24098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24492 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #24069 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24111, #24400, #24452 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24423 `Ca <- (ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #24124, #24189, #24324, #24335, #24337, #24360, #24385, #24387, #24441 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24133 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #24321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24134, #24135, #24142, #24214, #24226, #24268, #24329, #24500 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24140, #24323 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24322 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #24141, #24147 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #24150 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #24149, #24345 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24155 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #24180, #24290, #24304, #24379, #24383 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24175 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24352, #24392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24342 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #24235 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24343 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #24510 `Ba <- (Type<=15) [RHS<=3]` | #24502, #24503, #24504, #24505, #24506, #24507, #24508 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24515, #24730 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24565 `Ba <- (Al<=0, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24516, #24643, #24704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24642 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24529, #24531, #24534, #24573, #24627, #24635, #24678, #24691, #24706, #24712, #24789, #24790, #24819, #24837, #24843, #24848, #24868, #24870, #24885, #24886, #24887, #24893, #24897, #24898, #24908, #24910, #24911, #24934, #24958 | condizione ridondante × 23; sbilanciata × 9 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24530, #24533, #24690, #24740 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24603 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #24532, #24601 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24535, #24697, #24824, #24912 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24890, #24891, #24900, #24954 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24538, #24553, #24561, #24574, #24587, #24595, #24605, #24669, #24688, #24689, #24693, #24694, #24696, #24717, #24775, #24780, #24825, #24865, #24906, #24913 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24637 `Ba <- (Al<=0.1, Mg<=1.5, Type<=0) [RHS<=2]` | #24540, #24932 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24547, #24636, #24680, #24732, #24739, #24857, #24888, #24909, #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24902, #24905, #24918 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24546 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #24564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24548 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #24598, #24856 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24833, #24907 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24550, #24570, #24581, #24584, #24585, #24630, #24639, #24679, #24698, #24710, #24711, #24765, #24773, #24794, #24800, #24832, #24853, #24860, #24862, #24916, #24922 | condizione ridondante × 18; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24551, #24594, #24667, #24676, #24681 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24608, #24645, #24675, #24677, #24683, #24714, #24716, #24767, #24784, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 15 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24724, #24942, #24946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24650, #24672, #24718 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24558, #24571, #24628, #24664, #24826, #24827, #24874 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24746 `Ba <- (Al<=0.2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #24567, #24674, #24701, #24705, #24741, #24745, #24846, #24847, #24861, #24903 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24568, #24607, #24646, #24702, #24708, #24768, #24849, #24947, #24948 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24921 `Ba <- (K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24569, #24647, #24703, #24769, #24799, #24831, #24876, #24879, #24882, #24959 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24829 `Ba <- (K<=0.9, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=2]` | #24572, #24629, #24791, #24828, #24836, #24875 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24590, #24615 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24770 `Ba <- (K<=1.3, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24593, #24666 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24578, #24580, #24583, #24589, #24793, #24795, #24796 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24748 `Ba <- (Al<=0.2, K<=0.7, Na<=1, Si<=1.5) [RHS<=2]` | #24579, #24616, #24662, #24792, #24935 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24834 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=2]` | #24588, #24614, #24631, #24661, #24766, #24776, #24864 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24609, #24665, #24668, #24707, #24709, #24757, #24771, #24777, #24802, #24854, #24859, #24949 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24592, #24700, #24715, #24735, #24772, #24855, #24915 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673, #24782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24600, #24762 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24728 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24808 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24606, #24787, #24817, #24820 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24610, #24638, #24644, #24725, #24798, #24803, #24920 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24612 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24620, #24761, #24781 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24621, #24670, #24755, #24783 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24622 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #24927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24872 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24632, #24633, #24713, #24736, #24812, #24923, #24943 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24656 `Ba <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=2]` | #24945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24904 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #24682, #24928 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24738, #24749, #24750, #24844 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24884, #24926 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24753 `Ba <- (Al<=0.2, K<=1.3, Na<=0.8, Si<=0.6) [RHS<=2]` | #24754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24892 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #24763, #24842 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24818 `Ba <- (ID<=15, K<=0.1, Mg<=1.5) [RHS<=2]` | #24785, #24840, #24852, #24924 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24962 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #24975, #24983, #25377, #25605, #25741, #25806 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25740, #25802 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #24967, #24997, #25023, #25076, #25077, #25082, #25084, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788, #25816 | condizione ridondante × 23 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25012, #25048, #25269 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #24970, #24971, #25007, #25008, #25009, #25060, #25099, #25108, #25134, #25234, #25239, #25254, #25422, #25468, #25471, #25483, #25530, #25569, #25616, #25618, #25678, #25690, #25693, #25697, #25698, #25877, #25881 | condizione ridondante × 19; sbilanciata × 8 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #24996, #25069, #25079, #25111, #25118, #25245, #25264, #25292, #25423, #25479, #25487, #25538, #25601, #25617, #25694, #25699, #25887 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #24973, #24994, #25010, #25141, #25420, #25687, #25691, #25695 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25115 `Ba <- (Al<=0.6, ID<=6, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24974, #25248, #25488 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24976, #24978, #24979, #24980, #25146, #25148, #25157, #25715, #25716, #25800, #25801, #25840 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977, #25155, #25158, #25501 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25262, #25291, #25490, #25493, #25544, #25554, #25700, #25776, #25803 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25293, #25477, #25696 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25059, #25102, #25107, #25233, #25241, #25258, #25470, #25481, #25492, #25543, #25567, #25614, #25679, #25689, #25692, #25775, #25807, #25879, #25880 | condizione ridondante × 11; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #24995, #25113, #25114, #25489, #25555, #25735, #25915 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #24999, #25000, #25033, #25036, #25057, #25123, #25196, #25197, #25198, #25199, #25200, #25201, #25203, #25205, #25208, #25209, #25210, #25212, #25213, #25214, #25215, #25216, #25218, #25219, #25220, #25221, #25222, #25223, #25224, #25317, #25318, #25319, #25332, #25333, #25334, #25338, #25339, #25340, #25341, #25342, #25343, #25345, #25346, #25347, #25348, #25349, #25350, #25351, #25352, #25353, #25355, #25356, #25359, #25360, #25361, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25395, #25396, #25397, #25398, #25399, #25400, #25401, #25402, #25403, #25404, #25405, #25406, #25408, #25410, #25411, #25412, #25413, #25414, #25415, #25416, #25429, #25430, #25431, #25434, #25436, #25437, #25438, #25439, #25441, #25449, #25451, #25518, #25519, #25520, #25521, #25522, #25526, #25562, #25563, #25564, #25594, #25595, #25597, #25623, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25645, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25655, #25656, #25657, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25670, #25671, #25673, #25674, #25731, #25732, #25765, #25766, #25770, #25771, #25772, #25778, #25779, #25780, #25783, #25785, #25789, #25790, #25791, #25794, #25813, #25848, #25892, #25893, #25894, #25895 | condizione ridondante × 161; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25746, #25749, #25796, #25797, #25860, #25861, #25862, #25865 | condizione ridondante × 16; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25858 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.5) [RHS<=1]` | #25004, #25149, #25369, #25513, #25863, #25884 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25100, #25473, #25545, #25565, #25566, #25688, #25878, #25885 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25016, #25049, #25078, #25081, #25174, #25179, #25191, #25225, #25300, #25354, #25582, #25587, #25589, #25889 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25774 `Ba <- (K<=0.1, Mg<=1.5, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25185, #25733, #25824, #25825, #25827 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026, #25428 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25027, #25065, #25066, #25067, #25128, #25130, #25131, #25132, #25138, #25139, #25140, #25154, #25252, #25371, #25373, #25426, #25427, #25504, #25685, #25868, #25872, #25873, #25875, #25876 | condizione ridondante × 24 |
| RHS=Ba, soglia 1 | #25028 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #25086, #25161, #25793, #25897 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25029, #25277 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25032 `Ba <- (Ca<=2, Mg<=1.5, Na<=1, Si<=0.1) [RHS<=1]` | #25581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25073, #25188, #25190, #25584 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25035 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #25814 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25274 `Ba <- (K<=0.4, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25290, #25927, #25929, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25461, #25831 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25448 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25042, #25043, #25320, #25321 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25044, #25088, #25089, #25090, #25124, #25167, #25168, #25169, #25172, #25180, #25326, #25433, #25462, #25464, #25525, #25585, #25661, #25902, #25903, #25904, #25939, #25940 | condizione ridondante × 22 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25050, #25193, #25357, #25358, #25365, #25419, #25527, #25675, #25795 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25335, #25432, #25523, #25750 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25571 `Ba <- (Al<=0.4, K<=1.3, Na<=0.6, Si<=0.2) [RHS<=1]` | #25052, #25075, #25087, #25093, #25166, #25176, #25181, #25183, #25574, #25590, #25810, #25898, #25901 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25054, #25091, #25092, #25160, #25162, #25175, #25308, #25524 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #25061, #25062, #25063, #25135, #25260, #25475 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25064, #25236, #25502, #25506, #25850, #25871 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25261 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.2) [RHS<=1]` | #25070, #25531 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25930 `Ba <- (Al<=0.8, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25287, #25935, #25936, #25937 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25074 `Ba <- (Al<=1, K<=1.3, Na<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #25230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25719, #25815 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25101 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #25257, #25469, #25494 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25103, #25250, #25491, #25888 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25243, #25484, #25485, #25613 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25482, #25615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25110, #25242, #25458, #25510, #25680, #25714, #25854, #25857, #25874 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25112 `Ba <- (Al<=0.8, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25886 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25159, #25425 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25133, #25152, #25505, #25686, #25869, #25870 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25424, #25570, #25808, #25809 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25145 `Ba <- (Ca<=3, ID<=15, K<=0.1, Type<=0) [RHS<=1]` | #25294, #25739 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25498, #25610, #25924 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25156, #25235, #25503, #25514, #25629, #25709, #25852 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25575 `Ba <- (Al<=1.3, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25164, #25177 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25452, #25826 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25418, #25786 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25194 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.5) [RHS<=1]` | #25572, #25762 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25227 `Ba <- (Al<=0.3, Mg<=1.5, Na<=1, Si<=0.9, Type<=0) [RHS<=1]` | #25304, #25305, #25306 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25231 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #25246, #25256 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372, #25529 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25251, #25839 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25255 `Ba <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #25474, #25480, #25568 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25828 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25279 `Ba <- (K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25284, #25285, #25302, #25309 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25282, #25466, #25604, #25609 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25787 `Ba <- (Ca<=2, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #25312, #25624 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25625 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25313, #25730, #25818 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25315 `Ba <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25328, #25445, #25446, #25631, #25834, #25845, #25906 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25366, #25528, #25799, #25867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25553 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #25463, #25588, #25761, #25763, #25821 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25486 `Ba <- (Al<=0.6, ID<=10, Na<=0.8, Si<=0.3) [RHS<=1]` | #25532, #25805 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25676 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #25495, #25496 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25500, #25837, #25849 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25707, #25838, #25851, #25853 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25718 `Ba <- (K<=1.3, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1]` | #25727 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25812 `Ba <- (Ca<=2, K<=1.3, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #25899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25946 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #25950, #25951, #25952, #25967, #25981, #26029, #26055, #26058, #26061, #26084, #26103, #26105, #26114, #26121, #26159, #26178, #26183, #26232, #26237, #26246, #26249, #26250, #26251, #26254, #26264 | condizione ridondante × 25 |
| RHS=Ba, soglia 0 | #26242 `Ba <- (Al<=0.3, ID<=13, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26243 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0]` | #25953, #26032, #26106, #26231 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25987, #25992, #25993, #25997, #26002, #26019, #26025, #26031, #26042, #26046, #26047, #26048, #26049, #26050, #26073, #26176, #26182, #26219, #26267, #26271 | condizione ridondante × 21 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #25966, #26010, #26071, #26117, #26118, #26126, #26130, #26147 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26081, #26128, #26145 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26167 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26227 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #25995, #25996, #26020, #26021, #26022, #26023, #26024, #26035, #26036, #26037, #26038, #26039, #26063, #26064, #26065, #26066, #26067, #26068, #26101, #26108, #26109, #26110, #26111, #26160, #26161, #26162, #26163, #26164, #26165, #26166, #26168, #26169, #26170, #26171, #26184, #26185, #26186, #26187, #26188, #26189, #26221, #26222, #26223, #26259, #26261, #26262, #26265, #26266 | condizione ridondante × 48 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260, #26269 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26028, #26034, #26054, #26057, #26059, #26060, #26099, #26102, #26157, #26158 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26040 `Ba <- (Al<=0.2, ID<=15, K<=1.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #26100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26080 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #26127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26115 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5) [RHS<=0]` | #26146 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #26281 `Fe <- (Type<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26279 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26469, #26470, #26577 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26424 `Fe <- (Al<=0.7, ID<=3, K<=0.7) [RHS<=0]` | #26285, #26342 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26326 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #26295, #26314, #26330, #26331 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26574 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #26298, #26510, #26537 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26379, #26405, #26441 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26562, #26593 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26446 `Fe <- (Al<=0.2, Mg<=1.4, Na<=1.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26329, #26371, #26406, #26414, #26419, #26425, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 12; sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26338, #26460, #26513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26305, #26613 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26578 `Fe <- (Al<=0.5, ID<=15, K<=0.7, Si<=0.4) [RHS<=0]` | #26312, #26351, #26427, #26452 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #26327, #26332 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26318, #26319, #26344, #26354, #26357, #26374, #26384, #26407, #26529, #26535, #26540 | condizione ridondante × 11 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26321, #26385, #26503, #26504 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26334 `Fe <- (Al<=0.7, Mg<=1.5, Si<=0) [RHS<=0]` | #26440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26335 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26387, #26468, #26473, #26483, #26567 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26396 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26516 `Fe <- (ID<=8, Mg<=0.5, Na<=1.5) [RHS<=0]` | #26340, #26498, #26500 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26353, #26356, #26373, #26377, #26386, #26404, #26420, #26436, #26531, #26539, #26560, #26564, #26565, #26589, #26590, #26591, #26592 | condizione ridondante × 18 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26496 `Fe <- (ID<=7, K<=0.7, Mg<=1.5) [RHS<=0]` | #26346, #26426, #26461, #26471, #26536, #26556 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26582 `Fe <- (Al<=0.5, ID<=9, K<=0.7, Si<=0.7) [RHS<=0]` | #26347, #26348, #26350, #26370, #26428, #26431 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26365, #26548, #26549, #26575 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26367 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26368, #26451 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26499 `Fe <- (ID<=15, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26372, #26490 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26376, #26474, #26505, #26506, #26507, #26568 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26381, #26392, #26421, #26573 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26390 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.4, Si<=1.5) [RHS<=0]` | #26388, #26416, #26525, #26530, #26532 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26389, #26448, #26559, #26566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26398, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26408 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #26485 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26520 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26417 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26603 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #26432 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26605 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #26433 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437, #26527 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509, #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26450, #26571, #26597 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26459, #26551, #26553, #26581 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26458, #26462, #26552, #26579, #26580 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26511, #26543, #26545 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26542, #26544 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26557 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #26518, #26546, #26547, #26555, #26614 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26624 `Type <- (RI<=1.5) [RHS<=6]` | #26619, #26621, #26622, #26623, #26625, #26626 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26639, #26640, #26642, #26643, #26645 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26648, #26649, #26652, #26658, #26661, #26666 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26675 `Type <- (ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #26768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26689, #26692, #26698, #26705, #26717, #26718, #26720, #26737, #26743, #26754, #26755, #26756, #26758, #26759 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26764 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26774, #26898, #26961 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26921 `Type <- (ID<=3, K<=1, Mg<=1.5) [RHS<=1]` | #26775, #26899, #26939, #26943, #27018 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26924, #27085 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #27073 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #26777, #26966, #26982, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972, #27074 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26779 `Type <- (Al<=1.5, ID<=2, Na<=1.4) [RHS<=1]` | #26980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26780 `Type <- (Al<=1.5, ID<=3, Na<=0.8) [RHS<=1]` | #26983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26786, #26860, #26870, #26960, #26986, #27017, #27032, #27035, #27053, #27057, #27110 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26801, #26969, #26973, #26984, #26999, #27059, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26787, #26861, #27060, #27082 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26864 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26844 `Type <- (Ba<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26789, #26790, #26855, #26858 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #26791, #26792, #27020, #27109 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #26926, #26987, #27105 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26795 `Type <- (Al<=0.7, ID<=15, Mg<=1.4, Na<=0.8, Si<=0.9) [RHS<=1]` | #26796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26885 `Type <- (ID<=1, K<=1.3) [RHS<=1]` | #26797, #26850, #26912, #27050 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26859, #27000, #27086 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26934 `Type <- (Al<=1.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26807, #26823, #26834, #26854 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26872, #26873, #26887, #26992, #26993, #27046 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26809 `Type <- (Ca<=2, ID<=15, Mg<=1.1, Na<=0.5) [RHS<=1]` | #26811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26810 `Type <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26817, #26822, #26931 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26857, #26936 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #27093 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #26818, #26997, #27003, #27079, #27092 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27094 `Type <- (ID<=9, Na<=0.6, Si<=0.2) [RHS<=1]` | #26819 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26829, #26878, #26896, #26958 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #26831, #27004, #27080 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26832, #26837, #26880, #26881, #26911, #26920, #26929, #26933, #26935, #26942, #26947, #26948, #26949, #26954, #27012, #27015, #27016, #27026 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26970 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #26835 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26838, #27033 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26900, #26944, #26975, #27005, #27040, #27081, #27102 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #27031, #27043 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26842 `Type <- (ID<=10, K<=0, Si<=0) [RHS<=1]` | #26867, #26903, #26906, #26976, #26998, #27008, #27009, #27041, #27044, #27100, #27107, #27112 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26930 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #26847, #26989, #27065 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26981 `Type <- (Ba<=1, ID<=7, Na<=0.5) [RHS<=1]` | #26853 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #26871, #27038, #27061, #27084 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #27029, #27087, #27108 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26907 `Type <- (Ba<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #26908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26922, #26923 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26917, #26918, #27023, #27025, #27067, #27069, #27070 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26932, #27021 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26957, #26963, #26968, #26971, #26995, #27006, #27075 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26964, #27071, #27088 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26965 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #27007, #27072, #27099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26988, #26991 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27103 `Type <- (Al<=0.4, Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #27028, #27034 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27410 `Type <- (ID<=1, Na<=0.7, Si<=1.4) [RHS<=0]` | #27113, #27152, #27253, #27313, #27316, #27321, #27336, #27346, #27392, #27402, #27423, #27436 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27131, #27134, #27139, #27142, #27156, #27160, #27273, #27317, #27412, #27438 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27117, #27318, #27413, #27416, #27439 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27281 `Type <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0]` | #27119, #27320, #27415, #27441 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #27184 `Type <- (ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #27120, #27287, #27382 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27121 `Type <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #27242, #27289, #27384 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27173 `Type <- (Al<=0, ID<=7, K<=0, Na<=1.5) [RHS<=0]` | #27122, #27128, #27178, #27179, #27217, #27225, #27226, #27231, #27232, #27233, #27236, #27238, #27240, #27243, #27246, #27247, #27288, #27302, #27305, #27308, #27328, #27394, #27397, #27401, #27418, #27422, #27435 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Type, soglia 0 | #27161 `Type <- (ID<=8, K<=0, Si<=0) [RHS<=0]` | #27123, #27241, #27293, #27304, #27339, #27362, #27385, #27398, #27443 | condizione ridondante × 9 |
| RHS=Type, soglia 0 | #27162 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #27124, #27125, #27126, #27136, #27137, #27144, #27168, #27169, #27183, #27188, #27195, #27196, #27200, #27202, #27210, #27212, #27260, #27261, #27262, #27303, #27310, #27348, #27366, #27367, #27368, #27371, #27372, #27386, #27400, #27444 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27157, #27268 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27319 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #27130, #27135, #27145, #27180, #27264, #27275, #27352 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27133, #27147, #27269 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27148 `Type <- (ID<=3, Mg<=0, Na<=0.7, Si<=1) [RHS<=0]` | #27189, #27197, #27276 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27150, #27219 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27151 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27381 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27254, #27425, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27154 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27228 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27426 `Type <- (Al<=0.8, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #27155, #27255 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27158, #27165, #27256, #27311, #27391, #27431 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27159, #27430 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27163, #27214, #27216, #27286, #27378 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27176 `Type <- (Al<=0.2, ID<=8, K<=0, Na<=0.1) [RHS<=0]` | #27258, #27259, #27331, #27332, #27333, #27334, #27342, #27343, #27344, #27345, #27357, #27358, #27359, #27364, #27379, #27380, #27383 | condizione ridondante × 17 |
| RHS=Type, soglia 0 | #27185 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27294 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27309, #27387, #27388 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27187 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #27389 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27193 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=0]` | #27206, #27208, #27249, #27250 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27194 `Type <- (Ca<=1, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #27292, #27296 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27198 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27248, #27295 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27199, #27306, #27307, #27347, #27350, #27399, #27434 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27218 `Type <- (Al<=0.6, ID<=14, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27203, #27205, #27207, #27283, #27291, #27312, #27374 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27213, #27221, #27284, #27285, #27297 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27420 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27220, #27299 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27222 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #27373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27234 `Type <- (Al<=0.6, ID<=12, K<=0, Mg<=0, Na<=0.3) [RHS<=0]` | #27290, #27376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27235 `Type <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27355, #27365 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27239 `Type <- (Al<=0.2, ID<=7, K<=0, Na<=0.7, Si<=0.2) [RHS<=0]` | #27244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27271 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27270, #27272, #27274 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27278 `Type <- (ID<=1, Mg<=1, Na<=0.7) [RHS<=0]` | #27325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27437 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #27279, #27315 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27335, #27409, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27338, #27349 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16487 | `Ca <- (Si<=1.5) [RHS<=10]` | 1862 |
| 16489 | `Ca <- (Ba<=0) [RHS<=10]` | 1641 |

Copertura: Cov(A→B) = 76.93%, Cov(B→A) = 89.63%; il minimo è 76.93%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 11817 regole riduce il termine quadratico di circa **5.4 volte** ((27445/11817)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6430 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_5/soglia_15/rfd_potate_glass_86_5_soglia_15.csv`
