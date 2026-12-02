# Potatura semantica delle RFD — glass_43_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_43_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 15211 |
| RFD rimosse | 12234 |
| Riduzione | 44.6% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 15211 |
| Cluster con più di una RFD | 2921 |
| Cluster da una sola RFD | 12290 |
| RFD con donor set vuoto (non fuse) | 10957 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.26x |

## Lettura del risultato

La riduzione è 44.6% (12234 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2921 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Al, soglia RHS=1.5. Cluster di 7 regole; rappresentante scelta: #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4639 | `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | 3 | 269 | 0.1724 | 0.0000 | **rappresentante** |
| 4641 | `Al <- (K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | 3 | 237 | 0.7207 | 0.1190 | sbilanciata (somma distanze 0.7207 contro 0.1724) |
| 4676 | `Al <- (Ba<=1, K<=1.5, Na<=0.6, Type<=0) [RHS<=1.5]` | 4 | 269 | 0.1724 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4676 ha 4 attributi LHS contro 3 di #4639, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 34 regole; rappresentante scelta: #17637 `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17337 | `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | 4 | 115 | 4.4183 | 0.1473 | sbilanciata (somma distanze 4.4183 contro 2.2906) |
| 17358 | `Ca <- (Al<=0.9, K<=0.4, Mg<=1.5, Si<=1.5) [RHS<=4]` | 4 | 118 | 4.2075 | 0.1382 | sbilanciata (somma distanze 4.2075 contro 2.2906) |
| 17636 | `Ca <- (Ba<=2, Mg<=1.5, Si<=1.4, Type<=1) [RHS<=4]` | 4 | 118 | 3.5916 | 0.1077 | sbilanciata (somma distanze 3.5916 contro 2.2906) |
| 17637 | `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]` | 4 | 130 | 2.2906 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17637 ha la somma di distanze minima (2.2906). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17337 (4.4183). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #53, #105, #349, #352 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #235 `Na <- (Ca<=0, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.5]` | #19, #20, #21, #27, #29, #35, #37, #56, #57, #62, #63, #64, #65, #67, #69, #70, #72, #74, #75, #76, #77, #78, #79, #80, #81, #84, #85, #86, #90, #91, #92, #116, #117, #118, #119, #120, #121, #123, #124, #125, #126, #127, #128, #129, #130, #187, #188, #189, #190, #191, #192, #195, #238, #240, #311, #360, #361, #367, #368 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #23, #32, #33, #34, #38, #321, #379, #380, #381 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #26, #108, #110, #375, #377, #383 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #36, #88, #94, #96, #98, #363 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #39, #40, #42, #43, #44, #136, #138, #140 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #259 `Na <- (Ca<=1, ID<=7, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #46, #178, #286 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #373 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #55 `Na <- (ID<=1, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.5]` | #83, #355 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #61, #68, #115, #320 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #71, #114 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #89, #147, #308 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #265, #267, #372 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #242, #291 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #329 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #302 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #106, #304, #307 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #109, #301, #305, #309 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #135, #162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #139, #272, #274, #284 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #224, #228 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #151 `Na <- (Al<=0.4, Ca<=1, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #269, #270, #277, #278 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #276 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #347 `Na <- (Al<=0.2, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1.5]` | #160, #161 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #170 `Na <- (Al<=0.7, Ca<=2, ID<=15, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #177, #204, #245, #249, #250 | sbilanciata × 6 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #164, #165, #247 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253, #350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #173 `Na <- (Al<=0.8, Ca<=1, ID<=6, Mg<=0.3, Si<=1) [RHS<=1.5]` | #256, #273, #285 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #254 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #340 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #212 `Na <- (Al<=0, K<=0, Si<=1.4, Type<=1) [RHS<=1.5]` | #237, #312 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #214 `Na <- (Ca<=4, ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.5]` | #243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #217 `Na <- (Al<=0.3, K<=0, Si<=0) [RHS<=1.5]` | #298 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #356 `Na <- (Al<=0.9, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.5]` | #241, #357 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #258 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #358 `Na <- (Ba<=2, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553, #610, #661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #483, #541, #551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #398 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0) [RHS<=1.4]` | #405, #692 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #409 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.4]` | #407, #410, #414, #440 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #447 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0, Si<=1) [RHS<=1.4]` | #408 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #415, #561, #562, #563, #612, #613, #614, #622 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #468, #598, #599, #694, #702 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #427 `Na <- (Al<=0.1, Ca<=2, Fe<=0, ID<=15, K<=0) [RHS<=1.4]` | #443, #520 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510, #550, #552 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #544 `Na <- (Al<=0.8, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #433, #434, #470, #490 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436, #645 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #437 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #439, #442, #475, #481 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #446, #448, #495, #496 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #542, #554 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #464 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=1, Type<=0) [RHS<=1.4]` | #465, #466, #515, #516, #517, #536, #539, #580, #582, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #492, #494 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #477 `Na <- (Al<=0.7, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #476, #487, #488 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #680 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #513, #514, #581, #690, #696, #703 | condizione ridondante × 7 |
| RHS=Na, soglia 1.4 | #518 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #523 `Na <- (ID<=15, Mg<=1.3, Si<=0) [RHS<=1.4]` | #567, #588, #671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #529, #531, #535 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #584 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=1) [RHS<=1.4]` | #528 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #534 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #530, #532 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #533, #574, #578 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #564 `Na <- (Al<=0, Ca<=3, K<=0.1, Si<=0.1) [RHS<=1.4]` | #601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #665 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #597, #605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #573, #670 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #576 `Na <- (Al<=0.5, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #689, #695, #700 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #686 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #619, #632, #634 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #631 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #674, #675 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687, #688, #693, #697 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #732, #797, #799, #856, #874, #909, #930, #990 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #709, #710, #846, #974 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #719, #783 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #720, #721, #722, #737, #749, #750 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #723, #784, #787 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #724, #852, #922, #938, #947, #954, #979, #980, #1005 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #839 `Na <- (Al<=0.7, ID<=15, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=1.3]` | #726, #785, #800, #837, #848, #870 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #736 `Na <- (Ca<=1, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #745, #801, #832 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836, #845 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #747, #831, #850 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #748, #844 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #950 `Na <- (Al<=0.5, ID<=15, Mg<=0, Si<=0.3) [RHS<=1.3]` | #753, #774, #847, #851, #941, #943, #945 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #757, #758, #759, #760, #762, #764, #789, #794, #803, #805, #806, #807, #811, #879, #897, #899, #958, #963, #985 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #775, #780 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #825, #827, #835, #869, #939, #1004 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #786 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #951, #978 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #889, #901, #1015, #1029, #1039 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #795 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #928, #961, #968, #988, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #802, #1006, #1007, #1008, #1026, #1027, #1032, #1033 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #808, #813, #815, #818, #819 | sbilanciata × 5 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #814, #820, #821 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #816, #892, #894 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867, #868 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #826 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #828 `Na <- (Al<=0.2, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #829 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=1.1) [RHS<=1.3]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #830 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #860 `Na <- (Al<=0, Ca<=3, K<=0, Si<=0.7) [RHS<=1.3]` | #934, #987, #994 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971, #989, #1023, #1024 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #878, #887, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013, #1030 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #885, #1035 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #915 `Na <- (Al<=0.1, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #924 `Na <- (Al<=0.1, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #962, #996 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #936, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #1038 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1011, #1025, #1028 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1046, #1065, #1082, #1083, #1174, #1214, #1225, #1230, #1248, #1258, #1265 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1081 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1060, #1061, #1070, #1071, #1131, #1132, #1146, #1149, #1165, #1170 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1094 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #1062, #1063, #1125, #1126 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1191, #1244, #1257, #1276, #1344, #1345 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1187, #1293 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1156, #1183, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1312 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1074, #1311 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1075, #1243, #1306, #1343 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1144, #1169, #1185, #1307 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1079 `Na <- (ID<=15, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1085 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1088, #1168 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1090, #1145, #1159, #1164, #1281, #1285, #1302, #1303, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1091, #1099, #1173, #1182, #1213, #1254, #1260, #1261, #1332 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1093 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1124 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1157 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1331 `Na <- (Ca<=3, ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1105, #1118, #1119, #1148, #1330 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1245, #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1249, #1255, #1266 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1162 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1127, #1128 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1130 `Na <- (Ca<=1, ID<=3, K<=0, Mg<=1.5) [RHS<=1.2]` | #1147, #1166 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1208, #1235, #1318, #1320, #1338, #1353 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1143 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #1200, #1201, #1210, #1215, #1236, #1319, #1322, #1337, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1179 `Na <- (Al<=0, Ca<=3, K<=0, Si<=0.5) [RHS<=1.2]` | #1224, #1237, #1238, #1316, #1334, #1347, #1348, #1350, #1351 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1317, #1333 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1205, #1207, #1352 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1212, #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1220 `Na <- (Al<=0, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=1.2]` | #1329, #1336, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1223 `Na <- (Al<=0.1, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.2]` | #1240, #1270, #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1232 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #1262 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1340 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #1349 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1361, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 8 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1450 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.5) [RHS<=1.1]` | #1362, #1453 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1421 `Na <- (Al<=0.4, Ca<=4, ID<=14, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1363, #1422, #1423 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1378 `Na <- (Al<=0.1, K<=0, Si<=0) [RHS<=1.1]` | #1366, #1380, #1385, #1391, #1393, #1397, #1398, #1403, #1426, #1430, #1431, #1435, #1445, #1465, #1470, #1473, #1474, #1478, #1480, #1482, #1483 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 8 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1481 `Na <- (ID<=15, Mg<=0, Si<=0.1) [RHS<=1.1]` | #1389 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1410, #1446, #1447, #1449, #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1490, #1500, #1518, #1520, #1535 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1526 `Na <- (ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #1491, #1496, #1497, #1531, #1533, #1537 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1494, #1501, #1508, #1512, #1514, #1522, #1525, #1529, #1530, #1536, #1538, #1539, #1542, #1547 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1534 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1521 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1557, #1558, #1564 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1576 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #1556, #1560, #1585, #1588, #1589 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1579, #1592, #1594, #1608 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 0.9 | #1568 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1590 `Na <- (Al<=0.5, ID<=4, K<=0.3, Si<=0.1) [RHS<=0.9]` | #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1611 `Na <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=0.9]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1613 `Na <- (Al<=0.4, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0.8]` | #1659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1651 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #1619 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1621, #1631, #1646 | condizione ridondante × 3 |
| RHS=Na, soglia 0.7 | #1688 `Na <- (Al<=0.1, ID<=8, Si<=0) [RHS<=0.7]` | #1662, #1663, #1664, #1681, #1682, #1686, #1697, #1698 | condizione ridondante × 8 |
| RHS=Na, soglia 0.6 | #1721 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #1703, #1704, #1705, #1706, #1707, #1708, #1709, #1712, #1725, #1734, #1735, #1737, #1741, #1742, #1745, #1747, #1756, #1758 | condizione ridondante × 18 |
| RHS=Na, soglia 0.5 | #1765 `Na <- (Al<=0.1, ID<=9, K<=0.1, Mg<=0.1, Si<=0) [RHS<=0.5]` | #1766, #1767, #1769, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.4 | #1800 `Na <- (Al<=0.1, ID<=11, Mg<=0, Si<=0) [RHS<=0.4]` | #1798 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #1820 `Na <- (Al<=0.1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #1811 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1887 `Mg <- (Al<=0.3, Ba<=0, ID<=3, K<=0.2, Si<=0.2) [RHS<=1.5]` | #1826, #1890, #1893, #1940, #2012, #2071, #2100, #2103 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1828, #1836, #1874, #1958, #1966, #2018, #2075, #2118, #2124, #2125, #2136 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.5 | #1829 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #1832, #2030, #2082, #2088, #2095 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1841, #1855, #1856, #1867, #1873, #1889, #1894, #1916, #1931, #1933, #1942, #1944, #2009, #2113 | condizione ridondante × 14 |
| RHS=Mg, soglia 1.5 | #2041 `Mg <- (Al<=0, ID<=9, K<=0.2, Na<=0.8) [RHS<=1.5]` | #1863, #2003, #2010, #2043, #2060, #2128, #2129, #2130, #2131 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915, #2014, #2069, #2070 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #1918, #1926, #1929, #1930, #2017, #2045, #2046, #2062, #2063, #2064 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1952 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #1972, #1994 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1956, #1974, #1984, #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2119 `Mg <- (Al<=0.5, Ca<=2, ID<=2, K<=0) [RHS<=1.5]` | #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2229 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2148, #2168, #2252 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2154, #2213 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2166, #2273 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2167, #2284 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2173 `Mg <- (Al<=0.1, ID<=2, Na<=1, Type<=0) [RHS<=1.4]` | #2218, #2228, #2261 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2221 `Mg <- (Al<=0.1, ID<=2, Na<=1.5, Si<=0.8) [RHS<=1.4]` | #2177, #2188 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2178 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2217 `Mg <- (Al<=0, ID<=5, Na<=1.5, Si<=1.1) [RHS<=1.4]` | #2179, #2193, #2219, #2224, #2242, #2245, #2254, #2283 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.4 | #2220 `Mg <- (Al<=0, ID<=9, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #2180, #2243, #2246, #2255 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2181 `Mg <- (Al<=0, Ca<=2, ID<=10, Na<=1.5, Si<=0.7) [RHS<=1.4]` | #2225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2480, #2487, #2493 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2336 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=1.2, Type<=2) [RHS<=1.3]` | #2339, #2545 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2430 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1.3]` | #2432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2445, #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2455 `Mg <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=1.1) [RHS<=1.3]` | #2536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2485, #2503, #2557, #2612 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2610 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.9) [RHS<=1.3]` | #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2684, #2685 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2974 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #2976, #3023, #3059 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #3055 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2981 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3210 `Mg <- (Al<=0, Ca<=1, ID<=15, Na<=1, Si<=1.1) [RHS<=0.9]` | #3230, #3403, #3406, #3407, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3656, #3680, #3737, #3741 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3679, #3716, #3717, #3721, #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530, #3591, #3647, #3651, #3674, #3707, #3743 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3558, #3616, #3646, #3722, #3747 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3813 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #3810, #3848, #3849, #3869, #3895, #3897, #3898 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.7 | #3812 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #3830, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4791, #4821 | condizione ridondante × 13 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4627 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4621, #4622, #4626, #4650, #4659, #4686, #4695, #4711, #4724, #4740, #4753, #4756, #4765, #4790, #4798, #4823, #4825 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4628, #4799 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4654 `Al <- (Ca<=3, ID<=6, Mg<=0.6) [RHS<=1.5]` | #4598, #4716 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4715 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4656 `Al <- (Ca<=3, ID<=1, Mg<=1) [RHS<=1.5]` | #4602, #4653, #4712, #4751 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4603 `Al <- (Ca<=5, ID<=7, Mg<=0.8, Na<=0.4) [RHS<=1.5]` | #4713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4719, #4729, #4732, #4734, #4736, #4747, #4748, #4813 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4807 `Al <- (Ba<=0, Ca<=3, K<=0.5, Type<=0) [RHS<=1.5]` | #4610, #4677, #4678, #4694, #4731, #4749, #4761 | sbilanciata × 7 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4611, #4632, #4633, #4670, #4671, #4779, #4794, #4808, #4828 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4623, #4682, #4683, #4720, #4726, #4730, #4814 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4667 `Al <- (Ba<=1, ID<=7, Na<=0.3) [RHS<=1.5]` | #4615, #4762 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4618, #4697, #4723, #4752, #4755, #4816 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4619, #4635, #4704, #4725, #4745, #4809, #4815 | condizione ridondante × 7 |
| RHS=Al, soglia 1.5 | #4624 `Al <- (Ba<=0, Ca<=1, ID<=8, Mg<=1.5) [RHS<=1.5]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4738, #4782 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4702 `Al <- (Ba<=0, Ca<=1, K<=0.6, Si<=0.6, Type<=1) [RHS<=1.5]` | #4631, #4703 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4636 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4637, #4780 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4641, #4676, #4699, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4642 `Al <- (ID<=15, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4685 `Al <- (Ca<=4, ID<=15, Na<=0.7, Type<=0) [RHS<=1.5]` | #4643, #4672, #4684, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4644, #4687, #4787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4722 `Al <- (Ba<=0, ID<=8, K<=1.5, Na<=0.7) [RHS<=1.5]` | #4645, #4658 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4675 `Al <- (Ca<=1, ID<=14, Si<=1) [RHS<=1.5]` | #4824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4788 `Al <- (Ca<=3, ID<=4, Type<=0) [RHS<=1.5]` | #4690 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4757 `Al <- (Ca<=0, K<=0, Na<=0.5, Type<=3) [RHS<=1.5]` | #4698, #4826 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4701, #4742, #4773, #4789 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4705, #4812 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4710 `Al <- (ID<=7, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4766, #4819 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4714 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4735 `Al <- (Ca<=3, ID<=15, K<=1.5, Mg<=1.5, Type<=0) [RHS<=1.5]` | #4739, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4847, #4859, #4860, #4905 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4880 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4843 `Al <- (K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1.4]` | #4947 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4849 `Al <- (Ca<=3, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.4]` | #4881, #4919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4927 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4941 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4955 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4875 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.4]` | #4945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4916 `Al <- (Ba<=0, Ca<=0, Na<=1.3, Si<=0.3) [RHS<=1.4]` | #4876, #4930 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4934 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4877 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4895 `Al <- (ID<=15, K<=1.5, Na<=0) [RHS<=1.4]` | #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4912 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.8) [RHS<=1.4]` | #4943 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4944 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4917 `Al <- (Ba<=1, Ca<=1, Na<=0, Si<=1.1) [RHS<=1.4]` | #4946 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4940 `Al <- (Ba<=0, Ca<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4956 `Al <- (Ba<=0, Ca<=0, K<=0.5, Si<=0.3, Type<=4) [RHS<=1.3]` | #4962, #5076, #5081 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5068 `Al <- (Ba<=0, Ca<=0, Si<=0.3, Type<=3) [RHS<=1.3]` | #4957, #4968, #5003, #5009, #5044 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4959, #4970, #5004, #5037, #5066, #5077 | condizione ridondante × 7 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #4978, #4993, #5016, #5031, #5042 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4988, #4990, #5065, #5086, #5088 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #4971 `Al <- (Ba<=2, ID<=7, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5064 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #4974, #5012, #5017, #5041, #5046, #5090 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.3 | #4983 `Al <- (Ba<=0, K<=0.9, Na<=0, Si<=1.5) [RHS<=1.3]` | #4975, #4976, #4987, #5013, #5045, #5063, #5092 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5061 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5026 `Al <- (Ca<=0, Na<=0.3, Type<=1) [RHS<=1.3]` | #4985, #4992, #5005, #5034, #5053, #5075 | condizione ridondante × 6 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #5027, #5056 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4997 `Al <- (Ca<=1, K<=0.4, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #5035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4998 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.4) [RHS<=1.3]` | #5000, #5082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5002, #5038, #5062, #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5033 `Al <- (Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.3]` | #5007, #5089 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5029 `Al <- (Ba<=1, ID<=2, Na<=0.3) [RHS<=1.3]` | #5022, #5058 | sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5052 `Al <- (Ba<=0, Ca<=0, Na<=1.5, Si<=0.1) [RHS<=1.3]` | #5067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5055 `Al <- (Ba<=0, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.3]` | #5078 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5084 `Al <- (Ba<=0, Ca<=0, K<=0, Na<=0.3, Si<=1.2) [RHS<=1.3]` | #5087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5231, #5233, #5234 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5146, #5181, #5187 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5143 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.3, Type<=2) [RHS<=1.2]` | #5101, #5124 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5107 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5102, #5105, #5200 | sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5103 `Al <- (Ba<=1, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5104 `Al <- (Ca<=0, Mg<=1.5, Na<=1.2, Si<=0.3) [RHS<=1.2]` | #5122 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5108 `Al <- (Ca<=1, Mg<=1.4, Na<=0.3, Si<=1.1) [RHS<=1.2]` | #5125 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223, #5247 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5110 `Al <- (Ca<=0, Mg<=1.4, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5123, #5126, #5184, #5224, #5226 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5111 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5112 `Al <- (Ca<=2, Mg<=0.5, Na<=0, Si<=0.2) [RHS<=1.2]` | #5172, #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5159, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5219, #5248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5174, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5133, #5134, #5157, #5190, #5191, #5238, #5239 | condizione ridondante × 8 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5135 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5193, #5210 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5154, #5162, #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5166 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=1.1, Type<=3) [RHS<=1.2]` | #5192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5211 `Al <- (Ca<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5167, #5168 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5232 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #5176 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5244 `Al <- (Ba<=0, Ca<=0, K<=0.5, Na<=0.2, Si<=1.5) [RHS<=1.2]` | #5250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5252 `Al <- (ID<=8, Si<=0.1) [RHS<=1.1]` | #5335 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5304, #5309, #5398, #5401, #5403, #5414, #5463, #5465, #5506 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5254 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1.1]` | #5324, #5325, #5342 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5308 `Al <- (ID<=2, K<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5256, #5343 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5413, #5454, #5510 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5347, #5423, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5260, #5286, #5299 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5275, #5405, #5444, #5482, #5485, #5490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5283, #5387, #5389, #5443, #5483, #5484 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5269 `Al <- (Ba<=0, Ca<=0, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5263, #5276, #5281, #5388, #5406, #5424, #5494 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5307, #5349 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5271 `Al <- (Ca<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=1.1]` | #5290, #5294, #5393, #5523 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5280 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5295, #5312, #5333, #5390, #5527 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5282 `Al <- (Ca<=0, Mg<=1.4, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5338, #5380, #5385, #5395, #5396, #5492 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5288 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #5297, #5358 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5346, #5379, #5422 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5486, #5487, #5491, #5493 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5420 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=1, Type<=4) [RHS<=1.1]` | #5298, #5359 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5433 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5426 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5473 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5303, #5375, #5416, #5448, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5305, #5442, #5456, #5459, #5508 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5310, #5411, #5415, #5509 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5348, #5429, #5445 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5331, #5355, #5370, #5371, #5373, #5404, #5407, #5438, #5439, #5469, #5470 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5377, #5462, #5500 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5365, #5378, #5382, #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5386, #5392 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5499 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5409, #5417, #5432, #5449, #5478, #5481, #5502 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5435 `Al <- (Ca<=0, Mg<=1.5, Si<=0.4, Type<=1) [RHS<=1.1]` | #5503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5436 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5599 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #5530, #5675, #5722, #5800, #5808, #5811, #5819, #5842, #5861 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5600, #5685, #5818, #5841, #5862 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5646, #5653, #5654, #5723, #5843 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5651, #5652, #5695, #5719, #5731, #5769, #5789, #5790, #5865 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5650 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5536, #5683, #5857 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5637, #5640, #5655, #5656, #5780, #5784, #5786, #5891, #5893 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5538 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5771 `Al <- (Na<=0.1, Si<=0) [RHS<=1]` | #5540, #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5801 `Al <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5681, #5682, #5798, #5825 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5542, #5546, #5578, #5614, #5620, #5644, #5666, #5668, #5735, #5736, #5737, #5747, #5775, #5805, #5836 | condizione ridondante × 15 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5645, #5860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5639 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #5545, #5570, #5582, #5671, #5672, #5686, #5687, #5700, #5740, #5776, #5840 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5684 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5713, #5753, #5782 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5552 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5593, #5610, #5679, #5754, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5705 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5563, #5579, #5590, #5706, #5741, #5774, #5831, #5833, #5878, #5880 | condizione ridondante × 11 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5572 `Al <- (Ba<=0, Ca<=0, K<=0.2, Si<=0.1) [RHS<=1]` | #5630, #5832 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5829, #5849 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5632 `Al <- (Ca<=0, K<=0, Mg<=1.4, Si<=0.6) [RHS<=1]` | #5576, #5703, #5707, #5709 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5580, #5748 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5680, #5690, #5691, #5760, #5761 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5871 `Al <- (Ba<=1, ID<=6, Na<=0.7, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5815, #5863, #5872 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5664, #5678, #5726, #5757, #5799, #5824, #5864 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5604, #5712, #5718, #5869 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5689, #5727 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5710 `Al <- (Ca<=1, ID<=11, K<=0.7, Na<=0.3) [RHS<=1]` | #5609, #5692 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5613 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.7) [RHS<=1]` | #5867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5619 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5617, #5673, #5677, #5796, #5797 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5621 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=4) [RHS<=1]` | #5667, #5738 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5657 `Al <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5) [RHS<=1]` | #5783, #5892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5660 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5670 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.1, Type<=4) [RHS<=1]` | #5739, #5881 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5752 `Al <- (ID<=15, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5694, #5762 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5696 `Al <- (Ca<=2, ID<=13, K<=0.4, Na<=0.2, Si<=0.7) [RHS<=1]` | #5770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5828, #5851 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5728, #5729, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5766 `Al <- (Ba<=0, ID<=13, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5765, #5767 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768, #5788 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5785 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5807 `Al <- (Ca<=1, Na<=0, Si<=1.1, Type<=5) [RHS<=1]` | #5838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6060, #6086, #6180, #6185, #6236, #6310, #6338 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6251, #6259 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6134 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900, #6252 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5903, #6096, #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6267 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #5907, #5911, #6082, #6131, #6138, #6256, #6260, #6368 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5909 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.9]` | #6125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #5910, #5922, #5923, #6142, #6366, #6381 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5914 `Al <- (Ca<=2, ID<=10, K<=0.7, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #5915, #5987 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #5917, #5931, #5990, #6083, #6084, #6172, #6173, #6176, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #5980, #6100, #6194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5951, #5953, #5981, #6292 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6047 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #5920, #5945, #5956, #5977, #5982, #6097, #6113, #6264, #6297, #6299, #6324 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5924 `Al <- (ID<=15, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #6008, #6022, #6090, #6091, #6274 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #5925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5929 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6232, #6233 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6087 `Al <- (Ba<=0, ID<=8, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #6064, #6175, #6234 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5937 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6224, #6311 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133, #6226 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5947 `Al <- (Ca<=0, Mg<=1.5, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #5950, #6290, #6356 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5952 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #5961, #6360 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5960, #5994, #6038, #6102, #6263, #6296, #6322 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #5967, #6019, #6020, #6201, #6239, #6318 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6070 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5988, #6067, #6079, #6253, #6300 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #5997, #5998, #6225 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #6010, #6285, #6287, #6354 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6208 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105, #6284, #6286 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6039 `Al <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0.9]` | #6114, #6359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6059 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6056, #6302 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6301 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6068, #6072, #6074, #6080, #6081, #6164, #6165, #6170, #6255, #6258, #6367, #6369, #6371 | condizione ridondante × 13 |
| RHS=Al, soglia 0.9 | #6092 `Al <- (Ba<=0, Ca<=0, K<=0, Mg<=1.4, Si<=0.6) [RHS<=0.9]` | #6288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6106 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6109 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6119 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6167, #6188, #6245, #6334, #6372, #6373, #6387, #6388 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6250 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6186, #6370 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6195 `Al <- (Ba<=1, K<=0, Na<=0, Si<=1.3, Type<=3) [RHS<=0.9]` | #6196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230, #6355 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6283 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6341 `Al <- (ID<=1, Na<=0.3, Type<=1) [RHS<=0.9]` | #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6402, #6536, #6579, #6581, #6605, #6659 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6395, #6538, #6580, #6584, #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6404, #6411, #6420, #6428, #6465, #6470, #6528, #6546, #6555, #6599, #6614 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6530 `Al <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6409, #6426, #6429, #6468, #6533, #6535, #6550, #6551, #6608, #6644, #6705 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6410, #6427, #6469, #6534, #6548, #6597, #6609 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6412 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #6447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6413 `Al <- (Ba<=0, K<=0, Na<=0, Si<=1.3) [RHS<=0.8]` | #6474, #6506, #6524, #6565, #6622 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6517 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #6414, #6448, #6451, #6566, #6623 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6418, #6601, #6604, #6607, #6643, #6658 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6424, #6525, #6543, #6544, #6588, #6630, #6682, #6683, #6721, #6728 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6627 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #6446, #6574, #6653 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6453, #6519, #6520, #6521, #6522 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6518 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #6457, #6458, #6459, #6461, #6493, #6495, #6496, #6507, #6508, #6523, #6618, #6621, #6633, #6675, #6714, #6717, #6718, #6727 | condizione ridondante × 18 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6473, #6477, #6502, #6503, #6504, #6549, #6585, #6616, #6617, #6639, #6657, #6672, #6677, #6678, #6693, #6731, #6737, #6742 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6688, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6638, #6680, #6690, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6489, #6500, #6556, #6569, #6637, #6640, #6673, #6686, #6736, #6738, #6739 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6488, #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6691, #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6497, #6498, #6515, #6667, #6695, #6697, #6702, #6719 | condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #6501 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.8]` | #6704 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6610, #6612, #6613, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7013 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #6752 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6825, #6899, #6900, #6913, #6928, #6929, #6965, #6993, #7018, #7076, #7079, #7114, #7119 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #7016 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #6788, #6975 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6789 `Al <- (Ba<=0, Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6790, #6791, #6873, #7061 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6904 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6793, #6871 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6794, #6795, #6814, #6817, #6831, #6872, #6884, #7100, #7101 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6880, #6888, #6889 | condizione ridondante × 11 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883, #6935 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6865 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #6818, #6890, #6891, #6949, #6950, #6976, #6978, #7020, #7057 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6866, #6952, #6977, #7008, #7032 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6823 `Al <- (Ca<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #6861, #7039, #7064, #7066, #7069, #7070 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6939, #7019, #7092, #7095 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6885, #6886, #6903, #6909, #6917, #6926, #6933, #6945, #7000, #7006, #7010, #7085, #7131 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #7022, #7038, #7089, #7093, #7130 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6844, #7082, #7086, #7090, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7080, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6845 `Al <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6870, #6985, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #6979, #7025, #7037, #7084 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7083 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #6856, #7094 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #6893, #6907, #6937 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6896 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7071 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6908, #6932, #6999 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6942, #6947 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7117 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #6998, #7122 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6912 `Al <- (ID<=8, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6924, #7001, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6941 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7023, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7021 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7026 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029, #7030, #7099 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7028 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7444 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #7149, #7213, #7216, #7280, #7282, #7288 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7153, #7154, #7214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7245 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #7160, #7276, #7309, #7476, #7537 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7208, #7362, #7505, #7519 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7193, #7210, #7242, #7324, #7340, #7361, #7465, #7526 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7253, #7256, #7383, #7388, #7473, #7506, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7184 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #7349, #7424, #7533 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7185 `Al <- (Ca<=2, ID<=4, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7187, #7296, #7302, #7310, #7330, #7331, #7432, #7452, #7479, #7481, #7503, #7507, #7509 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7209 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #7192, #7202, #7237, #7239, #7295, #7297, #7303, #7306, #7371, #7377, #7381, #7382, #7402, #7406, #7430, #7454, #7462, #7466, #7467, #7483, #7490, #7492, #7495, #7498, #7516, #7517 | condizione ridondante × 26 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261, #7274, #7307, #7341, #7354, #7356, #7359, #7373, #7528 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7300, #7329, #7411, #7435, #7436, #7441, #7470, #7502, #7520, #7521, #7551 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7240, #7243, #7294, #7369, #7372, #7404, #7405, #7410, #7419, #7431, #7541 | condizione ridondante × 11 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7472, #7515, #7553 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7494 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7301, #7440, #7497 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7686 `Al <- (Ba<=0, Mg<=0.7, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #7565 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7670 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.1, Si<=1) [RHS<=0.5]` | #7577, #7683, #7711, #7878, #7882 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7595, #7598, #7615, #7641, #7671, #7672, #7705, #7731, #7757, #7765, #7770, #7771, #7779, #7780, #7783, #7793, #7809, #7821, #7823, #7838, #7842, #7844, #7850, #7862, #7866, #7873, #7887, #7889, #7890 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7841 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7618, #7708, #7806, #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7874 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7734, #7843 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7849 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #7869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8007, #8034, #8058, #8062 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #8187 `Al <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #8203, #8216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8297, #8305, #8307, #8346, #8387, #8526, #8559 | condizione ridondante × 12 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8255, #8257, #8474, #8475 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8258, #8260, #8500 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8259 `Si <- (Al<=0.1, Ca<=2, Mg<=0, Na<=1.1, Type<=0) [RHS<=1.5]` | #8343, #8345, #8551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8363 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8262, #8298, #8299, #8300, #8303, #8428, #8469, #8529, #8553, #8610 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8532, #8561 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8456 `Si <- (Al<=0.1, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8266, #8277, #8306, #8332, #8399, #8401, #8405, #8457, #8470, #8555, #8557, #8562, #8608, #8612 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8278 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=1.5]` | #8316, #8360, #8362, #8464, #8467, #8501, #8502, #8517 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8280 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8281, #8282, #8348, #8414, #8454, #8478, #8479, #8494 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8283 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8568, #8623 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8443, #8580, #8602 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8638 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8409, #8635 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8574, #8575 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8496 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8294 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8295, #8317, #8318, #8319, #8324, #8328, #8333, #8337, #8338, #8374, #8375, #8377, #8424, #8503, #8513, #8518, #8525, #8527, #8639 | condizione ridondante × 13; sbilanciata × 6 |
| RHS=Si, soglia 1.5 | #8642 `Si <- (Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8640, #8641 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8629 `Si <- (Al<=0, Ca<=1, ID<=15, Mg<=0.8) [RHS<=1.5]` | #8304, #8483, #8497, #8600, #8621, #8632, #8647 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8589 `Si <- (Al<=1.1, K<=0, Na<=0) [RHS<=1.5]` | #8309, #8385 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8614 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8430, #8466 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8582, #8588 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8356 `Si <- (Ca<=1, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8507 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8359 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=1.5]` | #8357, #8358 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505, #8511 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8364, #8426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8370 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.4, Type<=3) [RHS<=1.5]` | #8371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8437 `Si <- (Al<=0.2, Ca<=0, ID<=15, Na<=0.6) [RHS<=1.5]` | #8373, #8438, #8490, #8543, #8569, #8586, #8659 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8615 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=1.1) [RHS<=1.5]` | #8380, #8433, #8595 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8404, #8552 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8396, #8402 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8398, #8400, #8554, #8556 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8439, #8628, #8631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8577 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=9, Mg<=0.4, Na<=1.1) [RHS<=1.5]` | #8449, #8583 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8537, #8573, #8622 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8538, #8567, #8601 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8492 `Si <- (Al<=0.3, ID<=3, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8508 `Si <- (Ca<=1, K<=0.7, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8535, #8566, #8624, #8626 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8542, #8625 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8546 `Si <- (ID<=15, K<=0.1, Na<=0) [RHS<=1.5]` | #8627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8581, #8649 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8658 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660, #8729 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8663, #8666, #8678 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8668, #8671, #8826 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8673 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.8, Type<=0) [RHS<=1.4]` | #8677, #8796, #8805, #8824, #8825 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8882 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.9) [RHS<=1.4]` | #8676, #8711, #8718, #8721, #8722, #8804, #8806, #8883 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8679 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.4]` | #8680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8815, #8820, #8856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8811, #8895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8876 `Si <- (Al<=0, Ca<=1, K<=0, Type<=0) [RHS<=1.4]` | #8694, #8842 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8696, #8812, #8861, #8901, #8903, #8904 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8828 `Si <- (Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6, Type<=1) [RHS<=1.4]` | #8698, #8701, #8702, #8705, #8713, #8752, #8770 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8740, #8742, #8822, #8836, #8837, #8845 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8712, #8727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8728, #8852, #8853 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8731, #8741, #8890 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8732 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8749 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.7, Type<=1) [RHS<=1.4]` | #8753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8758 `Si <- (Al<=0, Ca<=2, K<=0, Mg<=0.6) [RHS<=1.4]` | #8759, #8760, #8785, #8849 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8868 `Si <- (Al<=0, Mg<=0.3, Na<=1.1, Type<=0) [RHS<=1.4]` | #8765 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8873 `Si <- (Al<=0.1, Ba<=0, K<=0.3, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879, #8907 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8872 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8814, #8913 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8912 `Si <- (Al<=0.2, Ca<=0, ID<=11, Mg<=0.8, Na<=0.6) [RHS<=1.4]` | #8865, #8914, #8915 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8918 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.8, Type<=0) [RHS<=1.3]` | #9038, #9125 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8924, #8929, #8975, #9027, #9078, #9107, #9134, #9284, #9285, #9286 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9040 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8927, #8928, #8949, #8952, #8973 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9108 `Si <- (Al<=0.4, Mg<=0.4, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022, #9089, #9236, #9257, #9277 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8939, #9028, #9103, #9105, #9113, #9116, #9153, #9165, #9169, #9170, #9202, #9208, #9235, #9316 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9207 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8985, #8993, #9186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9149 `Si <- (Al<=0, Ca<=1, ID<=15, K<=0.7, Na<=0.8) [RHS<=1.3]` | #8943, #9188, #9315 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #8947, #9282 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9264 `Si <- (Al<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #8950, #9197 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8974, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8959, #8962, #8970, #8971, #8972 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9237 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8965 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #8964, #8966 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967, #9314 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #9269 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8977, #8983, #8984, #9004, #9131, #9183, #9240, #9279, #9280, #9290 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9000 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=1.3]` | #8980, #9010, #9052, #9180 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9287 `Si <- (Al<=0.1, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #8986, #8988, #8998, #9039, #9127, #9175, #9177, #9250 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #8996 `Si <- (Al<=0, Ca<=1, K<=0, Mg<=1.1, Na<=0.8) [RHS<=1.3]` | #9007, #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9135 `Si <- (Ca<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=1.3]` | #9001, #9003, #9025, #9292 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9026 `Si <- (Ca<=0, K<=0.2, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #9005, #9248 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9009 `Si <- (Al<=0.2, Ca<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1.3]` | #9031, #9129, #9226 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9015 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.5) [RHS<=1.3]` | #9016, #9088, #9298 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9122, #9123, #9252 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9019, #9080, #9300 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124, #9276 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9073 `Si <- (Al<=1.1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9024, #9054, #9184, #9191 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9172 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9037 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9041, #9043, #9044, #9283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9224 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196, #9225 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9258 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9063 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9059, #9142 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9072 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=15, Na<=0) [RHS<=1.3]` | #9233 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9075 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9304 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9076 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9081 `Si <- (Al<=0.1, Ca<=0, ID<=14, Na<=0.8) [RHS<=1.3]` | #9087, #9151, #9159, #9253, #9256, #9306, #9307, #9311, #9312 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085, #9210 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9097, #9133 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #9114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9146 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.8) [RHS<=1.3]` | #9234 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9322 `Si <- (Ca<=4, Fe<=0, ID<=15, K<=0.5, Na<=0) [RHS<=1.3]` | #9162, #9323 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9201 `Si <- (Al<=0.2, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9193, #9275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9227, #9271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9212, #9251 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9222 `Si <- (Al<=0.2, Ca<=0, K<=1.5, Na<=0.3) [RHS<=1.3]` | #9281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9294 `Si <- (Al<=0.4, Ca<=0, Fe<=0, K<=0.7, Na<=0.2) [RHS<=1.3]` | #9238 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9272 `Si <- (Al<=0.5, Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9273, #9274 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9325 `Si <- (Al<=0, ID<=15, Na<=0.2) [RHS<=1.2]` | #9369, #9538 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9326, #9437, #9643, #9730, #9770 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9327 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.2]` | #9420, #9655, #9681 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9700 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9540 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #9332, #9391, #9537, #9596, #9728 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9334, #9456, #9694, #9696 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9458, #9548 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9641 `Si <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9336, #9409, #9515, #9534, #9539, #9566, #9572, #9653, #9654, #9673, #9736, #9772, #9773, #9774 | condizione ridondante × 14 |
| RHS=Si, soglia 1.2 | #9512 `Si <- (ID<=15, K<=1.5, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9337, #9403 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9635 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9365, #9650, #9719 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9342 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.2]` | #9688 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9343 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9347, #9592, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9351, #9352, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9363, #9581, #9586 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9354 `Si <- (Al<=0.3, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9679 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9434 `Si <- (Al<=0.5, Ba<=0, Fe<=0, ID<=9, Na<=0) [RHS<=1.2]` | #9357, #9463, #9464, #9567, #9610, #9666, #9667, #9668, #9669, #9670 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9387, #9682, #9725 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383, #9598 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9364, #9413, #9467, #9468, #9607 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470, #9542 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9368 `Si <- (Al<=1.4, Ba<=0, ID<=5, Na<=0) [RHS<=1.2]` | #9419, #9523 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9378 `Si <- (Al<=0.1, Ca<=0, K<=0.2, Mg<=0.2, Na<=0.8) [RHS<=1.2]` | #9373, #9388, #9593, #9656, #9680 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9375, #9657, #9707 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9525 `Si <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=1.2]` | #9379, #9520, #9521, #9604, #9649 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9424 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9684 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9651 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #9385 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600, #9601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9400, #9510 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9761 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9755 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9408, #9490, #9739, #9740, #9741 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9406 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.1) [RHS<=1.2]` | #9473, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9491 `Si <- (Al<=0.1, Ca<=1, ID<=2, Na<=1.5) [RHS<=1.2]` | #9407, #9738, #9742, #9744, #9745 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9513, #9589, #9590, #9614, #9636, #9676, #9689, #9763 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9544 `Si <- (Ca<=0, Mg<=0.9, Na<=0.1) [RHS<=1.2]` | #9414, #9724, #9731, #9734 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9418, #9577, #9578, #9631 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9522 `Si <- (Al<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=1.2]` | #9430 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9620 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9431, #9432, #9433 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9484 `Si <- (Al<=0.1, Ca<=0, ID<=15, Na<=0.5) [RHS<=1.2]` | #9435, #9436, #9457, #9485, #9547, #9569, #9570, #9609, #9637, #9674, #9754, #9758, #9768 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440, #9662 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9613, #9737 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9630 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9442, #9640 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9443, #9686 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9695, #9698 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466, #9541, #9599 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9472 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9478 `Si <- (Al<=0, K<=0, Mg<=0.2, Na<=0.8) [RHS<=1.2]` | #9615 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9575 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9500, #9608 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9506, #9553 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9508 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9505, #9612 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9747 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9735 `Si <- (Al<=0.4, Ca<=0, Fe<=0, K<=0.4, Na<=0.2) [RHS<=1.2]` | #9517, #9672 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9584 `Si <- (Al<=0.2, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9526, #9528, #9583 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9642 `Si <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=1.2]` | #9531, #9711 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9563 `Si <- (Al<=0.2, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.2]` | #9533 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9660 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9550 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.4) [RHS<=1.2]` | #9552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9560 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.6) [RHS<=1.2]` | #9587, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565, #9585 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9573 `Si <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9706 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9712 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #9677, #9692 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #9868, #9952, #9994, #10045 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10080 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #9777, #9816, #9881 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9778 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1.1]` | #10064 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9779, #9780, #9781, #9790, #9791, #9814, #9845, #9856, #9882, #9959 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9783, #9785, #9875 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10081 `Si <- (Al<=0.2, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.1]` | #9784, #9792 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #10034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877, #10031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10014 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #9793, #9939, #10036 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9940 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9935 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9865, #9931, #9949, #10016 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9798 `Si <- (Ca<=0, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.1]` | #9803, #9804, #9824, #9898, #9903, #9904, #9968, #9969, #9971, #10060, #10066, #10094, #10096, #10097, #10099, #10101 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9918, #9936 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869, #9947 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9941, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9833 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #9810 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9818 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9988, #9993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9912 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9821 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #9822, #10090 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #10039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052, #10085 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #10046 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #9838 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10088 `Si <- (Al<=0.3, Ca<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9839 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10047 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #9840, #9849, #9872, #9953, #10000, #10003, #10006, #10009, #10062 | condizione ridondante × 9 |
| RHS=Si, soglia 1.1 | #9842 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9846, #9851, #9873, #10007, #10054, #10063 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9852, #9916, #10012, #10015, #10040 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9859 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #9945, #9946, #9990, #9991 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #9915 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880, #9998, #10030 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9885 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9950 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9891, #9892 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9896 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10057, #10076, #10077, #10103 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9930 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #9902, #9920 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9909 `Si <- (Al<=0, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9914 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9987 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9934 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9923, #9938 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #10043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10086 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10044 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.1]` | #9948, #9980, #10023 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9951 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9956 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #9962 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9964, #10002 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9981 `Si <- (Al<=0.5, Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9983 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #9984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10028 `Si <- (Al<=0.6, K<=0.3, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #10029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10108 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #10381, #10543 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10436, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10198 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #10110, #10194, #10275, #10496 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10404 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10399, #10415 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10112, #10113, #10118, #10193, #10243, #10298, #10337, #10340, #10342, #10426, #10427, #10430, #10447, #10449, #10450, #10501 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10257 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #10116, #10422 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10369 `Si <- (Al<=0.6, ID<=15, Mg<=0, Na<=0.2) [RHS<=1]` | #10119, #10405 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10411 `Si <- (Ca<=0, K<=0.4, Mg<=0.7, Na<=0.1) [RHS<=1]` | #10121, #10122, #10318, #10339, #10346, #10466, #10499, #10505, #10509 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10152 `Si <- (Ca<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1]` | #10123, #10216, #10221, #10222, #10226, #10237, #10238, #10279, #10295, #10303, #10304, #10458, #10472, #10475, #10476, #10481, #10483, #10517, #10521, #10529, #10530, #10537, #10538, #10547, #10548, #10561, #10562 | condizione ridondante × 27 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10125, #10292, #10510, #10531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165, #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10131, #10140, #10142, #10143, #10166, #10177, #10180, #10267, #10270, #10454, #10455 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10134, #10147, #10179, #10249, #10250, #10251, #10305 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #10266 `Si <- (Al<=0, Na<=0, Type<=3) [RHS<=1]` | #10137, #10254, #10302, #10347, #10392, #10459, #10460, #10551, #10564 | condizione ridondante × 9 |
| RHS=Si, soglia 1 | #10168 `Si <- (ID<=15, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #10138, #10261, #10268, #10350, #10406, #10456 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10151, #10162, #10169, #10379, #10390 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10155, #10158, #10170, #10383, #10563 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10160 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10161, #10336, #10394, #10413, #10435, #10438, #10557, #10570 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10163, #10516 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10263 `Si <- (Ca<=0, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10182, #10444 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10272 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10185, #10397, #10407, #10492 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10260 `Si <- (Ca<=0, Mg<=0.1, Na<=0.3, Type<=1) [RHS<=1]` | #10187, #10195, #10255, #10265, #10299, #10315, #10316, #10338, #10341, #10416, #10418, #10423, #10451, #10470, #10506 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10273 `Si <- (Al<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=1]` | #10191, #10491 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10196 `Si <- (Al<=0, Ca<=2, K<=0.1, Na<=0.2, Type<=3) [RHS<=1]` | #10431 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10324, #10327, #10328 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10200 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #10201, #10234, #10281, #10293, #10322, #10329, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10202, #10320, #10542 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10207, #10361, #10484 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10210, #10212, #10348, #10358 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10367 `Si <- (Al<=0, ID<=15, Mg<=0.2, Na<=0.8) [RHS<=1]` | #10206, #10278, #10330, #10366, #10382, #10541, #10544 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10208 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0, Na<=0.6) [RHS<=1]` | #10488 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10209, #10375, #10380, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10211 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10354, #10532 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10239, #10534, #10559 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10244, #10490 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10245 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0, Na<=0.8, Type<=0) [RHS<=1]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10326 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.1) [RHS<=1]` | #10246 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10253 `Si <- (Al<=0, ID<=15, K<=0.3, Na<=0.3) [RHS<=1]` | #10271, #10274, #10333, #10374, #10386, #10495 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10345, #10519 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10289 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10334 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10325, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10365 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #10335 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10409, #10446, #10461, #10467, #10468, #10469, #10511, #10533, #10568, #10569 | condizione ridondante × 10 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10387 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10545 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10546 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10555 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10402 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10558 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1]` | #10408 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10420 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1]` | #10424, #10452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10443 `Si <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.1) [RHS<=1]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10457 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.6, Type<=0) [RHS<=1]` | #10560 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10572 `Si <- (Al<=0.1, Ca<=0, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=0.9]` | #10573, #10612, #10747, #10799, #10801, #10802, #10805, #10810, #10819 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10579 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #10668, #10791, #10830, #10831 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10813 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #10580, #10593, #10604, #10605, #10762, #10769, #10874 | condizione ridondante × 7 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602, #10608, #10712 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10683, #10755 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10587, #10609 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10682 `Si <- (Al<=0.2, Ca<=0, ID<=12, K<=0.3, Na<=0.2) [RHS<=0.9]` | #10588, #10627, #10628, #10640, #10641, #10648, #10649, #10650, #10686, #10750, #10751, #10823, #10824, #10825, #10827, #10843, #10845, #10855, #10859 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #10617 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10589, #10620, #10621, #10687, #10689, #10725, #10728, #10732, #10740, #10785 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10597, #10598, #10610, #10763 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10592, #10777, #10872 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10595, #10599, #10606, #10741, #10752, #10771 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10596, #10607, #10611, #10779 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10613 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.2, Type<=0) [RHS<=0.9]` | #10746, #10748, #10800, #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10626 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10666, #10698, #10780 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10717, #10718, #10735 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10675 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #10652, #10694, #10719 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10657 `Si <- (Al<=0.8, Ca<=1, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10660, #10679, #10729, #10772, #10775, #10776, #10852, #10873 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10714 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10662 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10693, #10720 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10721 `Si <- (Al<=0, ID<=8, K<=0.4, Mg<=0.6, Na<=0.5) [RHS<=0.9]` | #10685, #10722 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10829 `Si <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #10699, #10837, #10838 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10711 `Si <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10782, #10794, #10812 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10723 `Si <- (Al<=0.2, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10815 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #10756 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10796, #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10768 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10820, #10836 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10786 `Si <- (Al<=0.3, K<=0, Mg<=0.2, Na<=0.1, Type<=0) [RHS<=0.9]` | #10792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10787 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #10832 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10886, #10911, #10913, #10920, #10965, #10968, #11040, #11077, #11089, #11101, #11102 | condizione ridondante × 11 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10887, #10917, #10918 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #11216 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10890, #10990 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10903, #10914, #10972, #11105 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10905, #10912, #10915, #10921, #11175, #11176, #11223 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10916, #10919, #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10945 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10952, #11058, #11060, #11061, #11118, #11120, #11121, #11122, #11132, #11138 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11016, #11057 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10948 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #10949, #10955, #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #10989 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #10950, #11024, #11031 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #10954 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10957 `Si <- (Ba<=0, ID<=3, K<=1.5, Na<=0) [RHS<=0.8]` | #10971, #11091, #11092 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #11074 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #10979, #10986, #11075, #11076, #11087, #11199, #11208, #11210, #11213 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #10980 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #10992, #10993, #11000, #11017, #11025, #11027, #11028, #11029, #11088 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.8 | #11019 `Si <- (Al<=0, ID<=8, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #10987, #11020, #11026 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #11212 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #10988, #11209 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10997 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #10998, #11046, #11178 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11080 `Si <- (Al<=0.2, ID<=15, Mg<=0.2, Na<=0) [RHS<=0.8]` | #10999, #11106, #11202 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11013 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11165 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11079 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11018 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11022 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11117 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11030 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #11127 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11082 `Si <- (Al<=0, ID<=5, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #11032, #11083, #11084 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11221 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11063 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11119, #11157 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11070 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #11085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11201 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11211 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11123 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11225, #11248, #11304, #11305, #11309, #11311, #11317 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11228 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #11233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11298 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0) [RHS<=0.7]` | #11230 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11266 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11279 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11250 `Si <- (Al<=0.7, ID<=12, K<=0.1, Na<=0) [RHS<=0.7]` | #11275, #11289 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11285, #11286, #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.7 | #11297 `Si <- (Al<=0.2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11276, #11290, #11299 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11302 `Si <- (Al<=0, ID<=1, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #11307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11376 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11322 `Si <- (Al<=0, ID<=15, Na<=0) [RHS<=0.6]` | #11340, #11346, #11367, #11387 | condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #11384 `Si <- (ID<=1, K<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11332 `Si <- (Ba<=0, ID<=9, K<=0.1, Na<=0) [RHS<=0.6]` | #11339, #11341, #11344, #11345, #11347, #11348, #11354, #11355, #11359, #11365, #11369, #11379, #11388, #11390, #11392, #11393, #11402, #11404, #11407, #11409 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.6 | #11342 `Si <- (Al<=0.7, ID<=9, K<=0.1, Na<=0) [RHS<=0.6]` | #11333, #11335, #11343, #11350, #11356, #11363, #11396, #11410 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11372 `Si <- (Al<=0.5, ID<=4, Mg<=0, Na<=0) [RHS<=0.6]` | #11334, #11357, #11358, #11362, #11386 | condizione ridondante × 5 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11370 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11381 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11385, #11398 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11428 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #11415, #11429, #11445, #11461, #11468, #11469, #11470, #11481, #11492, #11495 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #11427 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0) [RHS<=0.5]` | #11421, #11432, #11460, #11488, #11493, #11508, #11511 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11441 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #11442, #11453, #11455, #11456, #11457, #11471, #11472, #11473, #11474, #11475, #11479, #11483 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11463 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #11450, #11482 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11497 `Si <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.5]` | #11467 | condizione ridondante × 1 |
| RHS=Si, soglia 0.4 | #11536 `Si <- (Al<=0.2, Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #11524, #11528, #11533, #11537, #11538, #11544, #11545, #11548, #11549, #11552, #11553, #11554, #11555, #11559, #11561, #11562 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.4 | #11529 `Si <- (Al<=0.1, ID<=9, K<=1.3, Mg<=0.3, Na<=0) [RHS<=0.4]` | #11539, #11546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.3 | #11569 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #11570, #11577, #11580, #11581, #11591, #11594, #11596, #11598 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.3 | #11593 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #11572 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11605 `K <- (Al<=0.8, ID<=4, Na<=0.4) [RHS<=1.5]` | #11654 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11621, #11655 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11609, #11611, #11682 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11610, #11625, #11628, #11629, #11642, #11658, #11664, #11665, #11667, #11669 | condizione ridondante × 10 |
| RHS=K, soglia 1.5 | #11648 `K <- (Al<=1.3, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.5]` | #11612, #11647 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11614, #11615 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11637, #11653 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11631 `K <- (Al<=1, Ba<=1, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11646, #11673 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11635, #11644 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11650 `K <- (Al<=1.5, Ca<=2, ID<=10, Na<=0.6) [RHS<=1.5]` | #11652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11678 `K <- (Ca<=3, Mg<=1.3, Na<=0.8, Si<=1.3, Type<=3) [RHS<=1.5]` | #11677, #11679 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11802, #11808, #11837, #11959, #11998 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11693 `K <- (Al<=0.6, ID<=7, Na<=0.1) [RHS<=1.4]` | #11782, #11902 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11983 `K <- (Al<=1.1, ID<=2, Si<=1.4) [RHS<=1.4]` | #11694, #11794, #11980, #12123, #12171, #12187 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11772, #11773, #11830, #11954, #12010, #12023, #12046, #12057, #12063, #12064 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11754, #11829, #11969, #11971, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12091 `K <- (Al<=0.4, Ca<=2, Mg<=1.4, Na<=0.9) [RHS<=1.4]` | #11700, #11701, #11817, #11818, #11819, #11822, #11886, #11941, #12021, #12060, #12068, #12079, #12090 | sbilanciata × 10; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11702, #11732, #11733, #11760, #11826, #12029, #12048, #12065, #12089, #12117, #12140 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12164 `K <- (Al<=0.5, Mg<=0.7, Na<=0.5, Si<=1) [RHS<=1.4]` | #11704, #11835, #12093, #12094, #12156, #12163, #12168, #12169 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12062 `K <- (Al<=0.2, Mg<=0.7, Na<=1, Type<=4) [RHS<=1.4]` | #11705, #11975, #12092 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11708, #11771, #11823, #11866, #11920, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11926, #11950, #11957, #11964, #11968, #12013, #12056 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973, #12018 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12127 `K <- (Al<=1.1, ID<=15, Mg<=0.7, Si<=1.5) [RHS<=1.4]` | #11715, #11791, #11793, #11827, #11846, #11878, #11889, #12005, #12009, #12086, #12172 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11727 `K <- (ID<=1, Na<=0.3) [RHS<=1.4]` | #11716, #11995 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11717, #11961, #11972, #11993, #12177 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11721 `K <- (Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1.4]` | #11919, #12019, #12022, #12110, #12135 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753, #11974, #11976, #12075, #12076 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867, #11938 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11724, #11735, #11780, #11783, #11807, #11906, #11933 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11840 `K <- (Ca<=2, ID<=11, Na<=0.9, Si<=1.5) [RHS<=1.4]` | #11725, #11888, #12006, #12007, #12008, #12033, #12035 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12069, #12113 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11942 `K <- (Al<=0.6, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11730, #11939 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11731, #11960, #12084, #12085 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11737 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12141 `K <- (Ca<=2, Na<=0.7, Si<=1) [RHS<=1.4]` | #11739, #11742, #11745, #11749, #11774, #11815, #11816, #11824, #11887, #12027, #12028, #12054, #12072, #12142 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11743, #11746, #11747 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12122 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12067 `K <- (Al<=1, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=1.4]` | #11750, #11893 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12077 `K <- (Al<=0.5, Mg<=0.7, Si<=1.3, Type<=4) [RHS<=1.4]` | #11752, #11814, #11832, #11833, #12078, #12080, #12167 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12088 `K <- (Ba<=1, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11756, #11758 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11821, #11894, #11895, #11896 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11855, #11940, #11944, #11951, #12081, #12158, #12160 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11766, #11892, #12082, #12152, #12157 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11768, #11770 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11775 `K <- (Ba<=1, Ca<=2, ID<=15, Si<=0.6) [RHS<=1.4]` | #12043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11779, #11805, #11847, #11848, #11852, #11868, #11929, #11932, #11979, #12030 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11778, #11806, #11903, #11930, #11931 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #12124, #12126 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11788, #11934, #11935, #11962 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11786 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11881, #11997 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #12083, #12170 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792, #11963 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11869, #11870, #11871 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #11907, #11914, #12073, #12129, #12130 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11801 `K <- (Al<=0.3, ID<=4, Type<=0) [RHS<=1.4]` | #11873, #12001 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11810 `K <- (Al<=0.8, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11845 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12114 `K <- (Mg<=0.7, Na<=0.8, Si<=1.3, Type<=2) [RHS<=1.4]` | #11834, #12044, #12045, #12049, #12053, #12115, #12116 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884, #11977 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11842 `K <- (Ca<=2, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #12032 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11879, #11912, #11978, #12036 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11859 `K <- (Ca<=2, ID<=15, Si<=0.4) [RHS<=1.4]` | #11863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11882 `K <- (ID<=4, Si<=1.4, Type<=0) [RHS<=1.4]` | #11860, #12183 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11872 `K <- (Al<=0.4, ID<=4, Mg<=1.4) [RHS<=1.4]` | #12002, #12132 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11885, #11946, #11947, #11949, #11953 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12106 `K <- (Al<=0.6, Ca<=4, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #11891, #12099, #12105, #12154, #12161 | sbilanciata × 5 |
| RHS=K, soglia 1.4 | #11908 `K <- (Al<=0.6, Ca<=2, ID<=7, Na<=0.6) [RHS<=1.4]` | #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12125 `K <- (Al<=0.2, Ba<=1, Ca<=2, ID<=13) [RHS<=1.4]` | #11909, #11937, #12133 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12144 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11925 `K <- (Al<=1, Mg<=0.3, Na<=0) [RHS<=1.4]` | #12070, #12100, #12162 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #12165 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12180 `K <- (Al<=0.1, Na<=0) [RHS<=1.4]` | #12014 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12025 `K <- (Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1.4]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12050 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12120 `K <- (Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=1.4]` | #12051, #12052, #12119 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095, #12104 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12098 `K <- (Al<=1.1, Ca<=3, Mg<=0.2, Na<=0.5) [RHS<=1.4]` | #12066, #12155 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12071 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12096 `K <- (Al<=1.1, Ca<=3, Mg<=0.1, Na<=0.6) [RHS<=1.4]` | #12101, #12147 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12097 `K <- (Al<=0.4, Ca<=5, Mg<=0.1, Na<=1) [RHS<=1.4]` | #12102, #12151 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12149 `K <- (Al<=1.5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #12148, #12150 | sbilanciata × 2 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12219 `K <- (Ba<=0, ID<=4, Si<=1.4) [RHS<=1.2]` | #12207, #12238 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12278 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12248 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12244 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12230, #12234, #12265 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #12254 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12220, #12240, #12271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12225 `K <- (Al<=1.1, Ba<=0, ID<=3, Mg<=1.5) [RHS<=1.2]` | #12239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12277 `K <- (Ba<=1, ID<=3, Na<=0.4, Si<=1.4) [RHS<=1.2]` | #12227, #12237 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12257, #12273 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12411 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12281, #12282, #12299, #12300, #12301, #12305, #12306, #12307, #12311, #12312, #12329, #12331, #12334, #12335, #12358, #12361, #12365, #12369, #12374, #12375, #12384, #12385, #12392, #12393, #12395, #12410, #12414, #12415, #12416, #12430 | condizione ridondante × 28; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12292, #12310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12314, #12450 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12288, #12332, #12370, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12328, #12330, #12426, #12437, #12439 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12291, #12304, #12308, #12317, #12350, #12351, #12383, #12405, #12406, #12421, #12447, #12452 | condizione ridondante × 12 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320, #12321, #12337, #12364, #12367, #12377, #12396, #12418 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12333, #12336, #12338, #12376, #12391, #12394, #12397, #12398, #12417, #12432, #12433, #12434 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12363, #12419, #12420 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12315 `K <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12442, #12444, #12445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12441 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12344 `K <- (Al<=0.6, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12407, #12408, #12409 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12366 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #12345 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12346 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #12349, #12380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12423 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12429 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12373 `K <- (Al<=0.2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #12424 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12387 `K <- (Ba<=0, Na<=0.7, Si<=0.1) [RHS<=1.1]` | #12379, #12400 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12462 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | #12456, #12463, #12478, #12479, #12480, #12608, #12639, #12646, #12676, #12689, #12698, #12699 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12457, #12465, #12469, #12470, #12476, #12485, #12507, #12508, #12513, #12535, #12545, #12546, #12547, #12554, #12597, #12614, #12615, #12620, #12651, #12652, #12653, #12654, #12655, #12673, #12684 | condizione ridondante × 20; sbilanciata × 5 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12458, #12494, #12528, #12529, #12569, #12589, #12599, #12605, #12683 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12459, #12460, #12461, #12526, #12543, #12544, #12585, #12587, #12600, #12619, #12623, #12624, #12625, #12656, #12658, #12687, #12688 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=K, soglia 1 | #12464 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Type<=0) [RHS<=1]` | #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12714, #12715 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12519, #12523, #12643, #12701 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12510 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=0.7, Type<=3) [RHS<=1]` | #12468, #12495, #12595, #12657 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12484, #12516, #12537, #12538, #12539, #12540, #12551, #12552, #12553, #12555, #12563, #12576, #12616, #12637, #12671, #12675, #12696 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12472, #12509, #12548 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12475 `K <- (Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=1]` | #12505, #12664, #12665, #12713 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12477, #12530, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12669, #12670, #12674, #12694, #12705 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12481, #12492, #12611, #12702 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12486, #12607, #12610 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12489 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12491, #12693 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12493, #12500, #12501, #12502, #12504, #12588, #12598, #12631, #12632, #12633, #12634, #12635 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12497, #12511, #12515, #12617, #12628 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499, #12556, #12565, #12697 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12520, #12562, #12644, #12679, #12681 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #12572 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12522, #12564, #12609, #12712 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12583, #12584, #12594, #12621, #12663, #12668, #12691 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12618 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12640 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=1.4) [RHS<=1]` | #12559, #12560, #12650, #12682 | sbilanciata × 4 |
| RHS=K, soglia 1 | #12710 `K <- (Al<=0.5, Ba<=1, Ca<=1, ID<=13) [RHS<=1]` | #12561, #12641, #12709 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12586, #12590, #12591, #12592, #12593, #12601, #12602, #12603, #12606, #12613 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12642, #12647, #12648, #12649, #12677, #12680 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12703 `K <- (Ba<=1, Ca<=1, Si<=0.5) [RHS<=1]` | #12704, #12716, #12719 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12737, #12741, #12754, #12776, #12826, #12889, #12922, #12923, #12925, #12926, #12927, #12930, #12970, #12971, #12998 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12727, #12731, #12743, #12780, #12797, #12799, #12800, #12805, #12819, #12820, #12821, #12827, #12829, #12830, #12831, #12832, #12848, #12865, #12866, #12871, #12878, #12881, #12897, #12898, #12901, #12916, #12956, #12974, #12979, #12981, #12999, #13001, #13017 | condizione ridondante × 25; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12748, #12749, #12751, #12755, #12759, #12772, #12801, #12802, #12804, #12809, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #13002, #13014, #13015, #13016 | condizione ridondante × 33; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12729, #12733, #12767, #12778, #12867, #12870, #12872, #12873, #12874, #12895, #12899, #12917, #12918, #12919, #12933, #12975 | condizione ridondante × 16 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12894 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=0.9]` | #12732, #12744, #12877, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12738, #12753, #12766, #12769, #12774, #12884, #12885, #12910, #12912, #12941, #12942, #12957, #13005, #13008, #13009 | condizione ridondante × 15 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12794, #12887, #12888, #12963, #12968 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12752 `K <- (Ba<=2, Ca<=1, Na<=0.8, Type<=1) [RHS<=0.9]` | #12750, #12760, #12762, #12817, #12903, #12932 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12863 `K <- (Ca<=0, Mg<=0.7, Si<=1.5) [RHS<=0.9]` | #12756, #12758, #12770, #12782, #12785, #12833, #12864, #12883, #12902, #12907, #12911, #12920, #12938, #12939, #12953, #12954, #13000, #13004, #13018, #13019 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.9 | #12757 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12803, #12807, #12808, #12836, #12838, #12839, #12849, #12882, #12943, #12947, #12958, #12961, #12977, #12982, #12992, #12996 | sbilanciata × 9; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12989 `K <- (Ca<=1, Mg<=0.2, Na<=1.5, Si<=0.9, Type<=2) [RHS<=0.9]` | #12761, #12764, #12779, #12869, #12987, #13012, #13013 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #12763 `K <- (Al<=0.5, Ca<=0, Si<=1.3) [RHS<=0.9]` | #12771, #12985 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12773 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #12765, #12775, #12886 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12796 `K <- (Ca<=1, ID<=15, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #12777, #12859, #12966, #12967, #12984 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12784, #12810, #12811, #12959, #12980, #12995 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12786 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1.5, Si<=1.1) [RHS<=0.9]` | #12788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12853 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1) [RHS<=0.9]` | #12787, #12789, #12790, #12791, #12854, #12856, #12928, #12965 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12924 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.8) [RHS<=0.9]` | #12792, #12846, #12847 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12855, #12858 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12994 `K <- (Ba<=1, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=0.9]` | #12812, #12822, #12823, #12842, #12935, #12936, #12937, #12949, #12976 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12944 `K <- (Ca<=1, Na<=1.5, Si<=0.5, Type<=1) [RHS<=0.9]` | #12816, #12818, #12841, #12900, #12931, #12955 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12962 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12951, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12921 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=1) [RHS<=0.9]` | #12850, #12851, #12890, #12964, #12969 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12986 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12868 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12892, #12893 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13022 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #13023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13046, #13064, #13087, #13143, #13149, #13150, #13289, #13336, #13433, #13434, #13451, #13452, #13532 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13029, #13047, #13048 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13050, #13260 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13027 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.3) [RHS<=0.8]` | #13051 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13053, #13085, #13152, #13254, #13423, #13493, #13524, #13525, #13553 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13030 `K <- (Ba<=0, ID<=7, Mg<=1.3, Si<=1.4) [RHS<=0.8]` | #13106, #13151, #13257, #13337, #13425 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13033, #13045, #13075, #13096, #13168, #13174, #13186, #13187, #13188, #13190, #13191, #13192, #13212, #13236, #13307, #13317, #13371, #13400, #13401, #13406, #13408, #13409, #13481, #13482 | condizione ridondante × 24 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13034, #13185 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13070, #13073, #13091, #13128, #13183, #13210, #13215, #13276, #13299, #13300, #13313, #13315, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 21 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13041, #13189, #13213, #13214, #13301, #13314, #13372, #13373, #13379 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13328, #13469, #13477, #13508 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13044, #13077, #13081, #13097, #13139, #13202, #13216, #13370, #13387, #13458, #13471, #13517 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13253 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13049, #13056, #13227, #13230, #13232, #13255, #13256, #13259, #13424, #13494 | sbilanciata × 5; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13052, #13086, #13144 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397, #13398 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13060, #13063, #13182, #13226, #13527 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13061 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13062, #13345, #13346, #13526, #13528 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13335 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13065, #13066, #13228, #13229, #13339, #13342, #13559 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415, #13516 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13109, #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13071, #13078, #13234, #13294, #13376, #13475, #13505 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13072, #13074, #13324, #13465, #13519 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13222 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #13076, #13134, #13211, #13316 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13082 `K <- (Ba<=2, Ca<=1, Na<=0.5, Type<=1) [RHS<=0.8]` | #13080, #13172, #13518, #13536 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13287 `K <- (Ca<=0, Si<=0.3) [RHS<=0.8]` | #13088, #13388, #13392, #13393, #13422, #13467, #13473, #13509, #13510, #13537, #13570 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13089, #13203, #13275, #13302, #13312, #13321, #13322, #13325, #13354, #13360, #13366, #13367, #13381, #13385, #13419, #13463, #13464, #13504 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13090, #13114, #13165, #13297, #13305, #13306, #13309, #13311, #13332, #13353, #13368, #13369, #13374, #13377, #13386, #13417, #13420, #13503, #13511, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 24 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13158, #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13248 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #13095, #13296, #13326, #13357, #13362 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13391 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13099, #13116, #13207, #13350, #13457, #13496, #13512 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13121, #13208, #13220, #13347, #13421, #13460, #13461, #13514 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13102, #13204, #13209, #13217, #13249, #13303, #13304, #13382, #13533, #13567 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13136, #13137, #13194, #13195, #13348, #13390, #13399 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13583 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #13105 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13412 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13155 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13115 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3, Type<=2) [RHS<=0.8]` | #13298, #13355, #13361 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13140, #13141, #13351 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13118, #13125, #13127, #13349 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13560 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13219 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #13120, #13221, #13459, #13462, #13501 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13131, #13132, #13133, #13206, #13308, #13319, #13320, #13323, #13352, #13358, #13359 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13126, #13218, #13310, #13375, #13378, #13380, #13384, #13513, #13535, #13566, #13569 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13129, #13405 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13145, #13341, #13343, #13450, #13488 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13146 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.5) [RHS<=0.8]` | #13243, #13247, #13290, #13483, #13545 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13147 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13148 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #13489 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13153, #13154 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13164, #13437, #13438 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13163, #13285, #13455, #13582 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13476 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13224, #13241, #13242 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13170 `K <- (Al<=0.1, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13184 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13178, #13440, #13492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13439 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=15, Na<=0.4) [RHS<=0.8]` | #13179, #13344, #13491 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13435 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.5) [RHS<=0.8]` | #13180, #13245 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13250 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1, Si<=1.4) [RHS<=0.8]` | #13244, #13246, #13428, #13484 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13579 `K <- (Ca<=1, ID<=15, Na<=0.5) [RHS<=0.8]` | #13251, #13334, #13427, #13487 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13252 `K <- (Ba<=0, ID<=15, Mg<=0.5, Na<=0.8, Si<=1.4) [RHS<=0.8]` | #13258, #13338, #13426 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13577 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13262 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282, #13431, #13449 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13269 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1) [RHS<=0.8]` | #13270, #13286, #13453, #13485, #13495, #13550, #13552 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13283 `K <- (Al<=0.1, Ca<=1, ID<=12, Si<=1.5) [RHS<=0.8]` | #13543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13538, #13539 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318, #13568 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13340, #13522 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13430, #13542 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523, #13544 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #13584, #13778, #13843, #13844, #13845, #13867, #13940, #13941, #13942, #13944, #13992, #14002, #14014, #14018, #14021, #14030, #14031, #14043, #14047, #14056, #14057, #14058, #14062, #14065, #14067, #14068, #14116, #14216, #14222, #14223, #14225, #14274, #14311, #14313 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #14198 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13587 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13588, #13684, #13740, #14005, #14119 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13592 `K <- (Al<=1.2, Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #14004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13742, #14221 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13606, #13607, #13624, #13722, #14129, #14132, #14232 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #13608, #13702, #13808, #13809, #14133 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13849, #14127, #14131 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13611, #13725, #13731, #13749, #13753, #13875, #13972, #13998, #14059, #14269 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13768, #13839, #13886, #13947, #13989, #14041, #14101, #14139, #14143, #14243, #14270, #14277, #14294, #14295 | condizione ridondante × 17 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13752, #13770, #13772, #13939, #14112, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 19 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14017 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13619, #13837, #13910, #13933, #13958, #13959, #14022, #14117, #14164, #14276 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #13782 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #13620, #13687, #13743, #14025, #14153, #14298 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13789, #13790, #13889, #13901, #13950 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13718, #13900, #13921, #13949, #14302 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13654, #13781, #13785, #13851, #13923, #13945, #13951, #14026, #14249, #14258, #14303 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13625 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.7]` | #13767, #13791, #13982 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13626, #13719, #13798, #13800, #13893, #13894, #13985, #13986 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13765 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #13627, #13632, #13764, #13848, #13977, #13983, #14052 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #13978, #13995, #14080, #14192 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13715 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13629, #13631, #13786, #13887, #14007, #14077, #14259, #14297 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13630 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13766, #13799 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13633, #13691, #13797, #13801, #13981, #13984, #14006, #14260 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13678 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13634, #13651, #13854, #13975, #14186, #14230, #14299 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #14003, #14218 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #13659, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648, #13652, #13653, #13792, #14121, #14229, #14319 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13816 `K <- (Ba<=0, ID<=2, Si<=1.4, Type<=0) [RHS<=0.7]` | #13649, #13788, #13953, #14027, #14049, #14123, #14187, #14317 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13650 `K <- (Al<=1.1, Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.7]` | #14255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14190, #14320 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13755, #14124, #14256 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #13658, #13909, #14036, #14140, #14159, #14163, #14167, #14176, #14183, #14205 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13660 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.7]` | #13904, #14102, #14293 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #14257 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13665, #13870, #13929, #13931, #13987, #14011, #14144, #14265, #14266 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13666, #13668, #13882, #14038, #14039, #14040, #14237, #14241, #14268 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13669 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #14037, #14238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13855, #13973, #13976, #14149, #14185, #14189 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13674 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #13675, #13820 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13676, #13979, #13980, #14098 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14084, #14148, #14193, #14304 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14086 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=1.4, Si<=1.4) [RHS<=0.7]` | #13681, #13968, #14279, #14281 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13682 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=4, Na<=1.5) [RHS<=0.7]` | #14089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13685 `K <- (Al<=1, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #13739, #14199 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13692 `K <- (Al<=1, Ca<=1, ID<=6, Na<=0.8, Si<=1.5) [RHS<=0.7]` | #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14252 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=11, Na<=0.6) [RHS<=0.7]` | #13693, #14082, #14145 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13701 `K <- (Al<=0.2, Ca<=3, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711, #13952, #14094, #14095, #14109 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13896 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13732, #14060, #14070, #14166, #14178 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14113 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #13769, #13841, #13877, #13905, #14069, #14114, #14158 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #13735, #14063, #14064, #14262 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #14072 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13747 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #13748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #13750, #14246 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13763 `K <- (Al<=1.1, Ca<=1, ID<=4, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #13897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13879 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #13773, #13774, #13777, #13911, #13912, #14099 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #13776 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13796, #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13888, #14191 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13795 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.4, Si<=0.8) [RHS<=0.7]` | #14078, #14195 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13825 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.2) [RHS<=0.7]` | #13802, #14321 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13803 `K <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13804, #13891, #13892 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13805 `K <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.4) [RHS<=0.7]` | #13890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13817 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #13806, #14318 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #14130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13814 `K <- (Al<=0.1, ID<=7, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14074, #14085, #14088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #14254, #14261 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13872 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #13831 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13833, #13926, #13930, #14009, #14263, #14328 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13937, #13943, #14042, #14286 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13842, #13866, #13913, #13914, #13934, #13935, #13938, #13964, #13993, #14066, #14138, #14290, #14291 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13857, #13858, #13859, #13862, #13878, #13906, #13908, #13916, #14115, #14137, #14141, #14160, #14206, #14285 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13853 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #13924, #13927, #14008 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13918 `K <- (Al<=0.4, Ba<=0, Na<=0.2, Si<=0.2) [RHS<=0.7]` | #13860, #14107 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14104, #14282, #14287, #14296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13902 `K <- (Ba<=0, Ca<=2, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13903, #14110, #14126, #14151 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13907, #13932, #13960, #14019, #14023, #14118, #14155, #14275 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13915 `K <- (Al<=1.5, Ba<=0, Na<=0, Si<=1.5) [RHS<=0.7]` | #14105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13954, #13955, #13961, #14035, #14053, #14135, #14156, #14161, #14162, #14170, #14171, #14172, #14173, #14179, #14180, #14181, #14182, #14204, #14207, #14211, #14212, #14213, #14214, #14215, #14244, #14248, #14292 | condizione ridondante × 26; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13999, #14054, #14055, #14288 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14010 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #14264 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14188 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.3, Na<=0.8) [RHS<=0.7]` | #14079 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #14165, #14169, #14177, #14236 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14329, #14454, #14458, #14624, #14695, #14698, #14777, #15033, #15255 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14699, #14900, #14955, #14956, #14957, #14958, #14961, #15193 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #14332, #14334, #14335, #14577, #14608, #14649, #14864, #14879 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14341, #14375, #14459, #14461, #14466, #14536, #14565, #14625, #14726, #14790, #14894, #14922, #14987, #15164 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14339, #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15357, #15359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #14442 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14916 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #14345, #14374, #14417, #14450, #14451, #14452, #14455, #14560, #14578, #14583, #14620, #14635, #14692, #14849, #14862, #14865, #14980, #15034, #15053, #15095, #15145, #15146, #15208, #15226, #15256, #15269, #15323, #15342 | condizione ridondante × 28 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #14538, #14540, #14716, #14717, #14719, #15056, #15083, #15086, #15133, #15137, #15181, #15183, #15191, #15209, #15211 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14558 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #14347, #14509, #14515, #14539, #14714, #14715, #15087, #15134, #15135, #15136, #15182, #15190, #15210 | sbilanciata × 5; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14348, #14489, #14490, #14519, #14557, #14559, #14912, #15048, #15054, #15055, #15058, #15103, #15254, #15258 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14867, #15013 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14350, #14415, #14639, #14640, #14642, #14670, #14679, #14844, #14854, #14876, #14997, #15001, #15025, #15121, #15370 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14352 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14363 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14353, #14369, #14482, #14653 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655, #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14356, #14645, #14877, #15015, #15110, #15171, #15371 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14357, #14366, #14414, #14480, #14481, #14599, #14643, #14646, #14647, #14648, #14838, #15123, #15125, #15173 | sbilanciata × 8; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14359, #15002, #15003 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15377 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14361, #14687, #15004, #15005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14362 `K <- (Al<=0.8, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14662, #15000 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770, #14837 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14365, #14370, #14644, #14677, #14840, #14843, #15172 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14371, #15102, #15257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14376 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #14897, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14503, #14898, #14906, #15338 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14633, #14701, #14702, #15065, #15076, #15163, #15339 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14379, #14385, #14430, #14463, #14521, #14671, #15108 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14382, #14402, #14667, #14827, #15175, #15206, #15248 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14425, #14464, #14523, #15107, #15244 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14850 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=1.5) [RHS<=0.6]` | #14389, #14392, #15224, #15280 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14390 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14396, #14411, #14760, #14817, #14819, #14992, #14994, #15022, #15047 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14391 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14768, #14841, #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14393, #14407, #14409, #14410, #15029, #15278 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #14757, #14816, #14991, #15009, #15010, #15012, #15225, #15295 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14395, #14416, #14600, #14767, #14818, #14993 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15247 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14397, #14398, #14399, #14400, #14401, #14638, #14763, #14764, #14814, #14918, #15011, #15016, #15017, #15019, #15023, #15117, #15178, #15228, #15291 | condizione ridondante × 19 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14403 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15021 `K <- (Al<=1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #14404, #14406, #14596, #14847, #15044, #15046 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14405 `K <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14579, #14597, #14848, #15045 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14408 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.6]` | #14598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14641 `K <- (Al<=0.5, Ca<=1, ID<=5, Na<=1.5, Si<=0.4) [RHS<=0.6]` | #14412, #14826, #15180, #15287 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15057 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #14420, #14721, #14722, #14723, #14942, #15036, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14426, #14427, #14429, #14675, #14820, #14821, #14825, #14835, #15106, #15109, #15245 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676, #14680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14437, #14582, #14585, #14587, #14589, #14851, #15018, #15267 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #15084, #15221 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14468 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #14446, #15008, #15126 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15081, #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14478 `K <- (Al<=1.4, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #14448 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14921 `K <- (Al<=0.1, Ba<=0, Na<=0) [RHS<=0.6]` | #14462, #14501, #14554, #14623, #14691, #14796, #14798, #14931, #15035, #15041, #15156, #15199, #15200, #15331, #15333 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #15030 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14469 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #14472, #14766, #14812, #15024, #15229, #15232 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14470 `K <- (Al<=1.4, Ba<=0, ID<=13, Na<=0) [RHS<=0.6]` | #14471, #14592, #14815, #14884, #15118, #15168, #15360, #15361 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14593, #15368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14688, #14873, #14874, #15122, #15176 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14923 `K <- (Al<=0.3, Ba<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14495, #14508, #14805, #14891, #14928, #14930, #15094, #15296, #15298 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14496, #14505, #14517, #15307 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14497 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #14895, #14936, #14938, #14953, #15037 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15085, #15220 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14914 `K <- (Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #14504, #14807, #14892, #14926, #15336 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14962, #15314 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14735, #14737, #14738, #14743, #14755, #15184, #15185, #15187 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14512 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #14720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14516, #15305, #15306 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14881, #15363 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #14658, #15060 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14754, #14786, #14788, #14890, #14966, #15198, #15216, #15219, #15318 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14546, #14551, #14570, #14663, #15217 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14548, #14968, #15204, #15322 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14984, #15101, #15212, #15213 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14727, #14794 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14733 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14792, #15073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #15222 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14574 `K <- (Al<=0.5, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14575, #14576, #14872, #14883 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14590 `K <- (Ba<=0, Ca<=2, ID<=3, Na<=0.8) [RHS<=0.6]` | #15105 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #15167, #15365 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14594 `K <- (Ba<=0, Ca<=4, ID<=1, Na<=0.8) [RHS<=0.6]` | #15177 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160, #15161, #15378, #15385 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14604, #14606, #14929, #14933, #14935, #14937, #14940, #14941, #14949, #15089, #15090, #15259, #15300, #15302, #15303, #15304 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14605 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14934, #14939, #14952, #14971, #14972, #14973, #14974, #15040, #15088, #15301, #15325, #15326 | sbilanciata × 11; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14607 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0, Si<=1) [RHS<=0.6]` | #14946, #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868, #15027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15364 `K <- (Ba<=0, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869, #14875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14659 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #15311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15334 `K <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #14665 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14666, #14822, #14823, #14995, #15169, #15249 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14672 `K <- (Ca<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=0.6]` | #14678, #14860, #15026, #15373 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14689, #15174 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14712 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #14686, #15098, #15252 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14700, #14746, #14749, #14779, #14781, #14959, #15192 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15372 `K <- (Ba<=1, ID<=3, Na<=0.2, Si<=1.4) [RHS<=0.6]` | #14704, #14705 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14710 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #15014 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15186 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.5, Type<=1) [RHS<=0.6]` | #14736 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744, #14750, #15072, #15075 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14745, #14747, #14778, #14783, #15194, #15214, #15218 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #14748, #14963, #15195, #15315 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14753, #14967, #15196, #15197, #15319 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15227 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14761, #14765, #15293, #15294 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14762 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14771, #14828, #14846, #14996, #14998, #15020, #15120 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14927, #15297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14809, #15308, #15309 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #15292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #14842, #15366 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14871 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #15170 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14965 `K <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #15317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14970, #15320 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15343 `K <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.5) [RHS<=0.6]` | #14976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15116 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #15028, #15119 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15310 `K <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #15038, #15039 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15390, #15392, #15393, #15490, #15491, #15506, #15510, #15526, #15530, #15595, #15638, #15657 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15394, #15429, #15522, #15545, #15599, #15637 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15396, #15428, #15433, #15434, #15454, #15463, #15495, #15528, #15531, #15547, #15591, #15600, #15603, #15611, #15612, #15618, #15625, #15629, #15635, #15653, #15656 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15622, #15630, #15649 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15403, #15467, #15578 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15667 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.5]` | #15409, #15511, #15524 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15464 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #15605, #15633 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15498 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0) [RHS<=0.5]` | #15494, #15500, #15620 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15624 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15615, #15654 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15628 `K <- (Ba<=1, ID<=15, Na<=0, Si<=0.3) [RHS<=0.5]` | #15659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15685, #15761, #15797, #15803, #15875 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15791 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.4]` | #15675, #15789, #15824, #15826 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15681 `K <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #15722, #15723, #15724, #15768, #15770 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #15900, #15918, #15958, #16007, #16020, #16022, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.3 | #15901 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #15930, #15953, #15971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #16009, #16016, #16032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #16021 `K <- (Ba<=1, ID<=15, Na<=0, Si<=0.3, Type<=0) [RHS<=0.3]` | #16028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245, #16259, #16272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16232 `K <- (Al<=0.1, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.2]` | #16130, #16176, #16202 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #16162 `K <- (Ca<=2, ID<=15, Na<=0, Si<=0.3, Type<=0) [RHS<=0.2]` | #16136, #16279, #16285, #16286 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 11 | #16481 `Ca <- (RI<=1.5) [RHS<=11]` | #16479, #16480, #16482, #16483, #16484 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16490 `Ca <- (Type<=4) [RHS<=10]` | #16485, #16486, #16489 | sbilanciata × 3 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16491, #16493, #16494, #16496, #16497, #16498, #16499, #16501, #16503, #16505, #16507 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502, #16504 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16508 `Ca <- (Al<=0.4) [RHS<=8]` | #16537, #16538 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16510, #16513, #16515, #16525, #16532, #16533, #16536 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16512, #16514, #16516, #16519, #16520, #16521, #16524, #16527, #16530, #16535 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16540 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #16558, #16594 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16610 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16544, #16548, #16554, #16561, #16573, #16584, #16586, #16600, #16602, #16608, #16611, #16614, #16628 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16546 `Ca <- (Mg<=1.5, Na<=0.6) [RHS<=7]` | #16627 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16577 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16551, #16557, #16574 | sbilanciata × 4 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16572, #16578, #16603, #16612 | condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16597 `Ca <- (ID<=14, K<=0.4, Na<=0.8) [RHS<=7]` | #16559, #16560 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16563 `Ca <- (ID<=6, Na<=1.1) [RHS<=7]` | #16596, #16598 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16618, #16620 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16609, #16617, #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16632 `Ca <- (Al<=0.7, Na<=1.5, Si<=0.5) [RHS<=6]` | #16633, #16666, #16742 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16669, #16686, #16760, #16765 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16638 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #16643, #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16684, #16766, #16793 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645, #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16648 `Ca <- (Mg<=1.5, Si<=0.2, Type<=4) [RHS<=6]` | #16678, #16720 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16650, #16682, #16725, #16783 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16653, #16654, #16661, #16695, #16721, #16722, #16726, #16732, #16734, #16741, #16744, #16762, #16764, #16780, #16782, #16788 | condizione ridondante × 17 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16657, #16663, #16723, #16738, #16739 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16658, #16664, #16740 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16719, #16736, #16763 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16750, #16789 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16717 `Ca <- (ID<=15, Mg<=1.5) [RHS<=6]` | #16672, #16708, #16709, #16711, #16712, #16786, #16802 | condizione ridondante × 7 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16674, #16754 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16735 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16676 `Ca <- (ID<=4, Na<=1.5) [RHS<=6]` | #16689, #16790 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16728, #16731, #16784 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16690 `Ca <- (K<=0.3, Na<=0.2) [RHS<=6]` | #16759 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16694, #16714, #16776 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16704, #16705, #16707, #16803 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16713 `Ca <- (Ba<=1, Na<=0.6, Si<=0.5) [RHS<=6]` | #16813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16716 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #16812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16799 `Ca <- (Al<=0.4, K<=0.4, Si<=1.1, Type<=4) [RHS<=6]` | #16767, #16768, #16769, #16798, #16800 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16781 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16787 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #16794, #16796 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16817, #16953, #16959, #16960 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #16821, #17117, #17118, #17119, #17185 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 5 | #16822 `Ca <- (Al<=0.3, Na<=1.5, Si<=0.1) [RHS<=5]` | #16832, #17041 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16827, #16846, #16847, #16866, #16893, #16918, #16922, #16933, #17003, #17004, #17006, #17007, #17020, #17046, #17065, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16829 `Ca <- (Al<=0.8, Na<=0.6, Si<=0.1) [RHS<=5]` | #16831, #16943, #17076 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16830 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.1) [RHS<=5]` | #16853, #16917, #16932, #16992, #17019, #17079, #17137 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16842, #16871, #16872, #16883, #16884, #16901, #16905, #16907, #16908, #16910, #16911, #16926, #16955, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17075, #17092, #17094, #17098, #17107, #17143, #17160, #17168, #17175, #17197, #17198, #17199 | condizione ridondante × 35; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17120 `Ca <- (K<=0.2, Mg<=1.5, Type<=3) [RHS<=5]` | #16837, #16904, #17096, #17097, #17196 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16840 `Ca <- (Mg<=0, Na<=0.3) [RHS<=5]` | #17067, #17158 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16870, #16886, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16848 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Na<=0.9, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16851, #16852, #16856, #16874, #16877, #16974, #16976, #16977, #16981, #17128, #17131, #17132, #17178 | condizione ridondante × 14 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16850, #16857, #16875, #16876, #16975, #16982, #16983, #16984, #16987, #16988, #17084, #17086, #17088, #17089 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16858, #16861, #17053 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17051 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #16859, #17050 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16862, #16916, #16972 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869, #17109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17100 `Ca <- (ID<=15, K<=0.2, Mg<=1.5) [RHS<=5]` | #16873, #16878, #16928, #17012, #17172 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16892 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17009 `Ca <- (ID<=15, K<=1.5, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16895, #17124, #17126, #17170, #17181, #17182 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17083 `Ca <- (Al<=0.2, ID<=14, Si<=0.6) [RHS<=5]` | #16896, #17071, #17171, #17173 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16902 `Ca <- (Al<=1.5, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #17121, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16903 `Ca <- (Al<=0.1, Mg<=1.5, Type<=4) [RHS<=5]` | #16947, #16998 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #16913, #17029 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16927 `Ca <- (Al<=1.5, ID<=10, Mg<=1.5) [RHS<=5]` | #16958, #16978, #17099, #17101, #17103 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #17033, #17077, #17142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16930 `Ca <- (K<=1.3, Na<=0.1, Si<=0.7) [RHS<=5]` | #17078, #17156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #17037, #17038 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16934 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17032 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17080 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #17030, #17140 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16938 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #17023 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16939 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #17034 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #17027, #17035, #17036, #17039, #17042 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #17070, #17095, #17145 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #17104 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16950 `Ca <- (Al<=0.4, ID<=2) [RHS<=5]` | #17062, #17102 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17144, #17146, #17176 | sbilanciata × 6 |
| RHS=Ca, soglia 5 | #16957 `Ca <- (Al<=0.7, K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=5]` | #16991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16966 `Ca <- (Al<=0.1, K<=0.5, Si<=0.6, Type<=0) [RHS<=5]` | #16969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16970, #16971, #17049, #17052 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #17129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16980 `Ca <- (Al<=0.3, ID<=14, Na<=0.6, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17127, #17179, #17193, #17195 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16997 `Ca <- (Al<=1, Mg<=1.5, Na<=0.3) [RHS<=5]` | #17125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #17136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #17134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #17133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #17135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17031 `Ca <- (Al<=0.7, K<=1.2, Na<=0.9, Si<=0.2) [RHS<=5]` | #17141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #17091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17204 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Na<=1.5) [RHS<=4]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17245, #17285, #17334, #17363, #17370, #17393, #17429, #17435, #17519, #17533, #17610 | condizione ridondante × 12 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17312, #17313, #17315, #17346, #17476, #17592, #17596, #17675 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17211 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #17594 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17336, #17448, #17457, #17460, #17558, #17565, #17667 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17332, #17356, #17512, #17557, #17560, #17609, #17618, #17648 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17217 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17218 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.2, Type<=4) [RHS<=4]` | #17343, #17421, #17547, #17606 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17516 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17439 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.9) [RHS<=4]` | #17223, #17437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17226, #17227, #17228, #17229, #17232, #17233, #17234, #17235, #17236, #17237, #17240, #17262, #17263, #17264, #17265, #17266, #17267, #17268, #17269, #17270, #17271, #17272, #17397, #17398, #17399, #17400, #17401, #17402, #17404, #17405, #17411, #17662 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17395, #17407, #17520, #17626 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17231 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Na<=1.3, Si<=1) [RHS<=4]` | #17260, #17396 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17475, #17478, #17486, #17534, #17591 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17583, #17658 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17570 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #17241, #17403, #17406, #17408, #17502, #17504, #17509, #17573, #17578 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17637 `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17278, #17321, #17326, #17330, #17333, #17335, #17337, #17338, #17358, #17360, #17443, #17444, #17445, #17446, #17447, #17451, #17461, #17464, #17467, #17468, #17469, #17470, #17530, #17531, #17611, #17615, #17636, #17638, #17666, #17668, #17669, #17672 | condizione ridondante × 20; sbilanciata × 13 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17362, #17450, #17459, #17501, #17529, #17564, #17671 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17249, #17250, #17465, #17532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17325, #17543, #17555, #17556, #17563 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17422 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.3, Si<=1) [RHS<=4]` | #17254, #17417, #17471 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17416 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=4]` | #17255 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17472 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17621 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #17257 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17281 `Ca <- (Ba<=2, K<=1.5, Mg<=0, Na<=1.4, Si<=1.1) [RHS<=4]` | #17511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17282, #17357, #17449, #17527, #17528 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17614, #17650, #17651 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17352 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #17286, #17299, #17484, #17485, #17513 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17290, #17292, #17302 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293, #17304, #17491, #17492 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17295, #17494, #17498, #17500 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17303 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17305, #17350 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17419, #17602, #17620 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17617 `Ca <- (Mg<=1.2, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #17323, #17328, #17619 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17652 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17329, #17579, #17580, #17656 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17546 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=4]` | #17340, #17379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17341, #17344, #17553, #17600, #17641, #17643, #17646, #17647 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17544 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.3, Type<=2) [RHS<=4]` | #17342, #17510, #17545, #17598 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17345, #17354, #17355 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17361 `Ca <- (Al<=0.4, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17462, #17670 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17482 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17371 `Ca <- (K<=1.3, Na<=0.5, Si<=0.1) [RHS<=4]` | #17480 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17452, #17479, #17481, #17483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17575 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17377, #17378, #17525, #17645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17382 `Ca <- (Al<=0.4, K<=1.5, Mg<=1.5, Na<=0.9) [RHS<=4]` | #17380, #17605, #17654, #17655 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17561, #17642 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17387 `Ca <- (Al<=0.5, K<=1.5, Mg<=1.5, Na<=0.5) [RHS<=4]` | #17653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17388, #17603, #17644 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17391 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #17604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17415 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.5, Si<=0.2) [RHS<=4]` | #17414, #17418, #17622, #17623, #17639 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17434 `Ca <- (Na<=0.3, Si<=0.2, Type<=2) [RHS<=4]` | #17515 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17505 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17569 `Ca <- (ID<=4, K<=0.2, Na<=1.3) [RHS<=4]` | #17508 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17590, #17657, #17664 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19005 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.5) [RHS<=3]` | #17681 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17682, #19069 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18297 `Ca <- (ID<=4, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=3]` | #17683, #18306, #18929, #18930 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18473 `Ca <- (ID<=15, Mg<=0.7, Na<=1.5, Si<=1.4) [RHS<=3]` | #17684, #17685, #17686, #17959, #18286, #18292, #18293, #18298, #18299, #18300, #18301, #18302, #18303, #18304, #18308, #19104 | condizione ridondante × 16 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17687, #17963, #18490 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18449 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #17688, #18330, #18338, #18339 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #17689, #17696, #18937 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17690 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Na<=1.5) [RHS<=3]` | #17693, #17781, #18213, #18241, #18316, #18329, #18938, #19042, #19116 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17691 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17692 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #17694, #18079, #18120, #18121, #18122, #18269, #18415, #18558, #18675, #18730, #18866, #18943, #18996, #19088 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #17932, #17942, #18115, #18216, #18276, #18405, #18410, #18424, #18425, #18432, #18546, #18555, #18559, #18742, #18780, #18824 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #17701 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #17957, #18070, #18210, #18349, #18406, #18417, #18565, #18567, #18793, #18816 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721, #17830, #18560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17705 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17706, #17769, #17771 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17707, #17773, #17774, #17775, #17994, #18957 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18296, #18491, #18589, #18701, #18702, #18704, #18858 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17712, #17983, #17984, #17986, #17990, #18495, #18506, #18587, #18588, #18591, #18696, #18700, #18762, #18864 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18504 `Ca <- (ID<=13, K<=1.4, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17713, #18649 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18887 `Ca <- (ID<=2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=3]` | #17714 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17869, #17870, #17873, #17876, #17892, #17913, #17917, #18138, #18150, #18166, #18180, #18218, #18222, #18225, #18249, #18252, #18255, #18264, #18265, #18418, #18593, #18595, #18610, #18613, #18835, #18982, #18993, #18998, #19089 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #18990, #18991 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #18077, #18173, #18184, #18983, #18989 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18251 `Ca <- (Al<=0.1, K<=1.1, Mg<=1.5, Si<=0.1) [RHS<=3]` | #17724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17725, #17726, #17727, #17728, #17729, #17731, #17732, #17733, #17734, #17739, #17742, #17743, #17744, #17745, #17746, #17755, #17838, #17840, #17851, #17853, #17855, #17997, #18162, #18284, #18365, #18371, #18380, #18385, #18389, #18392, #18561, #18663, #18728, #18890, #19006, #19095, #19097 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17740, #17741, #17846, #17847, #18156, #18377, #18381, #18665, #19015, #19019 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17754, #18155, #18311, #18313 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17753 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #17835, #17839, #17850, #17852, #17854, #17856, #18002, #18161, #18163, #18285, #18368, #18372, #18382, #18386, #18390, #18395, #18403, #18413, #18562, #18666, #18729, #18871, #18879, #18880, #18881, #19003, #19020, #19098, #19100, #19101 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #17757, #18291 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #17761, #17872, #17877, #18578, #18603, #18604 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17768 `Ca <- (Al<=0.5, K<=0, Na<=1.1, Type<=0) [RHS<=3]` | #17880, #17895, #17908, #17909, #18360, #18598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17770 `Ca <- (ID<=15, K<=1.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #19112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17772 `Ca <- (ID<=9, K<=1.5, Mg<=1, Si<=1.1) [RHS<=3]` | #19004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17776, #17777, #17995, #18309, #19032 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18242 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17782, #17788, #18012, #18029, #18687 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18521 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #17783, #17787, #18258, #18515 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17784, #17789, #18357, #18569, #18575, #18577, #18580, #19124 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #17795, #17958, #18026, #18049, #18090, #18108, #18457, #18684, #18811, #18910 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #17796, #17834, #17939, #18089, #18097, #18101, #18430, #18431, #18621, #18623, #18625, #18627, #18678, #18683, #18693 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #17797 `Ca <- (Ba<=1, Mg<=0.7, Na<=1.2, Si<=1, Type<=2) [RHS<=3]` | #17811, #18127, #18441, #18554, #18893 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17798, #17800, #17923, #17929, #17938, #18048, #18085, #18437, #18895 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18803 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #17799, #17935, #18018, #18805 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #18062 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18557 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1.5) [RHS<=3]` | #17803, #17824, #17952, #18549, #18566, #18900, #18961 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #17804, #18052, #18055, #18063, #18109, #18126, #18130, #18153, #18436, #18840, #18928 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18149 `Ca <- (K<=1.3, Mg<=1.2, Na<=1, Si<=0.3, Type<=4) [RHS<=3]` | #17805, #18148 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17806, #18031, #18032, #18040, #18044, #18045, #18064, #18183, #18187 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18135 `Ca <- (K<=0.6, Mg<=1.5, Na<=1, Si<=1.4, Type<=1) [RHS<=3]` | #17807, #18136, #18142, #18151 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17822 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #17809, #18124, #18920 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17810 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #17821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17812, #17814, #17950, #18248, #18404, #18440, #18463, #18519, #18830, #19035 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18179 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=3]` | #17813, #17815, #17816, #18137, #18139, #18146, #18178, #18833, #18834, #18836 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17819 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.3, Si<=1.4, Type<=3) [RHS<=3]` | #17820, #18110, #18144, #18426, #18427, #18428, #18438, #18924 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #18103, #18104, #18143, #18185, #18904, #18907 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17827 `Ca <- (Al<=0.6, Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.3, Type<=3) [RHS<=3]` | #17826, #17828 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17833, #18172, #18181, #18682, #19034, #19120 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17836, #17837, #18158, #18378, #18873, #18876, #19017, #19021 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #17841 `Ca <- (Al<=0.9, ID<=7, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17843, #17844, #17860, #18281 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17842 `Ca <- (Al<=0.9, ID<=11, K<=0.2, Na<=0.7, Si<=1.5) [RHS<=3]` | #18280 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18282, #19067 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17861, #17931, #17934, #18100, #18442, #18601, #18619 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17863, #18654, #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #17864, #17886 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17868, #17874, #17888, #17896, #17911, #18232, #18362, #18611 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #17875, #18361, #18363, #18608, #18617, #18618 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17879 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17882 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #17884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17885, #17903, #18219, #18226, #18236, #18655 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17898 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #17900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #18931 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18616 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #17905 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17906 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18240, #18986, #19075, #19084, #19133 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17945, #17956, #18083, #18429 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #17920, #17921, #18017, #18020, #18025, #18036, #18037, #18050, #18066, #18072, #18106, #18123, #18131, #18132, #18152, #18169, #19119, #19127 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17922, #18038, #18129, #18175, #18733, #18822, #19126 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18541 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=3]` | #17924, #17936, #18084, #18086, #18087, #18091, #18092, #18093, #18095, #18098, #18543, #18894, #18899, #18911, #18912 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17925, #17927, #18921, #18926 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17926, #18247, #18447, #18461, #18517, #18814 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #17928, #18524, #18525, #18526, #18528, #18529, #18530, #18536, #18539, #18540, #18542, #18544, #18548, #18918 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17930, #18096, #18527, #18551, #18552, #18622, #18686, #18903, #18919 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18021, #18030, #18053, #18054, #18094, #18812 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17940 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17941, #18046, #18433, #18435, #18460, #18553, #18689, #18917, #19036, #19132 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18734 `Ca <- (K<=1.5, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=3]` | #17943, #18547, #18940 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18128 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=4) [RHS<=3]` | #17944, #18047, #18545, #18680, #19129 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #17946 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=3]` | #17947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17948, #17949, #18060, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17951, #18140, #18444 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18732 `Ca <- (K<=1.5, Mg<=0, Na<=1.3, Type<=0) [RHS<=3]` | #17953, #18843 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17965 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #18581 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17973, #18294, #18305, #18470, #18471, #18584, #18638, #18874, #18878 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #17982, #18154, #18164, #18364, #18370, #18376, #18384, #18388, #18710 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17974, #18586, #18703, #18709 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17992 `Ca <- (Al<=0.8, ID<=14, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17975, #17981, #18307, #18492, #18493, #18496, #18503, #18507, #18511, #18512, #18585, #18592, #18650, #18705, #18706, #18707, #18708, #18711, #18712, #18713, #18715, #18716, #18718, #18760, #18763, #18764, #18859, #18860, #18861, #18863, #18865 | condizione ridondante × 22; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17985, #19002, #19009, #19070 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17988 `Ca <- (Al<=1.2, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=3]` | #17989, #18509, #18510, #18590, #18717, #18862 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18088, #18620, #18964 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18013 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=3]` | #19134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18771 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.3, Na<=1.4, Type<=3) [RHS<=3]` | #18014, #18024, #18963, #18968 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18016, #18051, #18105, #18769, #18770, #18789, #18792, #18962 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18019 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18041 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=1, Si<=0.9) [RHS<=3]` | #18022, #18035 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18196, #18768, #18905 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18244 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #18028, #19122 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18033, #18075, #18947, #18949, #19094 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18039 `Ca <- (Al<=0.8, K<=1.1, Mg<=1.3, Na<=0.4, Si<=1.5) [RHS<=3]` | #18043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #18057, #18125 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19130 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.5, Si<=0.5, Type<=3) [RHS<=3]` | #18059, #18690 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18411 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18061, #18556, #18832 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18751 `Ca <- (K<=0.2, Mg<=1.5, Na<=1, Type<=2) [RHS<=3]` | #18065, #18133, #18207, #18328, #18788, #18799, #18841, #18902, #19046, #19064 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18819 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #18071, #18113, #18114 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18076, #18355, #18531, #18532, #18533, #18801, #19066 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18977 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1, Type<=1) [RHS<=3]` | #18078, #18939, #19123 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18080, #18081, #18439, #18915, #19000 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #18102, #18827 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18107, #18189, #18676, #18692, #18766, #18934, #19114 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #18111 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18112 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.9, Si<=0.6, Type<=4) [RHS<=3]` | #18116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #18434 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #18118, #18182 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #18147, #18458, #18624, #19121 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18167 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=3]` | #18464 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18462, #18691, #19125 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18190, #18206, #18626 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18191, #18322, #18765, #18772, #18800, #18906, #18958, #18965, #18967, #19045, #19048, #19051 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18652, #18784, #18959, #18960 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18195 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #18798, #18901 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18197, #18198, #18217, #18791, #18795, #18796 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18199 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.3, Type<=3) [RHS<=3]` | #18200, #18201, #18204, #19062 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18202 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.3, Type<=4) [RHS<=3]` | #18534, #19049 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18203, #18535, #18537, #18685, #18908, #18966, #19047, #19050 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18205 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #18208, #18787 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18209 `Ca <- (Al<=0.5, Ba<=2, Mg<=1.5, Na<=0.2, Type<=4) [RHS<=3]` | #18790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18211 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18214, #19063 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19044 `Ca <- (Al<=0.5, Ba<=1, K<=1.1, Mg<=0.2, Na<=1) [RHS<=3]` | #18215, #19065 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18656 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #18233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #18609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18250 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18254 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Si<=0.1) [RHS<=3]` | #19001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18266 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18596, #18648 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18268 `Ca <- (Ba<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18612, #18653, #18657, #18660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18275, #18351, #18352 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18278 `Ca <- (Ba<=0, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #18288, #18289, #18310, #18369, #18375, #18383, #18387, #18391, #18472, #18475, #18500, #18727, #19103 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18502 `Ca <- (ID<=13, K<=1.5, Mg<=0.8, Na<=0.4) [RHS<=3]` | #18295 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #19041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #19043 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18326 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Na<=1) [RHS<=3]` | #18743, #19055, #19056, #19057 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18331 `Ca <- (Al<=0.3, K<=1.1, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18354, #18774 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #18336, #18942, #18948 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18745 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.5, Type<=4) [RHS<=3]` | #18340, #18781, #19059 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18345 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18342, #18746, #18748, #18782, #18783, #19060, #19061 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18456 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #18353, #18845, #18992, #19086 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18443 `Ca <- (Ba<=2, K<=1.4, Mg<=1.5, Na<=0.4, Si<=0.4, Type<=5) [RHS<=3]` | #18925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #19012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18888, #19025 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #18753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18494, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18523 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18516 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #19078, #19093 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18520 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #18677 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19073 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.3, Si<=0.3) [RHS<=3]` | #18522 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #18978, #18985, #19074, #19090 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18643 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=1.4) [RHS<=3]` | #18645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #18884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18914, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18909 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951, #18952 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18755 `Ca <- (ID<=5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #19113 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #19033 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18821 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #18842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18897 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=1.2, Si<=1, Type<=3) [RHS<=3]` | #18896, #18898, #18913 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19131 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=3]` | #18922, #19118, #19128 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18976 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #19115 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #19284, #19441, #19740, #19741, #19742, #20422, #20500, #20933, #21055, #21056, #21057, #21391, #21412, #21413, #21416, #21418, #21422 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19146, #19419, #19430, #19717, #19735 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19164 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1.5, Si<=1.5) [RHS<=2]` | #19150, #19166, #19727, #19730, #19732, #21521 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19155 `Ca <- (Al<=0.1, ID<=8, K<=0.1, Si<=1.5, Type<=0) [RHS<=2]` | #19156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19159, #19207, #19216, #19218, #19227, #19266, #19290, #19317, #19628, #19633, #19665, #20166, #20173, #20299, #20455, #20462, #20469, #20475, #20530, #20531, #20533, #20534, #20535, #20536, #20537, #20539, #20543, #20544, #20580, #20609, #20780, #20784, #20791, #20796, #20801, #20803, #20812, #20813, #20817, #20818, #20913, #20985, #20994, #20997, #20998, #20999, #21007, #21011, #21017, #21019, #21033, #21041, #21043, #21044, #21045, #21074, #21081, #21085, #21087, #21089, #21092, #21095, #21096, #21165, #21179, #21302, #21394, #21520, #21522 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19160, #19161, #19181, #19200, #19205, #19206, #19215, #19217, #19226, #19234, #19268, #19305, #19464, #19501, #19511, #19555, #19674, #19704, #19705, #19711, #19791, #19792, #19793, #19797, #19875, #20416, #20691, #21160, #21166, #21283, #21380 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19165, #19167, #19168, #19232, #19241, #19244, #19255, #19258, #19259, #19260, #19288, #19289, #19291, #19292, #19293, #19307, #19308, #19309, #19313, #19315, #19603, #19604, #19605, #19613, #19677, #19678, #19679, #19681, #19682, #19700, #19701, #19702, #19703, #20454, #21285, #21292, #21293, #21294, #21296, #21306 | condizione ridondante × 36; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19169 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19240, #19256, #19314, #19680 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19170 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19242, #19246, #19257, #19294, #19319, #19606, #19610, #19612, #19684, #19699, #20390, #20458, #20463, #20465, #21295 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19171 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243, #19689, #19691, #21288, #21299 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19172, #19175, #19180, #19410, #19411, #19412, #19421, #19422, #19426, #19433, #19446, #19637, #19646, #19663, #20630, #20641, #20651, #20816, #20892, #20945, #20946, #20950, #20951, #20952, #21023, #21024, #21025, #21026, #21037, #21079, #21088, #21090, #21093, #21262 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #19173 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1.5, Si<=1.5) [RHS<=2]` | #20446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19174 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=1.5, Si<=0.9) [RHS<=2]` | #20180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19179, #19251, #19295, #19634, #19635, #20459, #20797, #20799, #20800, #21012, #21014, #21015, #21016, #21163, #21164, #21170 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #19189, #20330, #21348, #21444 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20614 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19185, #20524 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19186 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #20055, #20058, #20721 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19191 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19516, #19533, #20410, #20560 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19193 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19449, #19465, #19486, #19492, #19515, #19552, #19941, #19979, #19982, #19996, #20120, #20341, #20351, #20352, #20513, #20562, #20571, #20576, #20582, #20688, #20927, #21098, #21133, #21475 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19210, #20788, #20992, #21075, #21076 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19614, #19617, #19623, #20448, #20547, #20633, #20814, #20879, #20912, #20993, #21073 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #20640, #20648, #20652, #20806, #20811, #21006, #21078, #21082, #21091 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19214, #19221, #19222, #19638, #19668, #20646, #20649, #20650, #20795, #20807, #21002, #21008, #21009, #21010, #21028, #21034, #21080, #21084, #21167 | condizione ridondante × 15; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19237 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19287, #19311, #19664, #19676, #19696, #21300 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19245, #19247, #19299, #19302, #19320, #19607, #19683, #19685, #19687, #21297 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19248 `Ca <- (Al<=0.8, Ba<=0, ID<=13, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19296, #19316, #19686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20429 `Ca <- (ID<=8, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19249, #19300, #19304, #19611, #19688, #20427, #20430, #20464, #21298, #21301 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19250, #19252, #19253, #19298, #19312, #19608, #19670, #19693, #19697, #19698 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20453 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.8) [RHS<=2]` | #19254 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19264, #19265, #19341, #19343, #19358, #19468, #19550, #19571, #19572, #19576, #19579, #19590, #19767, #19768, #19775, #19817, #19877, #19878, #19883, #19884, #19916, #19917, #19918, #19928, #19930, #19931, #19939, #19940, #19994, #20128, #20288, #20289, #20355, #20358, #20361, #20362, #20364, #20375, #20403, #20405, #20481, #20554, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20840, #20841, #20861, #20865, #20875, #20876, #20907, #20962, #20969, #20970, #20971, #20972, #20973, #20984, #21147, #21158, #21159, #21258, #21361, #21367, #21392, #21426, #21458, #21492, #21525, #21552, #21553, #21554 | condizione ridondante × 78 |
| RHS=Ca, soglia 2 | #19286 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #21309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19301 `Ca <- (ID<=11, K<=0.4, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21420 `Ca <- (Ba<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #19306, #19669, #20628, #21304, #21305, #21307, #21561 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20456 `Ca <- (Ba<=0, ID<=15, Mg<=0.6, Na<=0.8, Si<=1.4) [RHS<=2]` | #19310, #20457 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19318, #19609, #20421, #20431 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19823, #20009, #20089, #20857 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19344 `Ca <- (Al<=0.6, Ba<=1, K<=0.4, Mg<=1, Si<=0.1) [RHS<=2]` | #19377, #20860 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20873, #21244, #21257 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20723 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Na<=1.5, Si<=1.4) [RHS<=2]` | #19351, #19352, #20708, #20724 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19360 `Ca <- (Al<=1.5, Ba<=0, K<=0.4, Mg<=0, Si<=0.2) [RHS<=2]` | #19829, #20239, #20623, #21524 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19374 `Ca <- (Al<=1.1, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.6, Type<=2) [RHS<=2]` | #19363, #19375 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19365 `Ca <- (Al<=1.1, Ba<=1, K<=0.3, Mg<=0, Na<=1.5, Si<=0.7, Type<=4) [RHS<=2]` | #19367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19557 `Ca <- (Ba<=0, K<=1.5, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #19368, #19491, #20756 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19513 `Ca <- (Ba<=0, K<=1.5, Mg<=0.4, Na<=1, Si<=0.9) [RHS<=2]` | #19369, #19370, #20743 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19373, #20026, #20044, #20060, #20067, #21180 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19378, #19537, #19556, #19561, #20051, #20062, #20084, #20088, #20096, #20101, #20102, #20109, #20587, #20588, #20592, #21335, #21432 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19769 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.4, Na<=1.3, Si<=0.2) [RHS<=2]` | #19380, #20200, #20223, #21189 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20706 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=1.3, Si<=0.7) [RHS<=2]` | #19381, #19394, #20078, #20707, #20741, #21223, #21235 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19771 `Ca <- (Al<=0.3, K<=0.8, Mg<=1, Na<=1.4, Si<=0.2) [RHS<=2]` | #19382, #19385, #19386, #19780, #20012, #20025, #20212, #20219, #20224, #20729, #21191, #21215, #21221 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19383, #19387, #20079, #20225, #20235, #20745, #21187 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19384, #19820, #20077, #20221, #20222, #20674, #20689, #20705 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #20091, #20094, #20673, #20677, #21241 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19389, #20021, #20028, #20033, #20034, #20036, #20092, #20105, #20686, #21209, #21210, #21240 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20159 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19390, #19454, #20124, #20138, #20140, #20190, #20243, #20244, #20263, #20309, #20315, #20318, #20589, #20594 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20711 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #19393, #21229 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20296 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.1, Type<=4) [RHS<=2]` | #19395, #20295, #20297, #20298 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20313, #20597, #21255, #21256 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21280 `Ca <- (ID<=6, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=2]` | #19402, #19404, #19424, #19439, #19719, #19739, #20955, #20956, #21404 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19409 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #20170, #20944, #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19416 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.5, Si<=1.1) [RHS<=2]` | #19437, #19721, #19734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #19444, #20645, #20819, #20898, #21265 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19447 `Ca <- (Al<=0.9, ID<=3, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #20177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20325 `Ca <- (K<=1.3, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #21355, #21357, #21427, #21546 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19455 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #19452, #19512, #19812, #20118, #20130, #20146, #20184, #20217, #20578, #20581 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19920, #19967, #20121, #20123, #20126, #20188, #21196, #21224 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #19457, #20575, #21201, #21339, #21344 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19459, #19469, #19521, #20709, #21203, #21204 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19476, #19477, #19479, #21251, #21252, #21254 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19462, #19534, #20334, #20701, #20727, #20765, #21222 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19921, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20577, #20923, #21112, #21115, #21141, #21142, #21143, #21336, #21433 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19467, #19480, #19551, #19554, #20259, #20564, #20568, #20579, #20726, #20755 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19483, #20153 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19478, #20150, #20152, #20327, #20917, #21136 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #19481, #20337, #20593, #21340, #21342, #21343, #21345, #21439 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19542, #20739 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19487 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.4, Type<=2) [RHS<=2]` | #19547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #20099, #20591, #20595, #21233 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19528 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #19490, #19527, #19553, #19563, #20720, #20722, #20749 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19495, #19562, #19841, #20015, #20206, #20238, #20919, #21100, #21114, #21332, #21450 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19855, #19885, #20196, #20209 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #20020 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19499 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.3, Si<=1.1) [RHS<=2]` | #19500, #19522, #20019, #20022, #20023, #20045, #20103, #20583 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19909, #21494 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #19800, #20694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19505 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.4, Si<=1.5) [RHS<=2]` | #19536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20713 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #19507, #21231 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19508 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=2]` | #20047, #20737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #20059 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19510 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.2, Si<=1.4) [RHS<=2]` | #19837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19517, #21337, #21341, #21436, #21451 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19546 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19518, #20081, #20095, #20585, #20596 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20703 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #19523, #20005, #20668, #20753, #20777, #20852, #20981, #21429 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #20104 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19525 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #20742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19526 `Ca <- (Ba<=0, K<=0.4, Mg<=1.3, Na<=0.9, Si<=0.7) [RHS<=2]` | #20052 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19530 `Ca <- (Ba<=0, K<=0.4, Mg<=1.3, Na<=0.3, Si<=1.1) [RHS<=2]` | #20925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20331 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #19531, #21346, #21347, #21438 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19548, #20085, #20087, #20744 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19538 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #20008, #20856, #20867 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19549, #19773, #19781, #19824, #19828, #19856, #19859, #19865, #19866, #19867, #19882, #20302, #20383, #20385, #21530, #21540 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #20086, #21234 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #20700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19559 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.9, Si<=1.5) [RHS<=2]` | #20006, #21334, #21431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19582, #19587, #20154, #20663, #21068, #21108 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19583 `Ca <- (Al<=0.1, K<=0.1, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #20048, #20195 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19640, #20785, #20809, #20995, #21027, #21030, #21032 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19636, #19722, #19725, #20438, #20608, #20885, #21021, #21039, #21405, #21461 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #20798, #21013, #21162 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #20808, #21029, #21168 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19647, #20802, #20810, #21031, #21038, #21169, #21172 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19643, #19666, #20781, #20815, #21000, #21178 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19655, #21558, #21560, #21562 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19667, #21001, #21287, #21465, #21471 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20428 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #19671 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20425 `Ca <- (ID<=15, K<=1.3, Mg<=1.5, Na<=1.4, Si<=0.1) [RHS<=2]` | #19672, #19694, #19695, #20450, #20451, #20468, #20629, #21289, #21421 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19673 `Ca <- (Al<=0.8, ID<=2, K<=0.6, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #21291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19716 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19752, #19753, #19755, #19997, #19999, #20186, #20194, #20332, #20333, #20659, #20660, #20662, #20665, #20666, #20675, #20676, #20916, #21059, #21097, #21181, #21310, #21311 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19757 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #19956, #19957, #20250, #20573, #21245, #21247 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #19758, #20268 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20260, #20702 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #20236, #21190 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19772 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20231, #20232, #20233, #20234, #21192 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19777 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=2]` | #20010, #20201, #20283 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19778 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1.3, Si<=0.3) [RHS<=2]` | #20011, #20040, #20859, #20868 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19779 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19784, #19864, #20024, #21206, #21533, #21549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19782, #20377, #21528 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19873, #19874, #20202, #21193, #21205 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19785 `Ca <- (Al<=0.3, K<=0.4, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20014, #20061, #20213, #21532, #21550 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20370 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #19786, #19938, #20027, #20214, #20384, #21207, #21359 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19788 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19794 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=2]` | #19971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #19954, #19962, #19963, #19972, #19977, #20215, #20307, #20690, #21212, #21248 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #19799 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19802 `Ca <- (Al<=1.1, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20657, #20696, #20698 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19803 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #20031 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21502 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=2]` | #19804, #19805, #20230, #21220 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19808 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #20656, #20658, #20758 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20218 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19810, #19811 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20199 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19819, #19821, #19863, #20204, #20226, #20752, #21217, #21218 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19822 `Ca <- (Al<=1.1, K<=1, Mg<=1.4, Na<=1.2, Si<=0.1) [RHS<=2]` | #20730, #20733, #20734, #20966 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20863 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #19844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19838 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.4) [RHS<=2]` | #19854, #19888, #19891, #20216, #20303, #21208 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19839, #19845, #19964, #20255 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19840, #19843, #19848, #19850, #20343, #21131, #21246 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19842 `Ca <- (Al<=0.3, K<=1, Mg<=1.5, Na<=0.2, Si<=1.5) [RHS<=2]` | #20037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19849, #20312 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19851, #19852, #19903, #19904, #19927, #19966, #20306, #21186 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20220, #20267, #21216, #21230 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19860 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #20203, #20211, #20862, #20864 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19872, #19896, #19897, #20304 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19890 `Ca <- (Al<=0.8, K<=1, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19881, #19900, #21236, #21237, #21238 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20350, #21118 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20228, #20229, #21188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19895, #20344, #21132 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20305 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19913 `Ca <- (Al<=0.1, K<=0.8, Mg<=1, Na<=1.5, Si<=0.2) [RHS<=2]` | #19937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19923, #19965, #20258 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #19935, #19955 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19946, #19948, #20246, #21185 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19950 `Ca <- (Al<=0.5, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19952, #20245, #20248, #20277, #20278 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19959 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Si<=1.2, Type<=0) [RHS<=2]` | #19951, #20241, #20251 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19953 `Ca <- (Al<=0.3, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #20281, #20308 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20237, #20256, #20257 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21313 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19960, #19961, #19980 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19975, #21543 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19985, #19987, #20423, #20424, #20697, #21161, #21379, #21384 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19995 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013, #20855 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20029 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #21211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20035 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20043, #20049, #20050, #20082, #20083, #20106, #20107 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20038 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=1.3, Na<=1.1, Si<=0.7) [RHS<=2]` | #20039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20042 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20093 `Ca <- (Al<=1.2, Ba<=1, K<=1, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #20046, #20270 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #20053, #20719 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20054 `Ca <- (Al<=0.1, Ba<=0, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.2) [RHS<=2]` | #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20056 `Ca <- (Al<=0.6, Ba<=0, K<=1.5, Mg<=0.6, Na<=0.3, Si<=1.3) [RHS<=2]` | #20057, #20080 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20964 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20066, #20292, #20976, #20977, #21534 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20068 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0, Na<=1.4, Si<=0.7) [RHS<=2]` | #20069, #20070, #21195, #21249 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20073 `Ca <- (Al<=0.4, Ba<=1, K<=1.3, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #20098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21452 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20075 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20076 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #21250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #21239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21453 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20108 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21356 `Ca <- (Al<=0.6, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20193, #20621, #20625, #20626, #20851, #21366, #21428, #21523, #21539, #21545, #21551 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20122 `Ca <- (K<=0.9, Mg<=0.7, Na<=0.8, Si<=1.1, Type<=0) [RHS<=2]` | #20187 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20125 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #20189, #20191, #20314, #20574, #21225, #21226, #21242, #21253 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20131 `Ca <- (K<=0.2, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20133, #20282 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20324 `Ca <- (K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #20132, #20137 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #20134, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20141 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20319, #21116, #21129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20143 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #20254, #20264, #20265 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20145, #20266 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20147 `Ca <- (K<=0.5, Mg<=0.5, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20148, #20151, #20162, #20310, #20311 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21120 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20149, #20316, #21140 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20156, #20161, #21110, #21124, #21127, #21130 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20197 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #20273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #20207, #20208 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20210 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.5, Na<=0.6, Si<=1.1, Type<=1) [RHS<=2]` | #20261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20242 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20240, #20247 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20279 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.7, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20249, #20317 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20252 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20253 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20271 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.6, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #20272, #20274, #20275 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20285 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.6, Na<=1, Si<=0.3, Type<=1) [RHS<=2]` | #20284, #20287, #20293, #20300 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20286 `Ca <- (Al<=1.3, K<=1.3, Mg<=1.5, Na<=1, Si<=0.2, Type<=1) [RHS<=2]` | #21219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #20290 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #20301 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #21547 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #20346, #21455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21099 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #20328, #21121 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #21213, #21350, #21443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20336 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #21437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20347 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #20670, #21456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21338, #21440, #21441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21445, #21447 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20418 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.3) [RHS<=2]` | #20426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #20437, #20607, #20792 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20511, #20924, #21101, #21102, #21103, #21106, #21119 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21104, #21105 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #21434 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20584 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #20586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #20789 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20805, #20897 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20685 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.4) [RHS<=2]` | #20754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20725 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #21184 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20728 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3, Si<=1.4) [RHS<=2]` | #20762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20738 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.6) [RHS<=2]` | #20757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #21202 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20870, #20979 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20871 `Ca <- (Al<=0.1, Ba<=1, K<=0.5, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #20872, #21243 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20874 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20926 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #21125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21003 `Ca <- (Al<=0.2, ID<=15, K<=0.3, Mg<=1.5, Na<=1) [RHS<=2]` | #21018, #21020, #21022 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #21144, #21327, #21328 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #21122, #21138 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21128 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #21139 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #21126 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21123, #21137 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21194 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #21197, #21198, #21199, #21200 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #21286 `Ca <- (Ba<=1, ID<=14, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21454 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21349 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21363 `Ca <- (Al<=0.1, Mg<=1, Si<=1.3, Type<=0) [RHS<=2]` | #21362, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #21535 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21385 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Si<=1.5) [RHS<=2]` | #21386, #21388 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #21717, #21719, #21720, #21742, #21771, #22144, #22147, #22150, #22166, #22168, #22169, #22170, #22178, #22182, #22222, #22237, #22238, #22239, #22250, #22253, #22669, #22976, #22997, #23000, #23020, #23167, #23207, #23222, #23420, #23421, #23516, #23611, #23651, #23653, #23654, #23655, #23657, #23667, #23672 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #21574, #21575, #21580, #21581, #21583, #21584, #21587, #21588, #21590, #21591, #21613, #21615, #21616, #21618, #21622, #21628, #21629, #21651, #21652, #21654, #21658, #21660, #21663, #21664, #21675, #21683, #21685, #21686, #21708, #21709, #21712, #21715, #21740, #21741, #21746, #21747, #21749, #21752, #21760, #21764, #21766, #21768, #21769, #21810, #21840, #21844, #22082, #22130, #22132, #22142, #22160, #22186, #22190, #22208, #22213, #22242, #22254, #22273, #22276, #22278, #22317, #22360, #22453, #22479, #22516, #22555, #22880, #23161, #23163, #23228, #23229, #23231, #23233, #23243, #23251, #23373, #23521, #23544, #23553, #23678 | condizione ridondante × 80 |
| RHS=Ca, soglia 1 | #21655 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21657, #22269, #22271, #22354, #23367 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21656 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.5) [RHS<=1]` | #21661, #21662, #21673, #22270, #22272, #22304, #22333, #22336, #22337, #23496 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21665 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=1.2, Si<=0.9) [RHS<=1]` | #21672, #21773, #21805, #21808, #21821, #22080, #22219, #22221, #22229, #22281, #22298, #22299, #22300, #22302, #22349, #22977, #23508, #23614, #23687 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #22355, #22357, #23368, #23370, #23498 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21689 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.9, Si<=1.1) [RHS<=1]` | #22110, #22284, #22367, #23271, #23278, #23433, #23879, #23880, #23881 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #23273, #23286, #23356, #23428, #23443, #23447, #23463, #23465, #23688 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21698, #21699, #23175, #23176, #23177 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21701, #23435 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22549 `Ca <- (Al<=0.2, Mg<=1.4, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #21718, #21731, #21739, #21780, #21811, #21841, #21845, #22148, #22348, #22362, #22584, #23113, #23371, #23375, #23531, #23546 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21722 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.6, Na<=1.5, Si<=1.5) [RHS<=1]` | #23646, #23647, #23677 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21724 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=0.7, Si<=1.3) [RHS<=1]` | #21781, #22154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21725, #23304, #23430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21726 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=0.8, Si<=1.1) [RHS<=1]` | #22155, #22157, #22158 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21728 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.1) [RHS<=1]` | #21727, #21729 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21730 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #23157 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22983 `Ca <- (ID<=2, K<=0.3, Mg<=0.9, Na<=1.4, Si<=1.5) [RHS<=1]` | #21736, #21827, #23025 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23011 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1.4, Si<=1.5) [RHS<=1]` | #21737, #21759, #22089, #22205 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23024 `Ca <- (ID<=3, K<=1.1, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21738, #22366, #22368, #23082, #23693 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #21807, #21816, #22078, #22231, #23155, #23685 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #21829, #22084, #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21777 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.9, Na<=1.5, Si<=1.5) [RHS<=1]` | #22235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23007 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #21779, #23607, #23652 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #21812, #21815, #21834, #21835, #21842, #21853, #22063, #22066, #22068, #22070, #22083, #22093, #22118, #22119, #22162, #22163, #22226, #22233, #22251, #22252, #22359, #22364, #22554, #22839, #22955, #23162, #23226, #23372, #23376, #23415, #23416, #23532, #23547, #23692, #23873 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #21870, #21875, #21887, #21893, #21898, #22017, #22392, #22394, #22396, #22397, #22402, #22410, #22430, #22432, #22440, #22465, #22513, #22519, #22521, #22523, #22525, #22529, #22539, #22560, #22561, #22568, #22570, #22572, #22585, #22588, #22604, #22745, #22747, #22748, #22749, #22750, #22782, #22914, #22915, #22950, #23202, #23264, #23317, #23348, #23403, #23568, #23636, #23784, #23810, #23833, #23839, #23850, #23864 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #21873, #22381, #22382, #22391, #22398, #22450, #22487, #22489, #22505, #22536, #22594, #22596, #22600, #22602, #22603, #22638, #22693, #22722, #22894, #22949, #23313, #23812, #23825, #23858, #23871 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #22644, #23312 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610, #23319, #23327, #23540 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21889 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21891 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #21890, #21892, #22003, #22005, #22617, #22618 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22474, #22509, #22535, #22851, #23862, #23869, #23870 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #21989, #22660, #23539 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22671 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #21974, #21991, #22672, #22711 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21975, #22645, #22679 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22642 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22697, #22713 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #21979, #22650, #22661 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980, #22597, #23328, #23329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21984, #21995 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22648 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #21992, #22698 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21993, #22404, #22415, #22416, #22426, #22460, #22468, #22544, #22575, #22614, #22732, #22740, #22767, #22809, #22813, #22835, #22841, #22874, #23471 | condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #21997, #22001, #23628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #21998, #22827 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999, #22623, #22630, #22631, #22719, #23330, #23331, #23332 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #22000 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #22002, #22691, #23318, #23320, #23345 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22006, #22540, #22886, #22904, #22952, #23198, #23541, #23819 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #22720, #23206, #23549 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22009, #22456, #22481, #22512, #22706, #22840, #22850, #22888, #22889, #22890, #22891, #23211, #23232, #23246, #23394, #23412, #23548 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22012, #22537, #22547, #22550, #22576, #22898, #23389, #23395, #23563, #23564, #23565, #23809, #23818, #23820, #23861 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22856, #22857, #23534, #23554, #23555 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22015 `Ca <- (Ba<=0, Mg<=1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #22852, #23408, #23535, #23834, #23848 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22122 `Ca <- (ID<=15, K<=1.3, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=1]` | #22069, #23691, #23877, #23878 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22081 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.4, Si<=0.9, Type<=0) [RHS<=1]` | #22165, #22224, #23152, #23656, #23670 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23772 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #22121, #22131, #22133, #22146, #22175, #22187, #22206, #22212, #22215, #22246, #22255, #22274, #22277, #22279, #22331, #22361, #22472, #22501, #22517, #22581, #22887, #22957, #22985, #22990, #22991, #23057, #23059, #23067, #23077, #23092, #23220, #23230, #23234, #23254, #23374, #23522, #23545, #23562, #23874 | condizione ridondante × 39 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #22143 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22216, #23648, #23659, #23661, #23664, #23666 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22350 `Ca <- (Al<=0.1, ID<=15, K<=1.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #22351, #23366, #23501, #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22358, #23497, #23499 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22409 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22437, #22438, #22439, #23216, #23217, #23218 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #22423, #22427, #22462, #22789, #22791 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22435, #22463, #22515, #22616 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22424 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22466, #22486, #22510, #22514, #22619, #22699 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22429 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22627, #22646 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22433 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22702 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22448, #22492, #22825, #22828 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22449, #22826, #22829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22480, #22717, #23245 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22491, #22530, #22548, #22583, #22591, #22832, #22836, #22846, #23193 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22526 `Ca <- (Al<=0.1, K<=0.8, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #22723, #22907 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #22533, #22534 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22542, #22566, #22587, #22801, #22802, #22804, #22805, #22893, #23190, #23473, #23633 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #22595 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=1]` | #22598, #22703, #22716, #22721, #23347, #23349 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22607, #22634, #22654, #23324, #23325, #23326, #23333 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22737 `Ca <- (K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22608, #22629, #22639, #22674, #22761, #22784, #22812, #22815, #22837, #22870, #22878, #23470, #23739 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22621 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22656, #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22653, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22626 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #23537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22640 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #22649, #23523 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22658, #22684 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22663 `Ca <- (Al<=0.5, Ba<=0, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=1]` | #22670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #23335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22678 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #22704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22686 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22688 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #23337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23857 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #22695 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22715 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #23346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #22727, #22795, #22903, #23467 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22772 `Ca <- (K<=0.1, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=1]` | #22728, #22899 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22831, #22895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22730 `Ca <- (K<=0, Mg<=1.2, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22897, #23842, #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22786, #22896, #23517 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22739, #22754, #22764, #22787, #22844, #22881, #22911, #23854, #23863, #23865, #23868 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22742 `Ca <- (K<=0.1, Mg<=0.4, Na<=1.3, Si<=1.3, Type<=0) [RHS<=1]` | #22771, #22794, #22900, #22901, #22902 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22743 `Ca <- (K<=0, Mg<=1.2, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22753 `Ca <- (K<=0.3, Mg<=1, Na<=0.8, Si<=0.3, Type<=0) [RHS<=1]` | #22768, #22858, #22872, #22876, #22884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22873, #22877, #22892 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22785 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22830, #22845, #22866, #22882 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22796 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Na<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22799, #22800, #22807, #22808 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23823 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #22797, #22806, #23475, #23832, #23856 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22820, #22847, #23852 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23837 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.3, Type<=0) [RHS<=1]` | #22838, #23826, #23835, #23840 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22885 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.1, Na<=1.5, Si<=0.7, Type<=0) [RHS<=1]` | #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22947, #22951, #23247, #23316, #23342, #23402, #23413, #23635, #23637, #23785, #23829, #23838, #23849, #23859, #23866 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #22958 `Ca <- (Ba<=1, ID<=5, K<=1.1, Mg<=0.9, Na<=1, Si<=1.1, Type<=0) [RHS<=1]` | #23164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23023 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.8, Si<=1.5) [RHS<=1]` | #23441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23215 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #23405, #23542 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23407 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #23528 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23550 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23845 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #23411, #23855 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #23434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #23872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #23632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23759 `Ca <- (Al<=0.1, Ba<=1, K<=1.3, Mg<=0.2, Na<=0.3) [RHS<=1]` | #23760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23841 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #23844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24507 `Ba <- (RI<=1.5) [RHS<=3]` | #24502, #24504, #24505, #24506, #24508, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24818 `Ba <- (ID<=15, K<=0.1, Mg<=1.5) [RHS<=2]` | #24511, #24785, #24840, #24841, #24852 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24564 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24513, #24546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24559, #24658, #24723, #24758, #24815, #24867, #24917 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24541, #24730 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24543, #24565, #24643, #24680, #24704, #24732, #24739, #24857, #24888, #24909, #24933 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24598, #24642, #24856 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24624, #24659, #24845, #24895, #24938, #24950 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24870 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #24523, #24524, #24525, #24530, #24531, #24533, #24534, #24573, #24627, #24678, #24690, #24691, #24712, #24740, #24789, #24819, #24837, #24843, #24848, #24868, #24886, #24887, #24893, #24897, #24898, #24910, #24931, #24934 | condizione ridondante × 20; sbilanciata × 8 |
| RHS=Ba, soglia 2 | #24706 `Ba <- (Al<=0.1, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24529, #24885 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24535, #24555, #24655, #24697, #24756, #24824, #24912, #24940 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891, #24954 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24549, #24613, #24689, #24692, #24833, #24901, #24907 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24905 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24547 `Ba <- (Al<=0, Si<=1.5, Type<=1) [RHS<=2]` | #24636, #24930 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24569, #24588, #24629, #24631, #24647, #24675, #24679, #24703, #24714, #24766, #24769, #24776, #24828, #24829, #24830, #24831, #24834, #24836, #24864, #24873, #24875, #24876, #24878, #24879, #24880, #24881, #24882, #24959 | condizione ridondante × 30 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24605, #24669, #24688, #24693, #24694, #24696, #24717, #24775, #24780, #24825, #24865, #24906, #24913 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24557, #24558, #24577, #24628, #24654, #24715, #24770, #24772, #24783, #24827, #24915 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24869 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24563 `Ba <- (Al<=0.6, Ca<=0, Si<=1.5) [RHS<=2]` | #24946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24582 `Ba <- (Al<=0.3, K<=1.3, Na<=0.8, Si<=1.5, Type<=4) [RHS<=2]` | #24566, #24583, #24615 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24612, #24616, #24662, #24674, #24701, #24705, #24741, #24746, #24748, #24792, #24846, #24847, #24861 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24568, #24578, #24580, #24589, #24590, #24646, #24663, #24664, #24793, #24795, #24796, #24874 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24570, #24630, #24639, #24698, #24710, #24711, #24765 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24571, #24617, #24649, #24670, #24671, #24742, #24755 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24572, #24581, #24584, #24585, #24791, #24794, #24853 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24702, #24768 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24695 `Ba <- (Al<=1.3, K<=1.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24586, #24779, #24835, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24854 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #24591, #24596, #24597, #24600, #24665, #24668, #24707, #24709, #24757, #24759, #24859 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24592, #24593, #24666 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24620, #24650, #24667, #24672, #24676, #24761 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673, #24782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24602, #24728, #24774, #24786 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24608, #24656, #24773, #24799, #24945 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777, #24919 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24644, #24803, #24920 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24614, #24645, #24661, #24683, #24832, #24921 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24618 `Ba <- (Al<=0.1, Ca<=4, Na<=1.3, Si<=0.2) [RHS<=2]` | #24744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24619 `Ba <- (Al<=0.2, Ca<=2, Na<=1, Si<=0.2) [RHS<=2]` | #24743, #24747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24622, #24729, #24738, #24749, #24750, #24751, #24753, #24754, #24844, #24929, #24935 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24633, #24713, #24736, #24811, #24812, #24923, #24943 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24635 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #24958 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24638 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24767 `Ba <- (K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24677, #24716, #24784 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24687 `Ba <- (Al<=0.2, ID<=15, K<=0.1) [RHS<=2]` | #24924 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24902, #24918 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24722 `Ba <- (Na<=0, Si<=1.5, Type<=4) [RHS<=2]` | #24821, #24866, #24941 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24752, #24790, #24899, #24908, #24911 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24763, #24842, #24884, #24892, #24926 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24735 `Ba <- (Al<=1, K<=0.6, Si<=0.4) [RHS<=2]` | #24948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24762 `Ba <- (Al<=0.4, K<=0.9, Na<=1, Si<=0.1) [RHS<=2]` | #24863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24862 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24889, #24890 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24947 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24962 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #25114 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25443 `Ba <- (Al<=0.1, ID<=1) [RHS<=1]` | #24963, #25150, #25497, #25713 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25023, #25077, #25084, #25085, #25125, #25226, #25565, #25636, #25725 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25076, #25082, #25126, #25127, #25516, #25517, #25566, #25600, #25603, #25720, #25726, #25728, #25788, #25855 | condizione ridondante × 16 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048, #25269 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25254, #25476, #25569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25107, #25239, #25481, #25483, #25881 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #24996, #25069, #25111, #25118, #25245, #25264, #25423, #25479, #25487, #25538, #25617, #25694, #25699, #25887 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25115, #25248, #25888 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #24975, #25113, #25489, #25555, #25806 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25716, #25801 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977, #25158 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24979 `Ba <- (Al<=0.6, ID<=15, K<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24980, #25157, #25715 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25275, #25276, #25288, #25289, #25314, #25316, #25325, #25374, #25376, #25576, #25606, #25683, #25734, #25737, #25836, #25912, #25913, #25914 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015, #25628, #25701 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25735, #25915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #24985, #25090, #25172, #25326, #25464, #25585, #25916 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #24990, #25277, #25291, #25293, #25493, #25776 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25477, #25696 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #24993, #25007, #25008, #25009, #25060, #25134, #25422, #25530, #25543, #25614, #25616, #25618, #25678, #25690, #25692, #25693, #25697, #25698 | condizione ridondante × 13; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995, #25151 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25123, #25203, #25347, #25384, #25385, #25386, #25387, #25396, #25397, #25399, #25400, #25403, #25408, #25410, #25411, #25429, #25430, #25431, #25434, #25436, #25437, #25441, #25520, #25521, #25522, #25526, #25638, #25643, #25646, #25647, #25650, #25651, #25652, #25654, #25656, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25768, #25783, #25791, #25822, #25848 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #24999, #25000, #25002, #25033, #25036, #25057, #25120, #25196, #25197, #25198, #25199, #25200, #25209, #25212, #25214, #25218, #25219, #25220, #25221, #25223, #25224, #25317, #25318, #25319, #25332, #25333, #25334, #25338, #25339, #25340, #25341, #25350, #25351, #25352, #25353, #25355, #25356, #25359, #25360, #25361, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25388, #25389, #25390, #25391, #25392, #25394, #25395, #25405, #25406, #25412, #25413, #25414, #25415, #25449, #25451, #25518, #25519, #25562, #25563, #25564, #25594, #25595, #25623, #25637, #25639, #25640, #25641, #25642, #25644, #25648, #25649, #25653, #25658, #25674, #25731, #25732, #25765, #25766, #25767, #25770, #25771, #25773, #25778, #25779, #25780, #25789, #25790, #25813, #25844, #25856, #25892, #25893 | condizione ridondante × 90; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25749, #25796, #25860, #25861, #25862 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25004, #25369, #25858, #25863, #25884 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25368, #25512, #25882 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25808 `Ba <- (ID<=9, K<=1.2, Na<=0.8, Si<=0.9) [RHS<=1]` | #25006, #25130, #25131, #25132, #25136, #25138, #25139, #25140, #25154, #25259, #25424, #25426, #25427, #25545, #25570, #25685, #25688, #25809, #25876, #25885 | condizione ridondante × 15; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25296 `Ba <- (Ca<=0, ID<=15, Si<=0.5) [RHS<=1]` | #25013, #25014, #25153, #25210, #25211, #25222, #25237, #25238, #25266, #25267, #25270, #25271, #25393, #25450, #25499, #25507, #25508, #25596, #25597, #25633, #25634, #25645, #25723, #25772, #25798, #25841, #25846, #25859, #25866, #25925 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25016, #25049, #25078, #25081, #25174, #25179, #25191, #25225, #25300, #25354, #25582, #25587, #25589 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25021 `Ba <- (Al<=1.3, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #25080, #25283, #25602, #25625, #25724, #25730 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25022 `Ba <- (Al<=0.8, K<=0.1, Na<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25825, #25927, #25929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25024, #25096, #25274, #25466, #25609, #25682, #25733, #25774, #25827, #25932, #25943 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25261 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.2) [RHS<=1]` | #25025, #25070, #25531, #25804 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026, #25428, #25805 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25027, #25748, #25839 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25050, #25161, #25301, #25527, #25795, #25897 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25030, #25086, #25091, #25092, #25160, #25162, #25175, #25193, #25308, #25315, #25357, #25358, #25365, #25419, #25444, #25524, #25583, #25675, #25792, #25793 | condizione ridondante × 13; sbilanciata × 7 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25042, #25043, #25122, #25320, #25321, #25448, #25635, #25703, #25814 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25182, #25417, #25786, #25900, #25902 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25073, #25178, #25188, #25190, #25584 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25847 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25824, #25833 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25462 `Ba <- (Al<=1.3, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #25044, #25939, #25940 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25621, #25729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25051, #25052, #25075, #25087, #25093, #25166, #25176, #25181, #25183, #25335, #25523, #25574, #25810 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25163, #25754 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25575 `Ba <- (Al<=1.3, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25055, #25164, #25165, #25177 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25186 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #25058, #25757, #25760, #25782, #25919 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25807 `Ba <- (ID<=9, K<=1.2, Na<=0.4, Si<=1.5) [RHS<=1]` | #25059, #25099, #25102, #25233, #25234, #25258, #25470, #25471, #25567, #25689, #25877, #25879, #25880 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25063 `Ba <- (Al<=1.3, ID<=15, K<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #25061, #25135, #25141, #25246 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25263, #25475, #25532 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25251, #25515, #25871 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25235, #25371, #25373, #25629, #25868, #25872, #25875 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25068, #25244, #25262, #25544, #25554, #25700, #25803 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25071, #25865 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25279 `Ba <- (K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25072, #25280, #25284, #25285, #25286, #25287, #25294, #25302, #25304, #25305, #25306, #25309, #25739 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25292, #25718, #25727 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25088, #25089, #25433, #25525, #25581, #25661 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25098 `Ba <- (Al<=0.8, ID<=2, Mg<=1, Na<=0.6) [RHS<=1]` | #25467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25473 `Ba <- (Al<=0.4, ID<=10, Na<=0.7, Si<=0.9) [RHS<=1]` | #25100, #25252, #25504, #25878 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25494 `Ba <- (Al<=1.2, Ca<=2, ID<=4, Na<=0.5) [RHS<=1]` | #25101, #25257, #25469, #25496 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25103, #25250, #25491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25484, #25613 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25482, #25615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25110 `Ba <- (Al<=0.1, ID<=10, Mg<=1.5, Na<=0.6) [RHS<=1]` | #25149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25112, #25498, #25610, #25742, #25886 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #25249, #25490 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25133, #25152, #25505, #25686, #25869, #25870 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25930, #25933, #25935, #25936, #25937, #25941 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25145 `Ba <- (Ca<=3, ID<=15, K<=0.1, Type<=0) [RHS<=1]` | #25282, #25290, #25604, #25630 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25148, #25800 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25155 `Ba <- (Ca<=1, ID<=13, K<=0.4, Si<=0.4) [RHS<=1]` | #25256, #25268, #25501 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25156 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #25514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25934 `Ba <- (Al<=1, K<=1.2, Mg<=0, Si<=1.3, Type<=0) [RHS<=1]` | #25159, #25278, #25303 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25167, #25168, #25169, #25180, #25418, #25903, #25904 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25750, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25327, #25586 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25195, #25204, #25205, #25206, #25207, #25208, #25336, #25337, #25342, #25343, #25344, #25345, #25346, #25348, #25349, #25407, #25409, #25435, #25439, #25440, #25561, #25662, #25664, #25672, #25673, #25758, #25759, #25764, #25769, #25785, #25823 | condizione ridondante × 31 |
| RHS=Ba, soglia 1 | #25894 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #25201, #25213, #25215, #25794, #25895 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25216 `Ba <- (Al<=0.4, Ca<=0, Na<=1.2, Si<=0.1) [RHS<=1]` | #25398, #25401, #25402, #25404, #25416, #25438, #25655, #25657, #25670, #25671 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25230, #25231, #25599 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25232, #25818 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25242 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.5, Si<=1.5) [RHS<=1]` | #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25253, #25837 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25480, #25838, #25851 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25558 `Ba <- (ID<=15, K<=1.3, Si<=0.1) [RHS<=1]` | #25272, #25281, #25295, #25311, #25704, #25828 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25298 `Ba <- (Al<=0, Mg<=1.5, Type<=0) [RHS<=1]` | #25819, #25834 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25375 `Ba <- (K<=0.9, Na<=0.6, Si<=0) [RHS<=1]` | #25322, #25331, #25378, #25552, #25577, #25607, #25684, #25736, #25911, #25917 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25328, #25445, #25463, #25761 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25432, #25571, #25580, #25898, #25901 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330, #25910 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25458, #25510, #25714, #25854, #25857, #25874 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25781, #25821, #25845 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25799, #25867 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25460, #25503, #25706, #25852 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25502, #25850 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25474 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #25568 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25853 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25492 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25500, #25849 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25923 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25745, #25922 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #25802 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25840 `Ba <- (Ca<=1, ID<=15, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25883 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #25946, #25950, #25961, #25967, #25971, #25977, #25979, #25987, #25997, #26002, #26012, #26019, #26025, #26031, #26042, #26043, #26047, #26048, #26049, #26069, #26073, #26079, #26081, #26089, #26114, #26121, #26145, #26174, #26178, #26179, #26180, #26181, #26246 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25948, #25949, #26242, #26243 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #25951, #26055, #26058, #26061, #26159, #26249, #26264 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26028 `Ba <- (Al<=0.3, ID<=6, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #25952, #26029, #26034, #26054, #26057, #26060, #26102, #26103, #26105, #26158, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26030, #26032, #26040, #26100, #26106, #26231 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25973, #25976, #26014, #26015, #26090, #26091, #26098, #26133, #26137, #26150, #26172, #26192, #26211, #26212, #26214, #26244, #26245, #26248 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25992, #25993, #26050, #26219, #26271 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26115, #26117, #26118, #26126, #26130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25972 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #25975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25974 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #26208, #26216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26026, #26027, #26059, #26099, #26157, #26250, #26251 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26033 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #26062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26182 `Ba <- (Al<=0.1, ID<=10, K<=0, Si<=0.5) [RHS<=0]` | #26046, #26176 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #26052, #26053, #26074, #26154, #26207, #26228, #26229, #26230 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26262 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26072 `Ba <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #26076, #26096, #26196 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26127 `Ba <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.3, Si<=0.7) [RHS<=0]` | #26267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26149 `Ba <- (Al<=0.1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0]` | #26128, #26254 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26206 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #26197 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26260 `Ba <- (Al<=0, K<=0.3, Mg<=1.5, Type<=0) [RHS<=0]` | #26269 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #26279 `Fe <- (Ba<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26469, #26470, #26577 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423, #26511 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424, #26494 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26331 `Fe <- (Al<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26291, #26295, #26314, #26326, #26330, #26353, #26356, #26377, #26420, #26449, #26531, #26589, #26592 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26332 `Fe <- (Al<=0.4, Mg<=1.4, Si<=0.2) [RHS<=0]` | #26292, #26315, #26327 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26588 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26294 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #26439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26562, #26593 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26316, #26563 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26302 `Fe <- (Al<=0.2, Ba<=0, K<=0.7, Si<=1.5, Type<=2) [RHS<=0]` | #26615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26303, #26308, #26309, #26310, #26329, #26335, #26371, #26406, #26414, #26417, #26418, #26419, #26425, #26446, #26447, #26466, #26523, #26528, #26558, #26561 | condizione ridondante × 20 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26304, #26305, #26311, #26461, #26462, #26500, #26502, #26516, #26517, #26613, #26614 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26320, #26385, #26504 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26598 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #26334, #26440, #26570, #26600 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26388, #26390, #26416, #26444, #26473, #26483, #26567 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26350, #26395, #26396, #26426, #26428, #26429, #26430, #26431, #26492, #26536, #26580, #26582, #26583 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26338, #26451, #26460, #26513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26346, #26471, #26556 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26364, #26548, #26575 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26347, #26348, #26368, #26457, #26459, #26518, #26551, #26552, #26553, #26555, #26557 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26488 `Fe <- (Al<=0.3, ID<=15, Si<=0.4) [RHS<=0]` | #26351, #26427, #26578 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26612 `Fe <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=0]` | #26365, #26549 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26367 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26455 `Fe <- (ID<=13, K<=0.3, Si<=0.1) [RHS<=0]` | #26372, #26490, #26499 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26373, #26376, #26386, #26505, #26506, #26507, #26560, #26564, #26565, #26568, #26572, #26590, #26591 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #26526 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26389, #26450, #26481, #26559, #26566, #26571 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26498 `Fe <- (ID<=7, Mg<=0.5, Si<=1.5) [RHS<=0]` | #26391, #26496 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26392, #26421, #26486, #26573, #26576 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26485, #26487 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26435, #26520 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26432 `Fe <- (Al<=0.9, Ca<=1, ID<=5, Na<=1.1) [RHS<=0]` | #26433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509, #26599, #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26546, #26547, #26579, #26581 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26465 `Fe <- (Al<=0.2, Ca<=0, Na<=1.5) [RHS<=0]` | #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26543, #26545 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26503 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26542, #26544 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26532 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.5) [RHS<=0]` | #26525, #26530 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26603 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #26605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26626 `Type <- (Ba<=15) [RHS<=6]` | #26619, #26620, #26621, #26622, #26623, #26624, #26625 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #26639 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26628, #26630, #26637, #26640, #26642, #26643, #26645 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #26638 `Type <- (Ca<=2, Na<=0, Si<=0.3) [RHS<=5]` | #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26743 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #26689, #26692, #26698, #26702, #26705, #26717, #26720, #26737, #26755, #26756, #26758, #26759 | condizione ridondante × 12 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26718, #26754 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26764 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26845 `Type <- (Ba<=1, ID<=3, Mg<=1.5) [RHS<=1]` | #26774, #26775, #26898, #26899, #26921, #26939, #26943, #26961, #27018 | sbilanciata × 9 |
| RHS=Type, soglia 1 | #27099 `Type <- (ID<=7, Na<=0.5, Si<=1.4) [RHS<=1]` | #26776, #26806, #26820, #26830, #26853, #26924, #26965, #26981, #27007, #27072, #27085 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26982, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972, #27074 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26779, #26964, #26980, #27071, #27088 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26780 `Type <- (Al<=1.5, ID<=3, Na<=0.8) [RHS<=1]` | #26968, #26983, #27006, #27075, #27098 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26801, #26969, #26973, #26984, #27059, #27077 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #27060, #27082, #27084 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #27083 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26948 `Type <- (ID<=14, Mg<=1.3, Si<=1.4) [RHS<=1]` | #26789, #26790, #26832, #26837, #26855, #26858, #26880, #26881, #26929, #26933, #26935, #26942, #26949, #26954, #27012, #27026 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805, #27020 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #26928, #27105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26795 `Type <- (Al<=0.7, ID<=15, Mg<=1.4, Na<=0.8, Si<=0.9) [RHS<=1]` | #26796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26885 `Type <- (ID<=1, K<=1.3) [RHS<=1]` | #26797, #26804, #26850, #26912, #27050 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26798, #26883, #26922, #26923 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26937, #26938, #26959, #26974, #26977, #26994, #27001, #27013, #27014, #27022, #27056, #27076, #27101, #27111 | condizione ridondante × 16 |
| RHS=Type, soglia 1 | #26800 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #27000, #27086 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26802, #26919 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26803, #26813, #26815, #26932, #27021, #27030 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26817, #26856, #26931 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26857, #26936 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26818 `Type <- (ID<=8, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=1]` | #26997, #27003, #27079 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26876, #26877, #26882, #26950, #27011, #27045 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26878, #27035 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26831 `Type <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26890 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26835 `Type <- (ID<=15, K<=0, Mg<=1.5, Na<=0.5) [RHS<=1]` | #27032, #27053 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26838, #26963, #26995, #27033 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26900 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #26840, #26944, #26975, #27005, #27040, #27081, #27092, #27102 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26843, #26844, #26911, #26920, #26947, #27015, #27016 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26847, #26930, #26989 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26859 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #27038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26870, #26986, #27017, #27110 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26987, #27061 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26927 `Type <- (Al<=0.5, ID<=14, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26872, #26992, #26993 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26887 `Type <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26873, #27046 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26889, #26891 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #27107 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #27029, #27087, #27108 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27023, #27025, #27066, #27067, #27069, #27070 | condizione ridondante × 10 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26957 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #26971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26988, #26991 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27152, #27253, #27278, #27313, #27316, #27321, #27325, #27336, #27346, #27392, #27402, #27410, #27423, #27436 | condizione ridondante × 7; sbilanciata × 7 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27114, #27437 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27134, #27142, #27160, #27274, #27317, #27412, #27438 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27318, #27413, #27439 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27118 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #27182, #27237, #27301, #27395 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27320, #27326, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27123, #27242 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27127, #27132, #27133, #27140, #27141, #27147, #27148, #27157, #27158, #27159, #27165, #27256, #27276, #27280, #27311, #27391, #27428, #27430 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27319 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #27130, #27135, #27180, #27264, #27275 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27273 `Type <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27131, #27139, #27156 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27404 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #27164, #27172, #27174, #27175, #27190, #27191, #27192, #27223, #27224, #27300, #27393, #27403, #27421 | condizione ridondante × 13 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27416 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27197 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27418 `Type <- (Al<=0, ID<=15, K<=0, Mg<=0.1) [RHS<=0]` | #27217, #27232 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27268 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27269, #27431 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27270 `Type <- (Al<=0.3, ID<=5, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27338, #27349 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26618 | `Type <- (Mg<=1.5) [RHS<=6]` | 1069 |
| 26621 | `Type <- (Ca<=15) [RHS<=6]` | 1442 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.74%; il minimo è 74.74%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 15211 regole riduce il termine quadratico di circa **3.3 volte** ((27445/15211)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10957 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_3/soglia_15/rfd_potate_glass_43_3_soglia_15.csv`
