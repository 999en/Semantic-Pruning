# Potatura semantica delle RFD — glass_107_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_107_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 13004 |
| RFD rimosse | 14441 |
| Riduzione | 52.6% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 13004 |
| Cluster con più di una RFD | 4311 |
| Cluster da una sola RFD | 8693 |
| RFD con donor set vuoto (non fuse) | 6400 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.45x |

## Lettura del risultato

La riduzione è 52.6% (14441 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 4311 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 4 regole; rappresentante scelta: #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17381 | `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | 4 | 410 | 0.1675 | 0.0000 | **rappresentante** |
| 17643 | `Ca <- (Al<=0.3, Ba<=2, K<=1.1, Mg<=1.5, Na<=1.5) [RHS<=4]` | 5 | 402 | 0.1675 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17643 ha 5 attributi LHS contro 4 di #17381, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 26 regole; rappresentante scelta: #21497 `Ca <- (Al<=0, Mg<=1, Na<=0.6, Si<=1.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 20386 | `Ca <- (Al<=0, K<=0.4, Mg<=1.4, Si<=0.9) [RHS<=2]` | 4 | 7 | 1.0417 | 0.0000 | sbilanciata (somma distanze 1.0417 contro 0.1667) |
| 20836 | `Ca <- (Al<=0, K<=0.1, Na<=1, Si<=0.4) [RHS<=2]` | 4 | 5 | 4.1667 | 0.1667 | sbilanciata (somma distanze 4.1667 contro 0.1667) |
| 21497 | `Ca <- (Al<=0, Mg<=1, Na<=0.6, Si<=1.5) [RHS<=2]` | 4 | 6 | 0.1667 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #21497 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #20836 (4.1667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #82 `Na <- (Ca<=0, ID<=15, K<=1.5, Mg<=0) [RHS<=1.5]` | #13, #18, #47, #186, #187, #189, #190, #191, #193, #315, #316, #317 | condizione ridondante × 12 |
| RHS=Na, soglia 1.5 | #235 `Na <- (Ca<=0, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.5]` | #19, #35, #37, #63, #65, #69, #72, #76, #78, #80, #84, #90, #92, #117, #119, #125, #127, #129, #360, #368 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #20, #21, #27, #29, #57, #64, #67, #70, #74, #77, #79, #81, #86, #91, #116, #118, #120, #126, #128, #195, #240, #311, #367 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #237 `Na <- (Al<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #32, #33, #38, #239, #321 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #34 `Na <- (Al<=0, Ca<=4, K<=0.3, Mg<=1, Type<=1) [RHS<=1.5]` | #381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #36, #88, #89, #147, #308 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #39, #43 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #42, #137, #199 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #273 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #259 `Na <- (Ca<=1, ID<=7, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #51, #286 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #338, #373 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #53 `Na <- (ID<=1, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #105, #352 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #56, #62, #75, #130 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #58, #60, #106, #107, #205, #206, #208, #210, #303, #307 | condizione ridondante × 10 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #114 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #361 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Type<=1) [RHS<=1.5]` | #85, #109, #121, #123, #124, #301, #305, #309 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #350 `Na <- (Al<=0.8, ID<=15, Mg<=0, Si<=0.3) [RHS<=1.5]` | #87, #231 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #94 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #298 `Na <- (Al<=0.4, Ca<=2, K<=0, Si<=0) [RHS<=1.5]` | #95, #188, #302, #304, #362 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #100 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1.5]` | #102, #267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #101, #214, #242, #243, #291 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #358 `Na <- (Ba<=2, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #103, #131, #370 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #135 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #138 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=1.3, Si<=0.7, Type<=0) [RHS<=1.5]` | #136, #140 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #176, #203, #244, #257, #272, #274, #284 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #178 `Na <- (Al<=1, Ca<=1, ID<=7, Mg<=0.5, Si<=0.7) [RHS<=1.5]` | #141 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #149 `Na <- (Ca<=1, Fe<=0, ID<=7, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #224 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #151 `Na <- (Al<=0.4, Ca<=1, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #153, #161, #162 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #372 `Na <- (ID<=15, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #157, #265 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #339 `Na <- (Al<=0.9, ID<=11, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #276 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #204, #245 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #166 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #347 `Na <- (Al<=0.2, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1.5]` | #169 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #170 `Na <- (Al<=0.7, Ca<=2, ID<=15, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #290, #292 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #241, #356, #357 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #248 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.5]` | #252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #249 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.2, Si<=0.8) [RHS<=1.5]` | #250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #258 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #264 `Na <- (Al<=0.9, Ca<=1, ID<=13, K<=0.7, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #278 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.5, Mg<=0.7, Si<=0.7) [RHS<=1.5]` | #269, #277 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #571 `Na <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.4]` | #384, #386, #387, #388, #389, #390, #391, #392, #399, #400, #403, #420, #431, #469, #505, #506, #508, #509, #591, #592, #593, #595, #637, #638, #639, #640, #647, #648, #649, #669, #676, #677, #678, #679 | condizione ridondante × 34 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #483, #541 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #398, #427, #520 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #402, #404, #428 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #409 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.4]` | #407, #410, #477, #488, #496 | sbilanciata × 5 |
| RHS=Na, soglia 1.4 | #622 `Na <- (Al<=0.8, Ca<=2, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #561 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #440, #486 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510, #518, #550 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #670 `Na <- (Ca<=2, K<=0, Mg<=0, Type<=0) [RHS<=1.4]` | #430, #522 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490, #544 | condizione ridondante × 7 |
| RHS=Na, soglia 1.4 | #475 `Na <- (Al<=0.2, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #439, #480, #481 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442, #492, #494 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #446, #448 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #447, #563, #612 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #542 `Na <- (Al<=0.8, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #461, #554 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #460 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #464 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=1, Type<=0) [RHS<=1.4]` | #465, #466, #515, #517, #536, #580, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #468, #600, #601, #665, #666, #694 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #549, #556, #627, #629, #630, #681, #682, #683 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #485, #545, #569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #514 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.8, Type<=1) [RHS<=1.4]` | #512, #513 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #516, #533, #539, #574, #578, #582 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #671 `Na <- (Ca<=2, K<=0, Si<=0) [RHS<=1.4]` | #525, #565, #576, #579, #588 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #625 `Na <- (Al<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #548, #626, #628 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #644, #645 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #573 `Na <- (Al<=0.8, Ca<=2, K<=0, Mg<=0) [RHS<=1.4]` | #562, #613 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #581, #690, #696, #703 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #661 `Na <- (Al<=0.1, Ca<=2, ID<=13, K<=0) [RHS<=1.4]` | #610 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634, #635 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #618 `Na <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Si<=1) [RHS<=1.4]` | #680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #705 `Na <- (Ca<=0, Mg<=1.3, Si<=0) [RHS<=1.3]` | #766, #791, #799, #804, #856, #874, #876, #877, #878, #884, #886, #887, #890, #893, #895, #900, #908, #909, #910, #930, #960, #962, #965, #998, #1003 | condizione ridondante × 25 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #732, #797, #927, #991, #996 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #709 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #710 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #828, #833, #843 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #718, #720, #721, #722, #739, #750, #770 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #723, #787 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #947 `Na <- (Al<=0.8, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747, #748, #792, #801, #831, #832, #850 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836, #845 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #753 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #757, #758, #759, #760, #762, #764, #789, #794, #805, #806, #811, #879, #897, #958, #963, #985 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #761, #920, #1021 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #798, #853, #961, #968, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #776 `Na <- (Al<=0.2, Ca<=2, ID<=7, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.3]` | #780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #825 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.4, Si<=1) [RHS<=1.3]` | #779, #827, #835, #869 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #870 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #889, #901, #1015, #1029, #1039 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #954 `Na <- (Al<=0.8, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #795, #847, #852, #888, #938, #979, #980, #1005 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802, #1007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #803, #807, #816, #892, #894, #899, #949, #997, #999 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #815, #819 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #814 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #826 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #842 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #971 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #867 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=1, Type<=1) [RHS<=1.3]` | #868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013, #1030 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #935, #988 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #1017 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #939 `Na <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.3]` | #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #951 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #955 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #989 `Na <- (Al<=0.1, K<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #957 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1011, #1020 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #1022 `Na <- (Al<=0.3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1031, #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1032 `Na <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=1.3]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1041 `Na <- (Ca<=0, Mg<=1, Si<=0) [RHS<=1.2]` | #1084, #1117, #1138, #1141, #1143, #1200, #1201, #1209, #1210, #1211, #1236, #1277, #1313, #1319, #1341, #1354 | condizione ridondante × 16 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1281 `Na <- (Al<=0.1, Ca<=4, ID<=3, K<=0) [RHS<=1.2]` | #1054, #1059 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1139 `Na <- (Ca<=0, ID<=1, Mg<=0) [RHS<=1.2]` | #1055, #1070, #1133, #1196, #1217, #1279, #1280, #1291 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1131 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #1060, #1061, #1071, #1132 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1062, #1063, #1124, #1126, #1152, #1205, #1352 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1244, #1257, #1344 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1187, #1293 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1183, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1104, #1157, #1184, #1311, #1312 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1118, #1119, #1148, #1168, #1330, #1331 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1128 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1285 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #1090, #1159, #1303, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1091, #1332 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1099, #1173, #1213, #1254, #1260, #1261 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1356 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1154, #1155, #1161, #1189, #1190, #1300, #1305 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1259 `Na <- (Al<=0.2, Ca<=2, ID<=2, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1127 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1353 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1271 `Na <- (Al<=0, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.2]` | #1160, #1274, #1342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1181 `Na <- (Ca<=1, ID<=15, K<=0, Si<=0.1) [RHS<=1.2]` | #1199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1224, #1329, #1333 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1337 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #1215 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1222 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #1350 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1343 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1336 `Na <- (Al<=0, K<=0.1, Si<=0.4, Type<=1) [RHS<=1.2]` | #1317, #1355 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1360, #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1363, #1421, #1422, #1423, #1442, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1365 `Na <- (Al<=1.5, Ca<=0, K<=0, Si<=0) [RHS<=1.1]` | #1388, #1420, #1455, #1467, #1488, #1489 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1409, #1410, #1446, #1447, #1449, #1451 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1408, #1448 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1374 `Na <- (ID<=5, Si<=0) [RHS<=1.1]` | #1380, #1385, #1391, #1393, #1397, #1398, #1426, #1430, #1431, #1435, #1445, #1465, #1474, #1478, #1480, #1482, #1483 | condizione ridondante × 17 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1434 `Na <- (Al<=0.1, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1440, #1485 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1484, #1486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1494, #1525, #1529, #1530, #1536, #1539, #1542, #1547 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1509 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #1497, #1507, #1533 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1537 `Na <- (Al<=0.6, ID<=14, K<=0, Si<=0.1) [RHS<=1]` | #1515 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1564, #1611, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1592 `Na <- (Al<=0.1, ID<=14, K<=0.1, Si<=0.1) [RHS<=0.9]` | #1559, #1572 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1563, #1568, #1590, #1591, #1593 | condizione ridondante × 5 |
| RHS=Na, soglia 0.9 | #1565 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #1595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1578 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1579 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1608 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1621 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #1618, #1631, #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656, #1660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1627 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #1652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1826, #1940, #2071, #2103, #2113 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #2019 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Si<=0) [RHS<=1.5]` | #1827, #1849, #1853, #1854, #1888, #1909, #1911, #1912, #1919, #1945, #2048, #2051, #2104, #2121 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2120 `Mg <- (Al<=0.1, ID<=14, K<=0, Si<=0.1) [RHS<=1.5]` | #1828, #1841, #1856, #1875, #1886, #1891, #2124 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1920 `Mg <- (Al<=0.6, Ca<=2, ID<=13, Na<=0, Si<=1.5) [RHS<=1.5]` | #1831, #1833, #1834, #1921, #1922, #1923, #1988, #1990, #2097 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1972, #1994, #2095 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #1851, #1874, #1889, #2075 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1837, #1977, #1981, #2057, #2079, #2080, #2081 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.5 | #2006 `Mg <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1843, #1859, #1914 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1946, #1957, #2022, #2078, #2089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1862, #1865, #1877, #1880, #1881, #1883, #1905, #1906, #1960, #1961, #1962, #1969, #1971, #1989, #1992, #1996, #2005, #2007, #2015, #2023, #2027, #2028, #2029, #2035, #2038, #2044, #2049, #2054, #2055, #2056, #2059, #2061 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Mg, soglia 1.5 | #1916 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1855, #1887, #1890, #1893, #2009, #2012, #2100 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1857 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1864, #1870 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #1858, #2047, #2119, #2123 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2002 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1869 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1879 `Mg <- (Al<=0.1, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1.5]` | #1970, #2135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #2102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #2098 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1901 `Mg <- (Al<=0.5, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.5]` | #2000 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915, #2014, #2016, #2069, #2070 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1935 `Mg <- (Al<=0.8, Ca<=0, ID<=14, Na<=0.6, Si<=0.6) [RHS<=1.5]` | #1941, #1976, #1983, #2072 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2025, #2101, #2116 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1950 `Mg <- (Al<=0.7, Ba<=0, Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1.5]` | #1975, #1980, #1987, #1997, #2053 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1953 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.1, Si<=0) [RHS<=1.5]` | #1959, #2086, #2138 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1955 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1, Si<=0) [RHS<=1.5]` | #2087 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #2030, #2082, #2088 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1967 `Mg <- (Al<=0.1, Ca<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2084 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1974 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1984, #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2021 `Mg <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Na<=0.5, Si<=0) [RHS<=1.5]` | #2139, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2077 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.1, Na<=0.7, Si<=0.8) [RHS<=1.5]` | #2031, #2085, #2090, #2091, #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #2043 `Mg <- (Al<=0, ID<=7, K<=0.2, Na<=1.5) [RHS<=1.5]` | #2128, #2130, #2131 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2060 `Mg <- (Al<=0, Ca<=2, ID<=10, K<=0.3, Na<=1.5) [RHS<=1.5]` | #2129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2063 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2065 `Mg <- (Al<=0.6, Ca<=2, Fe<=0, ID<=13, K<=0.7, Na<=0) [RHS<=1.5]` | #2066, #2067, #2111, #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #2134 `Mg <- (Ba<=0, Ca<=0, K<=0.2, Na<=0.2, Si<=0.5) [RHS<=1.5]` | #2093 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2148, #2167, #2168, #2244, #2252 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149, #2150, #2263 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2152, #2198, #2199, #2266, #2275 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2154 `Mg <- (Al<=0, Ca<=2, K<=0.3, Na<=0.4, Type<=0) [RHS<=1.4]` | #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2230 `Mg <- (Al<=0.1, Ca<=1, ID<=15, Si<=0) [RHS<=1.4]` | #2156, #2232, #2251, #2268, #2272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166, #2192, #2273 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2172 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Si<=0.4, Type<=2) [RHS<=1.4]` | #2289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2177, #2188, #2228, #2261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2195 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1.4]` | #2250 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2205 `Mg <- (Al<=1, Ca<=0, K<=0.2, Na<=0.1, Si<=0.6) [RHS<=1.4]` | #2267, #2294 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2274 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2242 `Mg <- (Al<=0, ID<=6, K<=0.2, Na<=1.5) [RHS<=1.4]` | #2245, #2254, #2283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2243 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=0.5) [RHS<=1.4]` | #2247, #2286, #2287 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2298 `Mg <- (Al<=0.1, ID<=15, Na<=0) [RHS<=1.3]` | #2307, #2308, #2309, #2312, #2317, #2337, #2348, #2355, #2357, #2359, #2380, #2381, #2382, #2406, #2421, #2424, #2447, #2448, #2449, #2452, #2453, #2458, #2459, #2470, #2472, #2473, #2475, #2484, #2517, #2518, #2519, #2520, #2523, #2537, #2544, #2547, #2548, #2549, #2588, #2589 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2393, #2481, #2494, #2496 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2435 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.8, Si<=0) [RHS<=1.3]` | #2300 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2409 `Mg <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.9, Si<=0) [RHS<=1.3]` | #2301, #2305, #2436, #2513, #2568, #2572 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2626 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.4, Si<=0) [RHS<=1.3]` | #2302, #2514, #2516 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2414 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.5, Si<=0.9) [RHS<=1.3]` | #2303, #2306 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2354, #2431, #2562, #2564, #2571, #2573, #2600, #2627 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2367 `Mg <- (Al<=0, Ca<=2, Na<=0.6, Si<=0.1) [RHS<=1.3]` | #2310, #2333, #2405, #2415, #2560, #2561, #2565 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2444, #2538, #2541 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2323 `Mg <- (Ca<=1, K<=0.2, Na<=0.1, Si<=0) [RHS<=1.3]` | #2369, #2599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2324 `Mg <- (Al<=0.2, ID<=10, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2480, #2485, #2493, #2503, #2557, #2593, #2611, #2612 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2331 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2336 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=1.2, Type<=2) [RHS<=1.3]` | #2446, #2545 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2338 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2465 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2412, #2467, #2558, #2559, #2582, #2583 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2543 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2373, #2400, #2486, #2507 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2374 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.1, Si<=1) [RHS<=1.3]` | #2379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2401 `Mg <- (Ca<=1, ID<=3, Na<=0.2, Si<=1) [RHS<=1.3]` | #2383 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2385 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2387 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2391 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2590 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2434 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0) [RHS<=1.3]` | #2540 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2450 `Mg <- (Al<=0.6, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=1.3]` | #2580 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2487 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.9) [RHS<=1.3]` | #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2489 `Mg <- (Al<=0.3, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2500 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2508 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #2515 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2535 `Mg <- (Al<=0.1, ID<=4, K<=0.2, Na<=0.2) [RHS<=1.3]` | #2551 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2554 `Mg <- (Al<=0.6, Ca<=1, Fe<=0, ID<=13, K<=0.7, Na<=0) [RHS<=1.3]` | #2555, #2556, #2602, #2603 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2563 `Mg <- (Al<=0, Ba<=0, Ca<=2, K<=0.5, Si<=0.1, Type<=4) [RHS<=1.3]` | #2567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2632, #2654, #2679, #2746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2636 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=2) [RHS<=1.2]` | #2637, #2692, #2708, #2714 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2684, #2685 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2640 `Mg <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.1, Type<=5) [RHS<=1.2]` | #2674, #2675, #2676, #2698, #2724 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2642 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #2687, #2688, #2725, #2726 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2643 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #2723 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2645, #2660, #2661, #2722, #2737 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2738 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #2665 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2728 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2671 `Mg <- (Al<=0, Ca<=2, K<=0.3, Na<=0.7, Si<=0.1) [RHS<=1.2]` | #2715, #2716, #2717, #2741 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2702, #2710 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2730 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1.2]` | #2686, #2689, #2690, #2691 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2700 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #2701, #2703 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2707 `Mg <- (Al<=0.8, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=1.2]` | #2713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2709 `Mg <- (Al<=0.9, Ca<=1, K<=0.3, Na<=0.1, Si<=0, Type<=2) [RHS<=1.2]` | #2740 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2731 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.2, Na<=0.5, Si<=0.4) [RHS<=1.2]` | #2732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2751, #2753, #2776, #2777, #2778, #2781, #2844, #2845, #2846, #2851, #2855, #2856 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2755 `Mg <- (ID<=2, Si<=0) [RHS<=1.1]` | #2792, #2825, #2854, #2881 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2783, #2786, #2798, #2822 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2768 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2883 `Mg <- (ID<=2, Na<=0.2, Si<=0.5) [RHS<=1.1]` | #2775, #2812, #2815, #2867 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #2782 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, Na<=1.5, Si<=0) [RHS<=1.1]` | #2865, #2866 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2824 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #2787, #2853, #2880 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2852 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2817 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #2827, #2828, #2830 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2818 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #2826, #2835 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2989 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2888 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=0) [RHS<=1]` | #2891, #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2922 `Mg <- (Al<=0.5, Ca<=0, ID<=13, Na<=0.6, Si<=1.1) [RHS<=1]` | #2890, #2892, #2925, #2928, #2934, #2937, #2970, #3024, #3025, #3026, #3040, #3060, #3117 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2893, #2895, #2912, #2944, #2947, #2960, #2965, #2968, #3012, #3035, #3062, #3097, #3098, #3111 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2946, #2997, #3001, #3005, #3049, #3050, #3069, #3070, #3071 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2902 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #2904, #2958, #2991, #3007, #3008, #3033, #3034, #3039, #3043 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #3022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2953 `Mg <- (Al<=0.9, Ca<=0, K<=0.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #3032, #3042, #3045, #3047 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2966, #2972 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2990 `Mg <- (Ba<=0, Ca<=0, K<=0.2, Na<=0.2, Si<=0.5, Type<=4) [RHS<=1]` | #3044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3016 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #3017, #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3246 `Mg <- (Ca<=1, ID<=15, Na<=0.3, Si<=0) [RHS<=0.9]` | #3119, #3121, #3141, #3158, #3159, #3162, #3163, #3165, #3166, #3190, #3191, #3215, #3216, #3218, #3225, #3226, #3229, #3231, #3253, #3257, #3260, #3299, #3308, #3341, #3381, #3400, #3401, #3454, #3455, #3457, #3458, #3475, #3481, #3485, #3503, #3504 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3124 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=0) [RHS<=0.9]` | #3392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3266 `Mg <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3125, #3129, #3179, #3293, #3303, #3304, #3393, #3396, #3466 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.9 | #3130 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #3180, #3429 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3131 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3134, #3136, #3184 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3144 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3363, #3364, #3367, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3149, #3150 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3153 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #3235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3154, #3155, #3242 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3156 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3161 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #3167, #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3168, #3234, #3322 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3240, #3311, #3314 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3172 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3238 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3175, #3217 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3205 `Mg <- (Al<=0.8, Ca<=0, ID<=15, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3206, #3207, #3208, #3209, #3211, #3214, #3227, #3248, #3249, #3250, #3255, #3351, #3352, #3353, #3354, #3372, #3373, #3374, #3375, #3378, #3389, #3420, #3421, #3422, #3423, #3424, #3425, #3502 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #3221 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3237 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3232, #3236, #3460 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3239, #3313, #3459 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3276 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #3283, #3357, #3440, #3442 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3328 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #3331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3403 `Mg <- (Al<=0, Ca<=1, ID<=15, K<=0.3, Na<=1) [RHS<=0.9]` | #3406, #3407, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3404 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3507, #3591, #3647, #3656, #3674, #3680, #3741, #3743 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3580, #3721 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3525 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #3552, #3561, #3566, #3584, #3675, #3679, #3716 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3527 `Mg <- (Al<=0.1, ID<=15, K<=0.1, Na<=0) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3528 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3560, #3579 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530, #3707 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3659 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #3531, #3532, #3533, #3534, #3535, #3538, #3539, #3540, #3541, #3542, #3543, #3545, #3548, #3554, #3562, #3596, #3597, #3598, #3599, #3601, #3602, #3632, #3640, #3645, #3660, #3661, #3662, #3663, #3664, #3666, #3668, #3669, #3671 | condizione ridondante × 33 |
| RHS=Mg, soglia 0.8 | #3577 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3537 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3742 `Mg <- (Al<=0.1, ID<=1, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #3557 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3650 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #3712, #3727, #3730, #3732 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3909 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #3759, #3770, #3772, #3774, #3775, #3778, #3780, #3783, #3786, #3787, #3818, #3819, #3820, #3823, #3824, #3827, #3828, #3838, #3839, #3847, #3860, #3861, #3862, #3866, #3867, #3868 | condizione ridondante × 26 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3794, #3803 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3872 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #3765, #3858 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3887 `Mg <- (Al<=0.1, ID<=1, K<=0.1, Si<=0.9) [RHS<=0.7]` | #3797 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3888 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #3810, #3898 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811, #3900 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3904 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3901 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3974 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #4051 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #3934, #3975, #3976 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4143 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #4062, #4091, #4126, #4127, #4192 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4067, #4069, #4072, #4118, #4122, #4128 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #4238 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #4092, #4100, #4129, #4130, #4131, #4133, #4134, #4135, #4146, #4162, #4166, #4173, #4176, #4178, #4179, #4181, #4183, #4184, #4185, #4186, #4187, #4188, #4189, #4190, #4205, #4210, #4215, #4223, #4224, #4244 | condizione ridondante × 30 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4200 `Mg <- (Al<=0.2, ID<=1, K<=0, Si<=1.5) [RHS<=0.5]` | #4113, #4121, #4125, #4203 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4124, #4234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4260 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #4248, #4250, #4261, #4302 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4264 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4288 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4280, #4289 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4290 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4329 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #4312, #4319, #4331, #4358, #4359, #4410, #4412 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4313, #4375 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4354, #4398 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4402 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #4341, #4395, #4415 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #4346 `Mg <- (Fe<=0, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #4367 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4397 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #4351, #4387 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4377 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #4399, #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4384 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4388 `Mg <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0.3]` | #4389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4471 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #4416, #4419, #4443, #4472 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4417 `Mg <- (Al<=0.4, Ba<=0, ID<=1, K<=0.4, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4438 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #4432 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4447 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4448, #4481 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4486 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #4449, #4484 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4710, #4766 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4625, #4629, #4652, #4654, #4711, #4716, #4738, #4740, #4753, #4756, #4798 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4675 `Al <- (Ca<=1, ID<=14, Si<=1) [RHS<=1.5]` | #4596, #4824 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4599, #4628, #4799 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4718, #4751, #4773, #4789 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4677, #4680, #4719, #4729, #4732, #4734, #4736, #4741, #4747, #4748, #4761, #4807, #4813 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4610, #4676, #4678, #4694, #4699, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4611, #4619, #4633, #4670, #4671, #4725, #4800, #4808 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4613, #4728 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4623, #4682, #4683, #4720, #4726, #4730, #4814 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4667 `Al <- (Ba<=1, ID<=7, Na<=0.3) [RHS<=1.5]` | #4615, #4762 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4755 `Al <- (Ba<=0, ID<=8, K<=1.5, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4618, #4697, #4752, #4816 | sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4624 `Al <- (Ba<=0, Ca<=1, ID<=8, Mg<=1.5) [RHS<=1.5]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4695, #4819 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4691, #4723 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4794 `Al <- (Ba<=0, Ca<=0, Na<=0.4, Si<=1.2) [RHS<=1.5]` | #4632, #4828 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634, #4827 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4809 `Al <- (Ba<=0, Ca<=0, Si<=1, Type<=1) [RHS<=1.5]` | #4635, #4704, #4815 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4636, #4637, #4780, #4792 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4685 `Al <- (Ca<=4, ID<=15, Na<=0.7, Type<=0) [RHS<=1.5]` | #4643, #4672, #4684, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4782, #4790, #4823, #4825 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4651, #4757 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4745 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4673 `Al <- (Ca<=0, ID<=15, Si<=1) [RHS<=1.5]` | #4781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4703, #4705 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4731 `Al <- (Ca<=5, Mg<=0.7, Na<=1.5, Type<=0) [RHS<=1.5]` | #4749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4735 `Al <- (Ca<=3, ID<=15, K<=1.5, Mg<=1.5, Type<=0) [RHS<=1.5]` | #4739, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4916 `Al <- (Ba<=0, Ca<=0, Na<=1.3, Si<=0.3) [RHS<=1.4]` | #4832, #4876, #4930 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4938 `Al <- (ID<=13, Na<=0.2, Si<=1.4) [RHS<=1.4]` | #4836, #4885, #4893, #4920, #4929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4934 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4840, #4860, #4877 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4919 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4847, #4859, #4905 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882, #4912, #4943 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4853 `Al <- (Ba<=0, K<=0.6, Na<=0.3, Si<=0.5) [RHS<=1.4]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4941 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4861, #4862, #4878, #4907, #4925, #4927, #4932 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4890, #4895, #4935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4922 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4936 `Al <- (Ca<=3, ID<=13, Na<=0.1) [RHS<=1.4]` | #4896, #4939 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4903 `Al <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4917 `Al <- (Ba<=1, Ca<=1, Na<=0, Si<=1.1) [RHS<=1.4]` | #4946 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4952 `Al <- (Ba<=0, Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5068 `Al <- (Ba<=0, Ca<=0, Si<=0.3, Type<=3) [RHS<=1.3]` | #4956, #4957, #4962, #5009, #5076, #5081 | condizione ridondante × 6 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #5037, #5077 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5066 `Al <- (Ba<=0, Ca<=0, Si<=0.6, Type<=1) [RHS<=1.3]` | #4959 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5031 `Al <- (Ca<=1, Na<=0.3, Si<=1.5, Type<=2) [RHS<=1.3]` | #4966, #4978, #4991, #4993, #5007, #5016, #5033, #5042, #5089 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4975, #4976, #4983, #4987, #4988, #4990, #5013, #5045, #5063, #5065, #5086, #5092 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5012, #5017, #5041, #5064, #5090 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5030, #5061 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4985 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #5005, #5053 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #5026, #5027, #5056, #5071 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4992 `Al <- (Ba<=0, Ca<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5034, #5075 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4995 `Al <- (Na<=0, Si<=0.1) [RHS<=1.3]` | #5001, #5002, #5062 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5073 `Al <- (Ca<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #4999, #5052, #5067 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5024 `Al <- (Ca<=1, Na<=0.3, Type<=0) [RHS<=1.3]` | #5032 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5051, #5091 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5055 `Al <- (Ba<=0, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.3]` | #5078 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5155 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #5094, #5131 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231, #5233 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5146, #5181, #5187 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5105, #5107, #5108, #5124, #5125, #5143 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5103 `Al <- (Ba<=1, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5200, #5202 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5104, #5111, #5122 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5110 `Al <- (Ca<=0, Mg<=1.4, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5126, #5184, #5226 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5135, #5159, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5247, #5249 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5232 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #5123, #5176 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5217 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5127, #5174, #5199 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5129 `Al <- (ID<=15, K<=1.5, Na<=0.2, Type<=0) [RHS<=1.2]` | #5157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5133, #5134, #5190, #5191, #5238, #5239 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5145, #5228, #5242, #5244, #5250 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5192, #5193, #5210 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5195, #5209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5154 `Al <- (Ba<=2, ID<=15, K<=1.5, Na<=0.3, Type<=0) [RHS<=1.2]` | #5162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5161 `Al <- (Ba<=0, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1.2]` | #5234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5254 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1.1]` | #5324, #5325, #5342 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5353, #5354, #5455, #5457, #5458 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5344, #5350, #5374, #5413, #5454, #5505, #5510 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5288, #5336, #5358, #5423, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5259, #5286, #5299 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5275 `Al <- (Ca<=1, Mg<=1.4, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5261, #5262, #5274, #5283, #5387, #5389, #5405, #5483, #5485, #5490 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5263, #5269, #5276, #5281, #5388, #5406, #5494 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5518 `Al <- (Ca<=0, ID<=15, Na<=0.2) [RHS<=1.1]` | #5264, #5280, #5292, #5312, #5333, #5390, #5424, #5519 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5266, #5305, #5349 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5271 `Al <- (Ca<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=1.1]` | #5290, #5294, #5523 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5272, #5295, #5527 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488, #5528 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5491, #5493 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5282 `Al <- (Ca<=0, Mg<=1.4, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5338, #5380, #5385, #5393, #5395, #5396, #5492 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5346 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5379, #5422, #5461 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5381, #5392, #5486, #5487 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5316, #5359, #5420, #5429, #5445 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5426 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5473 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5303, #5375, #5416, #5448, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5509 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5310, #5411 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5355, #5370, #5469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5371, #5373, #5404, #5407, #5438, #5439, #5470 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5377, #5462, #5500 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5499 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5409, #5417, #5432, #5449, #5478, #5481, #5502 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5410, #5442, #5456, #5459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5443 `Al <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5474 `Al <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #5451 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5530, #5599, #5635, #5675, #5722, #5800, #5808, #5811, #5824, #5842, #5861 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5818 `Al <- (Ca<=2, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #5531, #5600, #5684, #5685, #5841, #5862 | sbilanciata × 6 |
| RHS=Al, soglia 1 | #5843 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5532, #5653, #5723 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5547, #5651, #5652, #5695, #5731, #5769, #5789, #5790, #5865 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5536 `Al <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1]` | #5683 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5537, #5604, #5656, #5712, #5718, #5784, #5869 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5538, #5613 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5539, #5561, #5563, #5590, #5596, #5607, #5611, #5624, #5706, #5741, #5743, #5746, #5774, #5831, #5833, #5835, #5847, #5878 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5771 `Al <- (Na<=0.1, Si<=0) [RHS<=1]` | #5540, #5581, #5625, #5642, #5763, #5806, #5848, #5852 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5751 `Al <- (ID<=15, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5681, #5682, #5798, #5801, #5825 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5644, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5639 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #5544, #5545, #5700, #5776, #5777 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5546, #5578, #5614, #5620, #5666, #5668, #5670, #5735, #5736, #5737, #5747, #5775, #5805, #5807, #5836, #5838, #5881 | condizione ridondante × 17 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5548, #5552, #5593 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5551 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5555, #5557, #5711, #5713, #5887 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5564 `Al <- (Ca<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #5568, #5572, #5630 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566, #5589, #5631, #5733 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5622 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #5571, #5634, #5716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5580 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5587 `Al <- (Ca<=1, K<=0.5, Mg<=0, Na<=0.2) [RHS<=1]` | #5772 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5588 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5680, #5690, #5691, #5760, #5761 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5636 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693, #5694, #5721, #5752, #5762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5601 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5664, #5678, #5726, #5757, #5799, #5864 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5766, #5767 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5605, #5689, #5727 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5608, #5679, #5730, #5759 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710, #5857 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5616 `Al <- (ID<=15, K<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #5676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5673 `Al <- (Ba<=1, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5617, #5619, #5677, #5796, #5797 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #5621 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=4) [RHS<=1]` | #5740 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5655 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=1.4) [RHS<=1]` | #5637, #5640, #5780, #5786 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5744 `Al <- (Ca<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #5638, #5792, #5793, #5802, #5804, #5883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5860 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #5645 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5872 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #5647, #5658, #5815, #5871 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5650 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5657 `Al <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5) [RHS<=1]` | #5783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5667 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.4, Type<=3) [RHS<=1]` | #5671, #5672, #5738 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5696 `Al <- (Ca<=2, ID<=13, K<=0.4, Na<=0.2, Si<=0.7) [RHS<=1]` | #5770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5748 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Type<=4) [RHS<=1]` | #5749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5765, #5768, #5788 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5891 `Al <- (ID<=13, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #5893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6327 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5895, #6077, #6151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #5937, #6060, #6180, #6310 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6251, #6259 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6252 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900, #6078 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5903, #5988, #6096 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5904, #5905, #5910, #6117, #6142, #6197, #6198, #6238, #6268, #6271, #6275, #6351, #6362, #6366 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5909 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.9]` | #6125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5911 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6082, #6131, #6138, #6256, #6260 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5942, #5948, #5954, #5955, #5960, #5975, #5976, #6028, #6030, #6038, #6046, #6108, #6121, #6191, #6228, #6263, #6295, #6314, #6323, #6325, #6344, #6346, #6349 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5914 `Al <- (Ca<=2, ID<=10, K<=0.7, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #5915, #5932, #5987 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5917 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5916, #5931, #5989, #5990 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #6194 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5951, #6292 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6047 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #5920 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6365 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5924 `Al <- (ID<=15, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #6022, #6090, #6091, #6274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #5925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6087 `Al <- (Ba<=0, ID<=8, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #6055, #6061 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5936, #5940, #5941, #5995, #5996, #5999, #6041, #6045, #6212, #6222, #6223, #6309, #6389 | condizione ridondante × 13 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5946 `Al <- (Ca<=1, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #6100 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6116 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #5947, #5950, #6290, #6356 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #5979 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5962, #5963, #5964, #5965, #5972, #6014, #6015, #6016, #6017, #6018, #6112, #6122, #6244, #6312, #6313, #6317 | condizione ridondante × 16 |
| RHS=Al, soglia 0.9 | #5966 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.9]` | #5971, #6320 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #5967, #6013, #6019, #6020, #6201, #6243, #6318 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6340 `Al <- (Ca<=1, Si<=0, Type<=0) [RHS<=0.9]` | #5968, #5994, #6037, #6102, #6210, #6278, #6296, #6319 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #5978 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6192 `Al <- (K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.9]` | #5981 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5997 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6003 `Al <- (Ca<=0, ID<=15, Na<=0.2, Si<=0.7) [RHS<=0.9]` | #6050, #6066, #6154, #6155, #6160, #6169 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6285 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6010, #6287, #6354 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6039 `Al <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0.9]` | #6114, #6359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6056 `Al <- (ID<=6, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6059 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6173, #6176, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6064, #6086, #6175, #6185, #6234, #6236 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6067 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #6070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6069 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.9]` | #6089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6072 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6074, #6080, #6170, #6255, #6258 | sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #6073 `Al <- (Ca<=2, ID<=13, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6083 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6084, #6172 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6167, #6218, #6284, #6286, #6334 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6135, #6283 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203, #6208 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6162 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6189, #6217 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6164 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6231, #6232, #6233 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #6186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6235 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6219, #6224, #6311 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6355 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6372, #6387, #6388 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262, #6300 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6364, #6375 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6367 `Al <- (ID<=14, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #6371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6393, #6394, #6395, #6396, #6402, #6480, #6537, #6538, #6539, #6562, #6577, #6578, #6580, #6581, #6584, #6631, #6632, #6660, #6681, #6684, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6397, #6398, #6400, #6473, #6474, #6475, #6476, #6583, #6585, #6625, #6626, #6645, #6646, #6671, #6672, #6674, #6742 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6404 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6405, #6420, #6421, #6465, #6466 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6471, #6519, #6520 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6408 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #6410, #6427, #6467, #6469 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6426 `Al <- (ID<=9, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #6409, #6411, #6428, #6429, #6468, #6470 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6416, #6424, #6544, #6545, #6728, #6729 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6417 `Al <- (ID<=11, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.8]` | #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6434, #6437, #6441, #6454, #6455, #6456, #6457, #6458, #6459, #6461, #6463, #6492, #6493, #6494, #6495, #6496, #6497, #6498, #6507, #6508, #6509, #6510, #6511, #6514, #6515, #6518, #6523, #6557, #6561, #6572, #6618, #6621, #6624, #6629, #6633, #6647, #6652, #6665, #6666, #6667, #6675, #6694, #6695, #6696, #6697, #6702, #6709, #6710, #6714, #6715, #6717, #6718, #6727 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6439 `Al <- (Ca<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6443, #6699, #6716, #6744, #6745 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6460 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.8]` | #6446, #6571, #6574, #6627, #6628, #6651, #6653 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6566, #6623, #6698 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6521 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0.8]` | #6453, #6522 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6586, #6630, #6636, #6683, #6707 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6482 `Al <- (Ca<=0, ID<=15, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6593 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6525 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6690 `Al <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6680, #6735 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6637 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6487 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6569, #6640, #6673, #6686, #6738 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6739 `Al <- (Ba<=1, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6489, #6736 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6620 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #6491 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6517 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #6648 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6546, #6555, #6599, #6603, #6608, #6614, #6644 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6530 `Al <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6533, #6535 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6542 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.9) [RHS<=0.8]` | #6552, #6654, #6662, #6663 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6543 `Al <- (Ba<=1, ID<=1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #6588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6551 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6705 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6610, #6613, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6582 `Al <- (ID<=9, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #6576, #6679 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6605, #6659 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6598, #6607, #6643 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6601 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6642 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6658, #6661 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6688 `Al <- (ID<=1, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6762 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #6751, #6783, #6805, #6806, #6807, #6809, #6848, #6849, #6850, #6948, #6953, #6970, #6971, #6975, #7016, #7042, #7052, #7107 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7056 `Al <- (ID<=3, K<=1.3, Na<=0) [RHS<=0.7]` | #6753, #6754, #6823, #6918, #6981, #6983, #7014, #7015, #7039, #7040, #7041, #7043, #7044, #7045, #7118, #7136, #7137 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6825, #6913, #6929, #7119 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6789 `Al <- (Ba<=0, Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6790, #6792, #7061 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6884 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6794, #6795, #6885 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6880, #6888, #6889, #6912, #6924, #7001, #7005 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6814, #6999 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6816 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.7]` | #6817, #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6820, #6832, #6876, #6877, #6878 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6824, #6900, #6965, #7018, #7076 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6854, #6894, #6898, #6914, #6915, #6931, #6963, #6980, #6982, #7074, #7075, #7077, #7078, #7117, #7120 | condizione ridondante × 16 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7122 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6834 `Al <- (Ca<=0, ID<=15, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6919, #6962, #6989, #7035 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6837, #7010, #7038, #7071, #7085, #7089, #7093, #7130, #7131 | sbilanciata × 7; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7091 `Al <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6836, #7133, #7135 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7080, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #7082, #7086, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7073, #7084 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6938 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.2, Si<=1.5) [RHS<=0.7]` | #6867, #6874, #6875, #6887, #6951, #7046, #7048, #7049, #7051 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6868 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.3) [RHS<=0.7]` | #7124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6883 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6896 `Al <- (ID<=8, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #6933, #6945, #7000, #7006 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6942, #6947 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7095 `Al <- (ID<=1, K<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6928, #6993 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7017 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #6972, #6973 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6979, #7021, #7025 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7023, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7019 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #7024, #7092 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7083 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7027, #7029 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #7100, #7101 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7050 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #7097 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7145, #7153 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7211 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0) [RHS<=0.6]` | #7148, #7149, #7170, #7213, #7216, #7233, #7278, #7279, #7280, #7282, #7287, #7288, #7305, #7444, #7475, #7523, #7534 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #7214 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7150, #7151, #7154 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7160, #7171, #7174, #7176, #7180, #7208, #7218, #7228, #7235, #7245, #7252, #7254, #7255, #7259, #7260, #7276, #7277, #7284, #7327, #7355, #7360, #7364, #7374, #7375, #7389, #7401, #7412, #7413, #7453, #7463, #7464, #7472, #7515, #7537 | condizione ridondante × 34 |
| RHS=Al, soglia 0.6 | #7248 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7161, #7236, #7409 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7323 `Al <- (ID<=2, K<=1.3, Na<=0) [RHS<=0.6]` | #7162, #7163, #7172, #7348, #7446, #7447, #7448, #7449, #7450, #7451, #7545 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7210 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7249, #7383, #7388, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7185, #7187, #7206, #7257, #7258, #7261, #7274, #7354, #7362, #7373, #7452, #7479, #7481, #7509, #7519 | condizione ridondante × 15 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490, #7494, #7495 | sbilanciata × 4 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483, #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7220 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #7473, #7506, #7550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7239, #7371, #7377, #7381, #7382 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7436 `Al <- (Ba<=0, Ca<=1, ID<=14, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.6]` | #7242, #7441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7361 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #7256 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7294 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7466 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #7295, #7297, #7303, #7517 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7302, #7330, #7331 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7308 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0, Na<=0.3) [RHS<=0.6]` | #7299, #7304, #7312, #7316, #7333, #7407, #7408, #7414, #7416, #7417, #7421, #7422, #7442, #7443, #7512, #7540, #7542, #7543, #7544 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7329, #7411 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7309, #7359, #7376, #7461, #7528, #7553 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7432, #7503 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7526, #7527 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7372, #7419 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7541 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.6]` | #7402, #7405, #7406, #7539 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7404 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7423 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #7532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7492 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7431, #7440, #7497 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7435, #7520 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7470 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.6]` | #7476, #7521, #7551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7505 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7685 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #7563, #7564, #7565, #7566, #7567, #7569, #7570, #7585, #7686, #7687, #7688, #7691, #7693, #7694, #7698, #7702, #7703 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.5 | #7692 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #7571 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7576, #7577, #7592, #7598, #7639, #7651, #7652, #7653, #7660, #7662, #7665, #7669, #7670, #7671, #7672, #7683, #7711, #7714, #7716, #7718, #7731, #7734, #7742, #7743, #7744, #7745, #7746, #7747, #7748, #7750, #7751, #7754, #7756, #7757, #7759, #7766, #7767, #7768, #7775, #7776, #7777, #7780, #7784, #7787, #7803, #7818, #7820, #7821, #7822, #7824, #7843, #7866, #7871, #7873, #7874, #7877, #7878, #7888, #7889, #7890 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7884 `Al <- (Ca<=0, ID<=6, Na<=0) [RHS<=0.5]` | #7578, #7579, #7580, #7586, #7587, #7588, #7590, #7591, #7596, #7597, #7829, #7830, #7885 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7841 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7615 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #7823, #7838, #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7708, #7806, #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7668 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7790 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7770, #7793 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7779 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.4, Si<=0.4) [RHS<=0.5]` | #7783, #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7849 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #7869, #7882 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #7908, #7932, #7966, #7970, #7974, #8002, #8007, #8010, #8011, #8013, #8014, #8022, #8034, #8035, #8043, #8045, #8046, #8058, #8059, #8062, #8068, #8084, #8089 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 9 |
| RHS=Al, soglia 0.4 | #7924 `Al <- (Ba<=0, ID<=2, Mg<=0, Na<=0.2) [RHS<=0.4]` | #7971 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7964 `Al <- (K<=0, Mg<=0, Na<=0.1, Si<=0) [RHS<=0.4]` | #7956, #7959, #8087 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8094 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #8102, #8106, #8129, #8132, #8134, #8135, #8136, #8140, #8145, #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Al, soglia 0.2 | #8187 `Al <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #8203, #8216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8283, #8304, #8305, #8307, #8451, #8483, #8497, #8559, #8600, #8621, #8632 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8591 `Si <- (Al<=0.1, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8259, #8380, #8433, #8615 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8303, #8363, #8370, #8371 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8262 `Si <- (Al<=0, Ca<=1, Mg<=0.7, Na<=1.1, Type<=3) [RHS<=1.5]` | #8298, #8299, #8364, #8553 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8314 `Si <- (Ba<=0, Ca<=0, ID<=8, Mg<=0) [RHS<=1.5]` | #8268, #8269, #8289, #8292, #8342, #8350, #8351, #8352, #8378, #8382, #8406, #8407, #8410, #8411, #8412, #8442, #8594, #8598, #8599, #8643 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8546 `Si <- (ID<=15, K<=0.1, Na<=0) [RHS<=1.5]` | #8270, #8271, #8349, #8413, #8416, #8419, #8420, #8421, #8422, #8481, #8501, #8502, #8506, #8515, #8524, #8627, #8644 | condizione ridondante × 17 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8456 `Si <- (Al<=0.1, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8277, #8278, #8457 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8280, #8297, #8346, #8387, #8526, #8629, #8647 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8281, #8282, #8348, #8414, #8454, #8478, #8479, #8494 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8491, #8492 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8473 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8409, #8635 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8582 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8294, #8588 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8295, #8319, #8327, #8328, #8337, #8374, #8376, #8377, #8427, #8503, #8518, #8519, #8525, #8527 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8641, #8642 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8300, #8383, #8426, #8428, #8529 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8306 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8401, #8405, #8557, #8562 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8589 `Si <- (Al<=1.1, K<=0, Na<=0) [RHS<=1.5]` | #8309, #8385 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8464, #8467, #8517 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8343, #8345, #8550, #8551 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8344, #8439, #8628, #8631 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8496 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8651 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8356, #8607 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8361, #8499, #8505, #8511 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8396, #8402 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8368 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8395 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8389 `Si <- (Al<=0.2, Ba<=2, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8554 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8398, #8399, #8400, #8555, #8556 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8423 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8443, #8580, #8602, #8658 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8538 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #8444, #8567, #8568, #8623 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8448 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8537, #8573, #8622 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8610 `Si <- (Al<=0, Ca<=1, Mg<=0.4, Na<=1.1) [RHS<=1.5]` | #8469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8535, #8542, #8625 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8566, #8624, #8626 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8574, #8577, #8583 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8576 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8649 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8579 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8581 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8645 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8652, #8657 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8660, #8670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8673, #8676, #8677, #8678, #8679, #8680, #8796 | condizione ridondante × 7 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8684, #8815, #8820 | sbilanciata × 3 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8765, #8811, #8868, #8895, #8897 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8688 `Si <- (Al<=0.2, Ba<=0, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8738 `Si <- (Ca<=0, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8690, #8755, #8908 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8861 `Si <- (Al<=1.4, Ba<=0, Ca<=1, K<=0, Mg<=1, Na<=0.6) [RHS<=1.4]` | #8696, #8857 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8698, #8701, #8702, #8705, #8713, #8727, #8728, #8732, #8749, #8752, #8753, #8770, #8828, #8880, #8892 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8836, #8845 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729, #8789 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8731, #8741, #8827, #8890 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8837 `Si <- (K<=0, Mg<=0.4, Na<=0.3, Type<=4) [RHS<=1.4]` | #8740, #8742 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8744 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=1.5, Na<=0.7, Type<=0) [RHS<=1.4]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8781 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=1.5) [RHS<=1.4]` | #8754, #8787 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8762 `Si <- (Ba<=0, K<=0, Na<=0, Type<=5) [RHS<=1.4]` | #8767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8810 `Si <- (Ca<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8774, #8775, #8777, #8778, #8779, #8824, #8825, #8829, #8830, #8831, #8832, #8833, #8835, #8909 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8819 `Si <- (K<=0.1, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8887 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8881 `Si <- (Al<=0, Ca<=1, Mg<=0.3, Na<=1.1) [RHS<=1.4]` | #8807 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8812, #8901, #8903, #8904 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8873 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8852 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.4]` | #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8864 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8870, #8871 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9040, #9043 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #8927, #8928, #8949, #8952, #8973, #9015, #9019, #9080, #9088, #9117, #9264, #9298, #9300 | condizione ridondante × 13 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9051 `Si <- (Ca<=0, K<=0, Na<=0) [RHS<=1.3]` | #8932, #8934, #9012, #9014, #9026, #9056, #9057, #9058, #9062, #9065, #9069, #9070, #9071, #9101, #9102, #9139, #9175, #9177, #9203, #9232, #9321 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8933 `Si <- (Ca<=1, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.3]` | #9055, #9063, #9142, #9258 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8940, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #8942, #8977, #8980, #8983, #8984, #8985, #8994, #9000, #9009, #9010, #9031, #9052, #9129, #9180, #9183, #9186, #9187, #9226, #9240, #9248 | condizione ridondante × 20 |
| RHS=Si, soglia 1.3 | #9016 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.8) [RHS<=1.3]` | #8943, #9315 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8947 `Si <- (Al<=0.1, Ca<=0, K<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #8948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8950 `Si <- (Al<=0, Ca<=1, K<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9149, #9188, #9197 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #9200 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8959 `Si <- (Al<=0.1, Ca<=1, ID<=11, K<=0, Mg<=0.5) [RHS<=1.3]` | #8957, #8958, #8970, #8971, #8972, #8974, #9146, #9167 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #8960 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8962 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8969 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9284, #9286 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9060, #9112 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9013 `Si <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #9066, #9068 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121, #9168 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9105, #9113, #9114, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124, #9276 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9191 `Si <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=1.3]` | #9024, #9054, #9073 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9135, #9292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9212 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9029 `Si <- (Al<=0.2, Ca<=1, K<=0.2, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9041 `Si <- (Al<=0, Ca<=1, K<=0.4, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=1.3]` | #9033, #9044 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9120, #9224, #9304 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9231 `Si <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.3]` | #9053, #9293, #9319 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9072 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=15, Na<=0) [RHS<=1.3]` | #9162, #9233, #9323 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9076 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #9096, #9236, #9237, #9257 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #9090, #9091, #9213, #9214, #9254, #9279, #9280 | condizione ridondante × 7 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094, #9234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9097 `Si <- (Al<=0.2, Ca<=1, ID<=15, Mg<=0.8, Na<=0.6, Type<=0) [RHS<=1.3]` | #9252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9285 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9118, #9133 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9158, #9176, #9179, #9205, #9322 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9235 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9192 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9201 `Si <- (Al<=0.2, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9193, #9275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9227 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9243 `Si <- (Al<=1.4, Ba<=0, Ca<=1, K<=0.1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9272 `Si <- (Al<=0.5, Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9328 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #9426 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331, #9608 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9334 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.2]` | #9694, #9696 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9403 `Si <- (Al<=1.1, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9337, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9544 `Si <- (Ca<=0, Mg<=0.9, Na<=0.1) [RHS<=1.2]` | #9336, #9395, #9399, #9411, #9414, #9455, #9457, #9459, #9460, #9515, #9592, #9593, #9594, #9596, #9597, #9602, #9603, #9604, #9611, #9641, #9644, #9653, #9654, #9736, #9773 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9635 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9342, #9348, #9406, #9408, #9473, #9490, #9688, #9740, #9741 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9520 `Si <- (Al<=0.1, Ca<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9343, #9347 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9350, #9560, #9581, #9587, #9588 | sbilanciata × 5 |
| RHS=Si, soglia 1.2 | #9400 `Si <- (Ca<=3, ID<=2, K<=0, Mg<=0.4) [RHS<=1.2]` | #9352, #9397, #9510, #9585 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9586 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.5) [RHS<=1.2]` | #9353, #9354, #9363 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9376 `Si <- (Ba<=0, Ca<=0, ID<=4, Mg<=0) [RHS<=1.2]` | #9355, #9377, #9396, #9447, #9448, #9714, #9715, #9716, #9717 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9712 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #9356, #9495, #9677, #9679, #9692 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364, #9468 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9366, #9483, #9540, #9547, #9687, #9710, #9725, #9754 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9374, #9375, #9657, #9707 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9651 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #9384, #9385, #9595, #9684 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9600 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.2]` | #9390, #9601 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9580 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9543, #9660, #9755 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9607 `Si <- (K<=0, Mg<=0.1, Na<=0.2, Type<=4) [RHS<=1.2]` | #9412, #9467 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9416, #9469, #9475, #9606 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9612, #9631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429, #9628 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9431 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.5, Type<=1) [RHS<=1.2]` | #9432, #9433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9573 `Si <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9439, #9446, #9709 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9452 `Si <- (Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9451, #9454 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549, #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9456 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9698 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9463 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=13, Na<=0) [RHS<=1.2]` | #9566, #9567, #9572, #9666, #9667, #9669, #9772, #9774 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9470, #9542 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9472 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9474, #9620 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9738 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #9491, #9742, #9745, #9759 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9702 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9506, #9553, #9561 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9747 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9583 `Si <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9526, #9528, #9579, #9584 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9534 `Si <- (Al<=0.7, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1.2]` | #9610, #9673 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9552 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0, Na<=0.4) [RHS<=1.2]` | #9563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9565, #9746 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9737 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9591, #9676, #9689 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9613 `Si <- (Ba<=0, ID<=15, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9675 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9624, #9626, #9706 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9859 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #9777, #9816, #9868, #9881, #9945, #9946, #9952, #9990, #9991, #9994, #10080 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10081 `Si <- (Al<=0.2, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.1]` | #9784 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #10034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9792, #9964, #10002, #10028, #10029 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10014 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #9793, #10036 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9863, #9931, #9940, #10016 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9795, #9798, #9800, #9802, #9803, #9897, #9899, #9903, #9905, #9922, #9958, #9959, #9968, #9969, #9997, #10000, #10003, #10006, #10009 | condizione ridondante × 19 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9936 `Si <- (ID<=2, K<=1.5, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9806, #9867, #9938 | sbilanciata × 4 |
| RHS=Si, soglia 1.1 | #9956 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #9804, #9805, #9898, #9900, #9904, #9906, #9925, #9962, #9970, #9971, #9972, #9999, #10001, #10005, #10007, #10042 | condizione ridondante × 16 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9869 `Si <- (Al<=1.2, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9808, #9947 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9833 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #9810 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10047 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #9814 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9818 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9988, #9993, #10072 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9973, #10093 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9839 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.1]` | #9856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #9871, #10012, #10015, #10040 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #9861, #10090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #9896 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9874 `Si <- (Al<=0.2, Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9885 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892, #10055 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9895 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9965, #10092 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9930 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #9902, #9989 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9907 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9924, #9981, #9982, #9987 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10086 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9967 `Si <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0, Type<=1) [RHS<=1.1]` | #10008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9980 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #10082 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10030 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10076 `Si <- (Ca<=1, ID<=15, K<=0.5, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10057, #10077 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #10088 `Si <- (Al<=0.3, Ca<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #10075, #10097, #10104 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10198 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #10110, #10194, #10249, #10250, #10251, #10275, #10305, #10347, #10461, #10467, #10468, #10469, #10496 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10567 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #10112, #10123, #10146, #10152, #10243, #10260, #10352, #10355, #10357, #10360, #10447, #10449, #10458, #10480, #10481, #10487, #10501, #10506, #10538, #10547, #10549, #10561 | condizione ridondante × 22 |
| RHS=Si, soglia 1 | #10257 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #10116, #10403, #10422 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10119 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10276, #10290, #10292, #10510, #10531 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10262 `Si <- (Ca<=0, Mg<=0.7, Na<=0) [RHS<=1]` | #10127, #10128, #10130, #10132, #10147, #10179, #10256, #10263, #10264, #10338, #10340, #10342, #10344, #10393, #10412, #10435, #10438, #10514, #10518, #10521, #10523, #10526, #10529, #10533 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10131, #10174, #10175, #10281, #10322 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10134 `Si <- (Ca<=4, ID<=15, K<=0.1, Na<=0) [RHS<=1]` | #10148, #10258, #10337, #10339, #10341, #10343, #10346, #10411, #10446, #10511, #10517, #10520, #10522, #10525, #10528, #10530, #10568, #10569 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10138 `Si <- (ID<=7, K<=1.5, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10268, #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10364 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #10140, #10267, #10455 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10180 `Si <- (ID<=3, K<=0.4, Mg<=0, Na<=0.6) [RHS<=1]` | #10142, #10144 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10143 `Si <- (ID<=3, K<=1.5, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #10270, #10454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10209, #10380, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10153 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10181, #10391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10158 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10155, #10170, #10383, #10563 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10186, #10428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10161, #10336, #10394, #10413, #10489, #10512, #10557, #10570 | condizione ridondante × 8 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10516, #10524 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10166 `Si <- (ID<=3, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10168, #10350, #10406 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10234, #10327, #10329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10324 `Si <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10200, #10328 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10201 `Si <- (Al<=0.2, Ca<=3, ID<=3, K<=0, Mg<=0.3) [RHS<=1]` | #10285, #10293, #10332 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10348 `Si <- (Ba<=0, ID<=2, K<=1.5, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10204, #10205, #10210, #10358, #10361, #10532 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10206, #10278, #10330, #10367, #10381, #10382, #10400, #10541, #10543, #10544 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10208 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0, Na<=0.6) [RHS<=1]` | #10488 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10213 `Si <- (Al<=0.2, Ba<=2, ID<=4, Mg<=0, Na<=0.7) [RHS<=1]` | #10335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10244 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10490 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10245 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0, Na<=0.8, Type<=0) [RHS<=1]` | #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10254, #10302, #10459, #10460, #10551, #10564 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10345, #10519 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10334 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10325, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10326 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.1) [RHS<=1]` | #10331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10546 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10415 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10402 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #10408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10410 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10463 `Si <- (Al<=0.2, Ba<=0, ID<=13, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10464, #10465 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10605 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10580, #10762 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10815 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #10582, #10583, #10585, #10586, #10665, #10700, #10742, #10743, #10744, #10745, #10746, #10747, #10748, #10749, #10756, #10759, #10760, #10761, #10795, #10827, #10840, #10841, #10842, #10843, #10844, #10845, #10847, #10848, #10849 | condizione ridondante × 29 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10683 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10675 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #10589 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10604 `Si <- (ID<=2, K<=1.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10593, #10769, #10874 | sbilanciata × 3 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10599, #10741, #10752 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10595 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10606, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10611, #10659, #10766, #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10597 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10610, #10763 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10603 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.1) [RHS<=0.9]` | #10755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10607 `Si <- (ID<=1, K<=0, Mg<=0, Na<=0.8) [RHS<=0.9]` | #10620, #10621, #10689, #10728, #10732, #10740, #10778 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10617 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10687, #10725, #10785, #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10647, #10658 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10694 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=0.9]` | #10652, #10719 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10657 `Si <- (Al<=0.8, Ca<=1, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10660, #10679, #10685, #10721, #10722, #10729, #10772, #10776, #10852 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10714 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10662 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10720 `Si <- (Al<=0.3, ID<=12, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10663 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10830 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10671 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10698 `Si <- (Ba<=0, Ca<=1, K<=0.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10794 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10711, #10782, #10812 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10717 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #10735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10723 `Si <- (Al<=0.2, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10796, #10867 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10764, #10872 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10780 `Si <- (Ba<=0, ID<=15, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10836 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10829 `Si <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #10832, #10837, #10838 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10886, #10888, #10891, #10905, #10906, #10907, #10908, #10911, #10912, #10913, #10915, #10920, #10921, #10964, #10965, #10966, #10967, #10968, #10969, #11034, #11035, #11036, #11037, #11038, #11040, #11042, #11101, #11102, #11175, #11182, #11183, #11184, #11185, #11218, #11222 | condizione ridondante × 35 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11067 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10903, #10972, #11105 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10917, #10918 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10993 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #10925, #10980, #11027 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944, #10988, #11022, #11030, #11081, #11209 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #10945 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10952, #10953, #10956, #11058, #11061, #11118, #11121, #11122, #11138 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11013 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #10946, #11059, #11164 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11016 `Si <- (Ba<=0, Ca<=1, ID<=2, K<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11014, #11057, #11165 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #10948, #10949, #10951, #11099 | sbilanciata × 4 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #11065 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11180 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #10970 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11074 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #10979, #10986, #10987, #11019, #11020, #11026, #11075, #11076, #11199, #11208, #11210 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10989 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #11024, #11031 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #11025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10999, #11106, #11176, #11223 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11187 `Si <- (Al<=0.1, Ba<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #11000, #11088 | sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #11070 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #11029, #11085 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115, #11131 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11113, #11171, #11221 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11056 `Si <- (Ba<=0, ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11062, #11107, #11108, #11114, #11128, #11130 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11060 `Si <- (Ba<=0, ID<=13, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.8]` | #11132 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11063 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11201, #11206 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11109 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #11112, #11126, #11129, #11162, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.8 | #11110 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #11158, #11160 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11119 `Si <- (Al<=0.2, Ba<=0, ID<=13, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11123 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #11124, #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.7 | #11225 `Si <- (Al<=0.1, ID<=15, Na<=0) [RHS<=0.7]` | #11248, #11250, #11309 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #11226 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11228, #11233 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11229 `Si <- (Ca<=0, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11231, #11232, #11310 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #11249 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #11236, #11239, #11240, #11242, #11243, #11258, #11259, #11262, #11273, #11274, #11312, #11313, #11314, #11315, #11316 | condizione ridondante × 15 |
| RHS=Si, soglia 0.7 | #11237 `Si <- (Al<=0.3, Ba<=0, ID<=6, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0.7]` | #11238, #11241 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #11266 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11279 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11286, #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.7 | #11276 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278, #11285 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11381 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11324, #11327, #11328, #11349, #11383, #11385, #11394, #11399, #11405, #11406, #11408 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11343, #11345, #11347, #11350, #11354, #11355, #11379, #11402, #11404 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11435 `Si <- (Al<=0.4, Ba<=0, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #11423, #11425, #11426, #11437, #11507, #11509 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11441 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #11453, #11455, #11472, #11474, #11497 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11442 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #11475 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11456 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #11483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11457 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.1) [RHS<=0.5]` | #11471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11473 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.5]` | #11479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11658 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11648 `K <- (Al<=1.3, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.5]` | #11612, #11647 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11668 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11628 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Type<=2) [RHS<=1.5]` | #11629, #11642 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11653 `K <- (Al<=1.1, Ca<=4, Fe<=0, ID<=4, Na<=1.5) [RHS<=1.5]` | #11630, #11636 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11644 `K <- (Al<=0.8, Ba<=1, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11635 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11646 `K <- (Al<=0.5, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11634, #11673 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11637 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11688 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11651 `K <- (Al<=1.4, Ca<=2, ID<=15, Na<=0.4) [RHS<=1.5]` | #11652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11656 `K <- (Al<=0.2, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11665 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11693, #11737, #11782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11870 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11772, #11773, #11830, #11954, #12010, #12023, #12044, #12046, #12064, #12116 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11754, #11829, #11969, #11971, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11700, #11701, #12068 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11702, #11732, #11760, #11826, #12029, #12048, #12067, #12117, #12119 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703, #12108, #12109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12161 `K <- (Al<=0.6, Mg<=0.4, Na<=0.5, Si<=1) [RHS<=1.4]` | #11704, #11835, #12106, #12169 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11823, #11866, #11956, #11958, #12166 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11926, #11964, #11968, #12056 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #12177 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11960, #12084, #12086, #12127, #12172 | condizione ridondante × 10 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11717, #11794, #11961, #11972, #11980, #11983, #11993, #12171, #12187 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11925 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #12019, #12110 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12076 `K <- (Al<=0.7, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11836, #11967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724, #11734, #11780, #11807, #11906 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11725, #11828, #11845, #11888, #12006, #12007, #12008 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #12059, #12113 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12087 `K <- (Ca<=3, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11729, #11839 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11739, #11887, #12049, #12089, #12114, #12141 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11742, #11745, #11749, #11750, #11774, #11815, #11816, #11824, #11834, #12027, #12028, #12045, #12053, #12054, #12072, #12115 | condizione ridondante × 16 |
| RHS=K, soglia 1.4 | #11743 `K <- (Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #11746, #11747, #12149, #12150 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11744, #11766, #11892, #12082, #12152, #12153 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12099, #12122, #12154, #12155 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #12078 `K <- (Al<=0.7, Mg<=0.7, Si<=1.2, Type<=3) [RHS<=1.4]` | #11752, #12080 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11767, #11855, #11940, #11944, #11951, #12081, #12158, #12159 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12151 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12024 `K <- (Ca<=3, Na<=0.1, Si<=1, Type<=3) [RHS<=1.4]` | #11771, #12031, #12121 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11775 `K <- (Ba<=1, Ca<=2, ID<=15, Si<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #11803, #11804, #12034 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11929 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11890 `K <- (Al<=1.1, Fe<=0, ID<=2, Si<=1.5) [RHS<=1.4]` | #11778, #11806, #11850, #11851, #11903, #11930, #11931 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11779, #11805, #11847, #11848, #11868, #11932, #11979, #12030 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12183 `K <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.4]` | #11781, #11796, #12124 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11783, #11902, #11933, #11934, #11935, #11962 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #12181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11856, #11879, #11912, #11978, #12036, #12083, #12170 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11840 `K <- (Ca<=2, ID<=11, Na<=0.9, Si<=1.5) [RHS<=1.4]` | #11792, #12033, #12035 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11869 `K <- (Al<=0.8, Ba<=1, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #12123 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #12073, #12129, #12130 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11987 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11871 `K <- (Al<=0.7, ID<=3, Mg<=1.5) [RHS<=1.4]` | #11800, #12000 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11872 `K <- (Al<=0.4, ID<=4, Mg<=1.4) [RHS<=1.4]` | #11801, #11873, #12001, #12002, #12132 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11808, #11959, #11998, #12032 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11810, #11860, #11882, #11911, #12126 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11814 `K <- (Al<=0.5, Ca<=2, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11832, #11833, #11893, #11946, #11947, #12077, #12167 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12091 `K <- (Al<=0.4, Ca<=2, Mg<=1.4, Na<=0.9) [RHS<=1.4]` | #11819, #11822, #11886, #11941, #12060, #12079 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11896 `K <- (Al<=0.5, Ca<=2, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11821, #11894 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11846 `K <- (Ca<=2, ID<=15, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11881, #12005, #12085 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11885, #11974, #11976, #12075 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11889, #12009 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11908 `K <- (Al<=0.6, Ca<=2, ID<=7, Na<=0.6) [RHS<=1.4]` | #11880 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #11895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11909 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=1.4) [RHS<=1.4]` | #12125, #12133 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146, #12165 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11914 `K <- (Al<=0.4, Ca<=2, ID<=15, Si<=1.5) [RHS<=1.4]` | #11937 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11919 `K <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #12022, #12088, #12135 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #12069, #12144 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11942 `K <- (Al<=0.6, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11949, #11953 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12014 `K <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.4]` | #11950, #11957, #12013 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12026, #12050 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #12157 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12051 `K <- (Ca<=6, Mg<=0.7, Na<=1.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #12052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12057 `K <- (Al<=0.8, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=1.4]` | #12063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12070 `K <- (Al<=1, Mg<=0.4, Na<=0, Type<=5) [RHS<=1.4]` | #12100, #12162 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12071 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #12094, #12105, #12163, #12164 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12191 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12196, #12197, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12209 `K <- (Al<=0.8, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12235, #12245, #12248 | sbilanciata × 3 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12224, #12246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12216 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #12212, #12217 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12221 `K <- (Al<=0.5, Mg<=1.2, Si<=0) [RHS<=1.2]` | #12223, #12244 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12261, #12266 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12239 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3) [RHS<=1.2]` | #12227 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12228 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1.3) [RHS<=1.2]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12243, #12264, #12270 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12257, #12273 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12254 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12267 `K <- (Ba<=1, Mg<=0.4, Si<=0, Type<=5) [RHS<=1.2]` | #12274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12375, #12384, #12385, #12414, #12415, #12416 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12282, #12290, #12299, #12300, #12307, #12331, #12334, #12335, #12358, #12361, #12369, #12392, #12395 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12291, #12317, #12319, #12326, #12421, #12447, #12452 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12314, #12450 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379, #12387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12328, #12330, #12426, #12437 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12294 `K <- (Ba<=1, Mg<=0.4, Na<=0.4, Si<=0, Type<=5) [RHS<=1.1]` | #12296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12305 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.1]` | #12301, #12306, #12374, #12393, #12410 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12368, #12391, #12394, #12397 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12406 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12441 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12320 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=1.1]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12323 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12324, #12440 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12333, #12432, #12434 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12337, #12367, #12377 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12407 `K <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12342, #12343, #12408, #12409 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12360 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12455 `K <- (Al<=0, Na<=0.1) [RHS<=1.1]` | #12371 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12376 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6) [RHS<=1.1]` | #12398, #12417 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12522, #12559, #12608, #12609, #12639, #12640, #12650, #12682, #12689, #12698, #12699 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12457, #12469, #12470, #12476, #12485, #12513, #12554, #12614, #12615, #12673 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 1 | #12599 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12589, #12605, #12683 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12459, #12460, #12507, #12508, #12535, #12538, #12539, #12619, #12620, #12623, #12625, #12688 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12461, #12500, #12501, #12587, #12588, #12598, #12600, #12632, #12635 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12643, #12701 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12612, #12657 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12551, #12552, #12553, #12563, #12616 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12472, #12509, #12548 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12475 `K <- (Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=1]` | #12505, #12664, #12665, #12713 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12694, #12720 | condizione ridondante × 14 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12483 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12484, #12516, #12537, #12555, #12671, #12675, #12696 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12486, #12562, #12679 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12489 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12542, #12669 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12493, #12545, #12547, #12597, #12633, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12517 `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.6) [RHS<=1]` | #12532 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12519 `K <- (Ba<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12646, #12676 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12521, #12607, #12681 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12526, #12540, #12586, #12624, #12687 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12528 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12697 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12565 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12706 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=13) [RHS<=1]` | #12560 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12561 `K <- (Ba<=1, Ca<=1, ID<=13, Na<=1.5, Type<=0) [RHS<=1]` | #12641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12572 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12564, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12648, #12649, #12680 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12603 `K <- (Ba<=0, Ca<=5, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=1]` | #12592, #12593, #12606 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12677 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=1.1, Si<=1.5) [RHS<=1]` | #12610, #12642, #12644, #12647 | sbilanciata × 4 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12668 `K <- (Al<=0.3, Ca<=1, Si<=1.5, Type<=4) [RHS<=1]` | #12691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12705 `K <- (Ca<=0, Si<=1.5, Type<=2) [RHS<=1]` | #12693 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12703, #12716 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12723 `K <- (Ca<=0, ID<=13, Na<=1.5) [RHS<=1]` | #12708 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12964, #12965, #12970 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #13001 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #12727, #12743, #12749 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12755, #12759, #12772, #12801, #12802, #12804, #12809, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12905, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #13002, #13014, #13015, #13016 | condizione ridondante × 29 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12729, #12778, #12899, #12917, #12918, #12919, #12933, #12975 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12731, #12780, #12800, #12816, #12818, #12819, #12821, #12871, #12881, #12897, #12916, #12931, #12974 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12873 `K <- (Al<=1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12867, #12870, #12872, #12874 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12923 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=15, Na<=1) [RHS<=0.9]` | #12737, #12741, #12786, #12889, #12922, #12925, #12926, #12971 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12941, #12942 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12776, #12794, #12826, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12740 `K <- (Ca<=0, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=0.9]` | #12770, #12771, #12852 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12908 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #12748, #12751, #12842, #12904, #12949, #12994 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12752 `K <- (Ba<=2, Ca<=1, Na<=0.8, Type<=1) [RHS<=0.9]` | #12750, #12760, #12762, #12903 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12912, #13008 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12763 `K <- (Al<=0.5, Ca<=0, Si<=1.3) [RHS<=0.9]` | #12756, #12758, #12785, #12833, #12863, #12864, #12902, #12907, #12920, #12938, #12953, #12954, #13018, #13019 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12810, #12836, #12849, #12977, #12992, #12995, #12996 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13012 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=0.9]` | #12761, #12987, #12989, #13013 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12869 `K <- (Al<=1.2, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.9]` | #12764, #12779 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #13009 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12775 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12784, #12811 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12787, #12789, #12790, #12853, #12854 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12924 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.8) [RHS<=0.9]` | #12792, #12846, #12847, #12850, #12851, #12890, #12921, #12969 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12797, #12799, #12827, #12829, #12830, #12831, #12832, #13017 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12898, #12901, #12956, #12979, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12961 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #12807, #12808, #12838, #12839, #12840, #12951, #12962, #12997 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12812 `K <- (Al<=1.5, Ba<=0, Ca<=1, Na<=0.6, Si<=1.4) [RHS<=0.9]` | #12900, #12936, #12976 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12932 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12822, #12895, #12935, #12937 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12825, #12911 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12955 `K <- (Al<=1.2, Ca<=1, Si<=0.5, Type<=1) [RHS<=0.9]` | #12841, #12944 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #13004 `K <- (Ca<=0, Si<=1.5, Type<=0) [RHS<=0.9]` | #12857 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12883, #12986, #13000 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12868, #12892, #12943 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12957 `K <- (Al<=0.4, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12884, #12885, #12910 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12982 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #12983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13007 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13147, #13452, #13453, #13484, #13485, #13495 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13252, #13253, #13258, #13259, #13338, #13426 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13144 `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.3) [RHS<=0.8]` | #13026, #13027, #13050, #13051, #13052, #13086, #13260 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13029 `K <- (Ba<=0, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13028, #13053, #13056, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13423, #13424, #13493, #13494, #13524, #13525 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13545 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13157, #13243, #13247, #13257, #13290, #13337, #13425, #13437, #13483 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13185 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13091 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13070, #13073, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13361 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.8]` | #13041 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13328, #13355, #13469, #13508 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13216, #13275, #13312, #13367, #13370, #13458 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13187 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #13045, #13186, #13190, #13192, #13212, #13307, #13317, #13371, #13400, #13401, #13406 | sbilanciata × 9; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13047, #13064, #13150, #13289, #13336, #13433, #13434, #13451 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13446 `K <- (Al<=1, Ca<=0, ID<=3) [RHS<=0.8]` | #13058, #13265, #13447, #13454, #13521, #13547, #13551, #13580 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #13443 `K <- (Al<=0.5, Ca<=0, ID<=11) [RHS<=0.8]` | #13059, #13520, #13540, #13549 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13346, #13527 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13062, #13227, #13345 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13063, #13143, #13182, #13226, #13532 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13065 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13335, #13559 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13475 `K <- (Al<=0.1, Ca<=1, Si<=1.3, Type<=4) [RHS<=0.8]` | #13071, #13078, #13234, #13293, #13294, #13376, #13505 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13214 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.8]` | #13072, #13301, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13365, #13465 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13075, #13188, #13409 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13211 `K <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=0.8]` | #13076, #13134, #13222 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13510 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13305, #13309, #13353, #13354, #13368, #13369, #13385, #13386, #13420 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13413 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=1.5) [RHS<=0.8]` | #13093, #13340, #13574 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13168, #13174, #13318, #13408, #13561, #13568 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13098 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #13473 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13391 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13099, #13102, #13512 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13204, #13209, #13217, #13303, #13304, #13382 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13105 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #13544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13412 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13112, #13154 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13306 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #13114, #13116, #13297, #13311, #13496 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13117, #13118, #13125, #13127, #13140, #13141, #13351 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13560 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13120 `K <- (Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.4, Type<=1) [RHS<=0.8]` | #13131, #13132, #13219, #13221, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13347 `K <- (Ba<=0, Ca<=2, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13220, #13310, #13384, #13421, #13460, #13461 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13129, #13405 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13137 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=0.2, Type<=0) [RHS<=0.8]` | #13135, #13194, #13348 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13136, #13195 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13341, #13343 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13163, #13285, #13582, #13583 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13438 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13165, #13325, #13374, #13377, #13417, #13503 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13327 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=1.3) [RHS<=0.8]` | #13166, #13330, #13468 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13172 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13450 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13178, #13440, #13492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13427 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13179, #13180, #13245, #13251, #13334, #13344, #13435, #13439, #13487, #13491 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13197 `K <- (Ca<=0, ID<=13, Si<=1) [RHS<=0.8]` | #13198, #13278, #13279, #13284 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13203, #13302, #13321, #13322, #13360, #13366, #13419, #13463 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13207 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13350, #13457 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13372 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13379 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13218, #13375, #13378 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13240 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13223, #13472 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13553 `K <- (Al<=0.5, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13228, #13229, #13270 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13233, #13235, #13292, #13507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13428 `K <- (Ba<=0, Ca<=2, ID<=13, Mg<=1.5, Na<=1) [RHS<=0.8]` | #13244, #13246, #13250 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13552 `K <- (Al<=0.4, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.8]` | #13269, #13286, #13429, #13550 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13296, #13357 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13381 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13464, #13504 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13513, #13514, #13569 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13422, #13467, #13537, #13570 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13511, #13515, #13564, #13565 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13482 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13431 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=1.1) [RHS<=0.8]` | #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13474 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13567 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13534 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13563 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13566 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13584, #13642, #13643, #13644, #13645, #13646, #13759, #13760, #13780, #13811, #13844, #13864, #13865, #13873, #13940, #13941, #13942, #13962, #14002, #14024, #14043, #14047, #14048, #14147, #14150, #14152, #14154, #14222, #14223, #14224, #14225, #14227, #14228, #14251, #14267, #14300, #14305, #14306, #14307, #14308, #14309, #14327 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13586, #13685, #14003, #14004, #14198 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13681, #13682, #13684, #13740, #13968, #14005, #14076, #14086, #14089, #14119, #14279, #14281 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13748, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13591 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=13, Si<=0.4) [RHS<=0.7]` | #13593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #14221 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13596, #13601, #13602, #13603, #13604, #13635, #13638, #13640, #13821, #13824, #13828, #13829, #13899, #13920, #13922, #13991, #14030 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #14202 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891, #14127, #14132 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13608, #14133 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13703, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13610, #13624, #13700, #14232 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13725 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.5, Si<=0.5) [RHS<=0.7]` | #13611, #14269 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13612, #13667, #13737, #13989, #14041, #14243, #14270 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13752 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=1.1, Type<=4) [RHS<=0.7]` | #13613, #13615, #13618, #13728, #14157, #14208, #14209, #14210, #14240, #14245 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13727, #13729, #13770, #13772, #13939, #14112 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #13619, #13837, #13909, #13910, #14036, #14140, #14159, #14163, #14164, #14167, #14176, #14183, #14205 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13782, #14025, #14153, #14298 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13622, #13629, #13631, #13786, #13789, #13790, #13887, #13889, #14007 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13654, #13678, #13785, #14186, #14249, #14299 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13627, #13982, #13983 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13830 `K <- (Al<=0.3, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.7]` | #13626, #13800, #13801, #13893, #13984, #13985, #13986 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13895, #13978, #13995, #14080, #14192 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13894 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13630, #13797, #13798, #13799, #14006 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #13981, #14260 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #14258, #14303 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647, #14044, #14242 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13648, #14121, #14231 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14049 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #13649, #13788, #13816, #13953, #14027, #14123, #14187, #14317 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13650, #13651, #13854, #13902, #13903, #13945, #13951, #14050, #14110, #14124, #14126, #14151, #14230, #14255 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13657 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.5, Type<=1) [RHS<=0.7]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13955, #13961, #14102, #14292, #14293 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13966 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13936, #14066, #14096, #14271, #14273 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #13987, #14011, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14038 `K <- (Ba<=0, Mg<=1.3, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #13666, #14039, #14241 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14040, #14237, #14268 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13669 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #14037, #14238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13976 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13674, #13820, #14259, #14297 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14098 `K <- (Al<=0.8, Ba<=0, ID<=3, Type<=0) [RHS<=0.7]` | #13676, #13980 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14082, #14084, #14148, #14193 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13979 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747, #13967, #14280 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13691 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14302 `K <- (Ca<=1, ID<=6, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13692, #13718, #13898, #13921 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #13694, #13696, #14145 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14146 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=13, Type<=0) [RHS<=0.7]` | #13695, #14253 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14094, #14109 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13766, #13896 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14059 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #13731, #13875, #14283 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #13732, #14114, #14166, #14236, #14284 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #14069, #14113, #14158, #14169 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #13919 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13738, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13749, #13753, #13998, #14168 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13755 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=0.7]` | #13975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13848 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.7]` | #13764, #13765, #13767, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #14042, #14101, #14294, #14295 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13774 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13773, #13912, #14099 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14026 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13781, #13806, #13817, #14318 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13783 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=1.5, Na<=0.9) [RHS<=0.7]` | #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13787, #14229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13793, #13795, #13888, #14078 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13796 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #14195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802, #13825 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13809, #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13822 `K <- (Al<=0, Ca<=1, ID<=13, Si<=1.5) [RHS<=0.7]` | #14262 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #13925, #14009, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14061, #14116 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13884, #13938, #14278, #14314 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13858, #13862, #13916, #14285 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13839, #13886, #13994, #14139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14185 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.3, Na<=1.1) [RHS<=0.7]` | #13855, #13973, #14149 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13857, #13859, #13906, #13908, #14137, #14160, #14206 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13934, #14138 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14028, #14063, #14064, #14104, #14282, #14287, #14296 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13876 `K <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13949 `K <- (Ba<=0, ID<=5, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.7]` | #13900, #13901, #13950, #14077 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14170 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #13904, #14161, #14171, #14179, #14211, #14213 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14177 `K <- (Al<=1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13905, #13907, #14155, #14165 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14019 `K <- (Ca<=1, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13932, #13960, #14015, #14023, #14118, #14275 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13933 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14022, #14276 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13956, #13957 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13958, #13959, #14017 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14045, #14247 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13997, #14046, #14272 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14018, #14021, #14062, #14274, #14313 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14053 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #14035, #14162, #14173, #14180, #14212, #14214, #14244, #14248 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14188 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.3, Na<=0.8) [RHS<=0.7]` | #14079, #14189, #14256 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #14143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #14130 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14172, #14181, #14204, #14207, #14215 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14174 `K <- (Al<=1.5, Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #14203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14200 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #14201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14254 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.6) [RHS<=0.7]` | #14261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14955, #14956, #15193 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14485, #14981, #14988, #15165, #15207 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #14614, #15369 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14631, #14782, #15337, #15344 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14501, #14625, #14726, #14796, #14976, #15156 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14633, #14701, #14727, #15076, #15339 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357, #15359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14860 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14916 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #14345, #14374, #14450, #14620, #14692, #15034, #15208, #15256 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #15209, #15211 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14347 `K <- (Al<=1, Ca<=1, Mg<=0.1, Na<=1.5, Type<=0) [RHS<=0.6]` | #14509, #14515, #15210 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15103 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #14348, #14423, #14424, #14428, #14431, #14432, #14435, #14524, #14525, #14526, #14557, #14559, #14580, #14756, #14799, #14859, #14863, #14919, #14920, #15048, #15049, #15054, #15055, #15112, #15114, #15115, #15127, #15132, #15138, #15230, #15231, #15254, #15258, #15270, #15271, #15273, #15277, #15279, #15379, #15380, #15382 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14844, #14854, #14867, #15174 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14710 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #14351 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14353 `K <- (Al<=0.5, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14369, #14641 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14354, #14655, #15124 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14877 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14646 `K <- (Al<=0.2, Ca<=2, ID<=12, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14357, #14480, #14648, #15123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14414, #14481, #14482, #14599, #14647, #14653 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14359 `K <- (Al<=0.7, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14836, #15002, #15003 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14868 `K <- (Al<=0.8, ID<=8, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14361, #14650 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15000 `K <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14362, #14831 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #15005 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14644 `K <- (Al<=0.4, Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14366 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14838, #14840 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15102 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #14371, #14417, #14451, #14560, #14772, #15053, #15145, #15146, #15257 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14373, #14454, #14458, #14624, #14695, #14777, #15033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14375 `K <- (Al<=1.4, Ba<=0, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14466, #14691, #14894, #14931, #15035, #15200 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14377 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14465, #14898 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14379 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14389, #15030, #15108 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14401, #14402, #14814, #14827 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14412, #14826, #15175 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14464, #14523, #14581, #15107 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14392, #14463, #14521, #15224 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14386, #14842 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14532, #14712, #15082, #15098, #15252 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14819 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14390, #14396, #14411, #14413, #14817, #15047 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15278 `K <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14393 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #14816, #15009, #15010, #15012, #15225 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14818 `K <- (Ba<=0, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #14395, #14416, #14579 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14397, #14398, #15228 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14399 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14825, #15016, #15017, #15018 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14400 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14822, #14823, #15019, #15023, #15117, #15169, #15178 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15021 `K <- (Al<=1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #14404, #14405, #14406, #15044, #15045, #15046 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14410 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14407, #14408, #14409 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14469 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #14415, #14771 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #14717, #14719, #15086, #15133, #15137 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15091 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14425, #15244, #15272 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14427 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.5) [RHS<=0.6]` | #14426, #14429, #14675, #14766, #15232, #15245 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14436, #14671, #14682 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14676 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=1.5) [RHS<=0.6]` | #14433, #14680, #14885, #15377 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14437, #14582, #14585, #14918, #15011, #15267 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #15084 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14446, #14468, #14820, #14835, #15008, #15105, #15109, #15126, #15167, #15365 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15081 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447, #14888, #15367 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14478 `K <- (Al<=1.4, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #14448, #14594, #15177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15342 `K <- (Al<=0, Mg<=1.3, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #14452, #14455, #15323 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14462 `K <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=0.6]` | #14459, #15164 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14461 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #14536, #14565, #14790, #14922, #15199 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14522, #14812, #14821, #15024, #15106, #15229 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14593 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #14473, #15025, #15368 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14608 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #14476, #14577, #14649, #14864, #14879 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14846 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14537, #14725, #14797, #15077, #15281, #15290, #15358 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #14518, #14520, #14621, #14627, #14732, #15143, #15149, #15233, #15236, #15237, #15241, #15346 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14489, #14519, #15058 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14490, #15328 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14913 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #14491, #14492, #14494, #14504, #14568, #14914, #15059, #15150, #15151, #15153, #15154, #15223, #15239, #15264, #15265, #15289, #15330 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #15329 `K <- (Ca<=2, Na<=0.3, Si<=0) [RHS<=0.6]` | #14493, #14555, #15144 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14498, #14517, #15212, #15213, #15307, #15310 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14626 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14729, #14787, #15155, #15320 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14503, #14906, #14970, #15338, #15340 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14746, #14749, #14781, #15222 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14508, #14810, #15296, #15297, #15305, #15306 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14743, #14755, #15301, #15325, #15326 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14512 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #14516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14514 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14513, #15221 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #15061, #15062, #15071 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14538, #15083, #15181, #15183, #15191 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14539, #14558, #14714, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15051 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #14543, #14567, #14793, #14795, #14892, #14905, #15099 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14563 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #14544, #15283, #15350 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14545 `K <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #15216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15235 `K <- (Al<=0.8, Mg<=0.2, Si<=0, Type<=5) [RHS<=0.6]` | #14547, #15285, #15345 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #15316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14607, #14736, #14943, #14947, #14950, #14951, #14983, #14984, #14986, #15038, #15039, #15101, #15189 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14661, #14663, #15217 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14798 `K <- (Ba<=1, Na<=0, Si<=0.4, Type<=3) [RHS<=0.6]` | #14554 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14779 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #15351 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14574, #14872, #14883, #15371, #15374 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14832, #14833 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15131 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #14578, #14849, #14861, #14862, #14865, #14917, #15095, #15113, #15226, #15269 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14596 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.2, Na<=0.9, Si<=1.5) [RHS<=0.6]` | #14598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14767 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14600, #14758, #14769, #14993 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14601 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #14707, #15160, #15161, #15378, #15385 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14604, #14606, #14929, #14933, #14937, #15090 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #15088 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Si<=1, Type<=3) [RHS<=0.6]` | #14605, #14735, #14737, #14738, #14934, #14939, #14971, #14972, #15040, #15184, #15185, #15187 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14617 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #14741, #14742, #14932, #15078, #15093, #15188, #15299 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15041 `K <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14623, #15331 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14968, #15204, #15322 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14638, #14764, #14995, #15246, #15291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14997, #15292 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14640, #14670, #14996, #15001 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14643 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #15031, #15125 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15060 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14658 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14667 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #15206, #15248 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14672 `K <- (Ca<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=0.6]` | #14678, #14884, #15373 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14686 `K <- (Ca<=2, ID<=1, Na<=0.8, Si<=0.2) [RHS<=0.6]` | #15376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15173 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14874, #15006, #15176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15014 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14689, #14828, #15121 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14700, #14780, #14959, #15192, #15314 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14705 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=0.2, Si<=1.5) [RHS<=0.6]` | #15110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14720, #14941, #14949, #15089, #15259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14745, #14747, #14964, #14975, #15194, #15312 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14748, #14752, #15195, #15196 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14753 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #15197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14754, #15198, #15318 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14757 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14847, #14991, #15295 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14994 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14760, #14992 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14761, #14762, #14763, #15227, #15294 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14765, #15293 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14778, #15214, #15218 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14784, #15324 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14786, #15219 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #15308 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #15309 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #15020, #15120, #15170 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15139 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #14834, #15111 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14850 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=1.5) [RHS<=0.6]` | #15280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14927 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14891, #14928, #15094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14936, #14938, #14953, #15037 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14901 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.6]` | #15147, #15234, #15238 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15052 `K <- (Ba<=1, Mg<=0.1, Si<=0) [RHS<=0.6]` | #14902, #14907, #15240, #15284 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15352 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #14909, #15356 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14944 `K <- (Al<=1.1, Ba<=0, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=0.6]` | #14985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14946 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14948, #15186 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14957 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15315 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14963, #14967, #15319 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15028 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.8) [RHS<=0.6]` | #15116, #15119 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15057 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #15260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15072 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15202 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15180 `K <- (Ba<=0, Ca<=2, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #15287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15201 `K <- (Al<=0, Ba<=1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #15355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15261 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15300 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #15302, #15303, #15304 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #15343 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15442, #15663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15391, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15393, #15455, #15491, #15510, #15638, #15657 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15394, #15429, #15654 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15446 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #15395, #15413, #15419, #15487, #15521, #15536, #15544, #15548, #15626, #15646, #15655 | condizione ridondante × 11 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15396, #15531, #15591, #15618, #15629, #15653 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15630, #15649 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15476, #15480, #15515, #15587, #15609 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15581 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0) [RHS<=0.5]` | #15403, #15467 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15404 `K <- (Al<=0.3, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15424, #15425, #15430, #15437, #15438, #15474, #15496, #15552, #15554, #15613, #15614 | condizione ridondante × 11 |
| RHS=K, soglia 0.5 | #15407 `K <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0, Si<=1) [RHS<=0.5]` | #15431, #15471, #15553, #15560 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15458 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #15408, #15410, #15411, #15436, #15439, #15440, #15470, #15472, #15473, #15492, #15504, #15505, #15512, #15513, #15525, #15527, #15576, #15592, #15593, #15594, #15596, #15643, #15644, #15645, #15668, #15669 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #15667 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.5]` | #15409, #15511, #15524 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15488 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15414, #15415, #15441, #15443, #15489, #15497, #15520, #15537, #15538, #15621, #15647, #15648 | sbilanciata × 8; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15416 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15448, #15462, #15465, #15570 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15428 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15433 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15434, #15495, #15611, #15612 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15453 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #15499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15454, #15615, #15624 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15464 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #15605, #15633 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15478 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #15580, #15588 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15556, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15656 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15522, #15528, #15599, #15600 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15578 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15606 `K <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15875 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15706, #15754, #15774 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15672 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #15794, #15867, #15871 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15673 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #15697, #15739, #15759, #15773, #15836, #15837, #15839, #15853, #15883 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15675 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #15681, #15724, #15768, #15791, #15826 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15691, #15699, #15701, #15725, #15736, #15757, #15766, #15806, #15809, #15810, #15811, #15822 | condizione ridondante × 12 |
| RHS=K, soglia 0.4 | #15680 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.5, Si<=0.2) [RHS<=0.4]` | #15782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15685 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15702 `K <- (Al<=0.7, Ba<=0, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.4]` | #15690 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15721 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15770 `K <- (Al<=0.1, Ca<=1, ID<=14, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #15722, #15723, #15824 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15735, #15876, #15879 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15737 `K <- (Al<=0.1, Ba<=0, ID<=14, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #15805, #15820, #15821 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15789, #15848 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15797 `K <- (Al<=0.1, Ca<=1, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15887 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #15925, #15926, #15940, #15946, #15955, #15956, #15960, #15961, #16004, #16017, #16034, #16037 | condizione ridondante × 12 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15921, #15947 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #16022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15895, #15929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15897 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #15898, #15916, #15932, #16008 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15900 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15918, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15901 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #15930, #15953, #15971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15902 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15909 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15948 `K <- (Al<=0, Ba<=0, ID<=4, Mg<=0) [RHS<=0.3]` | #15905 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #16009, #16016, #16032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16039 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #16047, #16048, #16061, #16062, #16065, #16066, #16143, #16144, #16148, #16149, #16150, #16152, #16178, #16180, #16181, #16256, #16257, #16264, #16270, #16278 | condizione ridondante × 20 |
| RHS=K, soglia 0.2 | #16042 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #16043, #16059, #16063, #16064, #16074, #16076, #16077, #16097, #16104, #16108, #16110, #16116, #16124, #16134, #16147, #16153, #16164, #16177, #16183, #16192, #16197, #16200, #16208, #16239, #16246, #16247, #16262, #16276, #16291 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16049 `K <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #16098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16051 `K <- (Al<=0.3, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #16252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16052 `K <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16237, #16238, #16245, #16259, #16272 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16058, #16096, #16122 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #16060 `K <- (Al<=0.6, ID<=8, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #16119 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #16075 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16109, #16151 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16102 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16078, #16082, #16084, #16115, #16138, #16139, #16142, #16163, #16242 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16100 `K <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16079, #16105, #16137 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16123 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.2]` | #16113 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #16230 `K <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.2]` | #16254 | condizione ridondante × 1 |
| RHS=K, soglia 0.1 | #16320 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #16298, #16321, #16322, #16337, #16352, #16356, #16357, #16394, #16399, #16409, #16415, #16417 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #16319 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #16355, #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #16416 `K <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.1]` | #16418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #16423 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #16454, #16458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #16473 `K <- (Al<=0.2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0]` | #16434 | condizione ridondante × 1 |
| RHS=K, soglia 0 | #16447 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #16471, #16472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #16483 `Ca <- (Ba<=15) [RHS<=11]` | #16479, #16481, #16482, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16501 `Ca <- (Ba<=0, Si<=1.5) [RHS<=9]` | #16493 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16494, #16503, #16507 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16497 `Ca <- (Mg<=1.5, Si<=1.5) [RHS<=9]` | #16496, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16512, #16513, #16515, #16535, #16536 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16519 `Ca <- (Al<=1.5, Si<=1.5, Type<=4) [RHS<=8]` | #16524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16530 `Ca <- (Na<=1.5, Type<=2) [RHS<=8]` | #16520, #16526 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16521, #16527 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16558, #16559 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16585, #16610, #16627 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16561, #16602, #16611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16584, #16586, #16600, #16608, #16614, #16628 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16579, #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #16577 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16573, #16574 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16557 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #16551, #16554 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578, #16603 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16580 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #16581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16612 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16594, #16597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16617 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16632 `Ca <- (Al<=0.7, Na<=1.5, Si<=0.5) [RHS<=6]` | #16633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16638, #16670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16766, #16793 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16678, #16716, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16653, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16780, #16782, #16788 | condizione ridondante × 14 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16655, #16680, #16698, #16758 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16657 `Ca <- (Al<=0.7, K<=1.3, Na<=1.2, Si<=1.5) [RHS<=6]` | #16659, #16661, #16723 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16660 `Ca <- (Al<=1, K<=0.6, Na<=1.5, Si<=0.6) [RHS<=6]` | #16665, #16666 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662, #16694, #16761, #16776 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16663 `Ca <- (Al<=0.8, K<=0.5, Na<=1.2, Si<=1.5) [RHS<=6]` | #16764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16778 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16674, #16754 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16729 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16790 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16757 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16711 `Ca <- (Al<=1, ID<=14, K<=1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16709, #16712, #16786 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16737 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16763 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16739, #16741 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16767 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #16768, #16799, #16800 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16785 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #16791 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16787 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #16794 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16803 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16815 `Ca <- (Al<=0.5, ID<=13, Na<=0) [RHS<=5]` | #17114, #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119, #17193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17059 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #16825, #16863, #17045, #17147, #17184 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17006 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #16826, #16827, #16933, #17007, #17020 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #16943, #17076 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16992 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #16830, #16831, #16853, #16917, #16932, #17019 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16871, #16872, #16883, #16884, #16907, #16908, #16910, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17075, #17094, #17098, #17107, #17198, #17199 | condizione ridondante × 24 |
| RHS=Ca, soglia 5 | #17196 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Type<=3) [RHS<=5]` | #16837, #17096, #17097 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16955 `Ca <- (Al<=0.7, K<=1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16838, #16911, #16926, #17175, #17197 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16901, #16905, #17092, #17143, #17160, #17168 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16870, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17031, #17154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997, #17125 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16846 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #16847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16851, #16852 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17131 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16974 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17118, #17127 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16866 `Ca <- (Al<=0.2, Si<=0, Type<=1) [RHS<=5]` | #16893, #16918, #16922, #17003, #17046 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869, #17109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16973 `Ca <- (Al<=0.4, ID<=15, Na<=0.9, Si<=1.5, Type<=1) [RHS<=5]` | #16873, #16978 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #16877, #16976, #16977 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17100 `Ca <- (ID<=15, K<=0.2, Mg<=1.5) [RHS<=5]` | #16878 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16887 `Ca <- (Al<=0.4, K<=0.5, Na<=1.1, Si<=0.7, Type<=0) [RHS<=5]` | #16890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17051 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #16888, #17050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #16971, #17049, #17052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17088, #17171, #17173 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #17156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17123 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #16914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16929, #17033, #17141, #17142 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16930 `Ca <- (K<=1.3, Na<=0.1, Si<=0.7) [RHS<=5]` | #16994, #17078 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17037, #17038 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17023, #17032 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #17022, #17029 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17035, #17036, #17039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16946 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #17104 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16950 `Ca <- (Al<=0.4, ID<=2) [RHS<=5]` | #17062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17093 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17105, #17144, #17146, #17163, #17169, #17176 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16969 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #16970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16980 `Ca <- (Al<=0.3, ID<=14, Na<=0.6, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16981, #17132 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17086 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #16988 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17004 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #17065, #17081 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #17172 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #17136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #17134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #17133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #17135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17030 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17085 `Ca <- (Al<=0.8, ID<=15, Si<=0) [RHS<=5]` | #17174 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17117 `Ca <- (ID<=15, K<=0.1, Na<=0.7) [RHS<=5]` | #17129 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17409, #17628 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17442 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0) [RHS<=4]` | #17206, #17220 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17370 `Ca <- (K<=1.2, Na<=0.7, Si<=0) [RHS<=4]` | #17208, #17533 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17364, #17365, #17431, #17499, #17535, #17607 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17211 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #17594 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17212 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #17366, #17432, #17536 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17512, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17422, #17471, #17548 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17477 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.2) [RHS<=4]` | #17221, #17287, #17516 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17676 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #17223 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224, #17515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17225, #17314, #17514, #17597, #17674 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17226 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Na<=1.5, Si<=0.3) [RHS<=4]` | #17237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17227 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.4, Si<=0.5) [RHS<=4]` | #17228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17520, #17626 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17371, #17475, #17478, #17480, #17486, #17534, #17591 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17267, #17268, #17397, #17398, #17399, #17400 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17502, #17504 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17245 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #17393 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17335 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | #17246, #17447, #17461, #17666 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17456 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17248, #17276, #17280, #17283, #17321, #17326, #17338, #17339, #17443, #17444, #17450, #17451, #17469, #17501, #17530, #17564, #17637, #17669, #17671, #17672 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17250, #17532 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17251 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #17595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17543, #17555, #17563, #17654 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17387, #17388, #17416, #17562, #17603, #17644, #17653 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17425, #17472 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17621 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #17257, #17424 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17260, #17396, #17503, #17632 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17262, #17263, #17265, #17266 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17269 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17270, #17272, #17401, #17402 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17336 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.5, Type<=4) [RHS<=4]` | #17273, #17275, #17448, #17449, #17457, #17460, #17528, #17558, #17667 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17278, #17445, #17459, #17464, #17467, #17468, #17529, #17531 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17286, #17299, #17485 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17491 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305, #17306 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17488, #17495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17498, #17500 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315, #17675 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17427, #17602, #17620 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17617 `Ca <- (Mg<=1.2, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #17323, #17327, #17328, #17559, #17565, #17619, #17649, #17652 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17598 `Ca <- (Al<=1.2, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=4]` | #17325, #17545 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17330 `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17446, #17611, #17615, #17636 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17337 `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | #17358, #17360, #17362, #17668 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17462 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17361, #17553, #17641, #17646, #17670 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17544 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.3, Type<=2) [RHS<=4]` | #17342, #17510, #17556, #17561 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17643, #17647 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17379 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1.3) [RHS<=4]` | #17375, #17546 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17376 `Ca <- (Ba<=1, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17382 `Ca <- (Al<=0.4, K<=1.5, Mg<=1.5, Na<=0.9) [RHS<=4]` | #17380, #17384, #17605, #17642, #17655 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17665 `Ca <- (ID<=15, Na<=1, Si<=0) [RHS<=4]` | #17410, #17413, #17538, #17541 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17542 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #17412 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17623 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17622, #17639 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17429, #17435, #17519 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17527 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17574 `Ca <- (ID<=15, K<=0, Na<=0.7) [RHS<=4]` | #17506 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17539 `Ca <- (Al<=0, ID<=10, Si<=1.5) [RHS<=4]` | #17540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17587 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17580, #17581 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17585 `Ca <- (ID<=15, K<=0.4, Na<=1, Si<=0.3) [RHS<=4]` | #17582, #17584 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17680, #17999, #18000, #18724, #19011, #19014 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #18579, #18969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17679 `Ca <- (Al<=0, ID<=10, Na<=0.9) [RHS<=3]` | #17778, #18397, #18639 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17681, #17847, #18381, #18632, #19015, #19016 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19009 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1) [RHS<=3]` | #17682, #18630, #19069, #19070 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17965 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18492 `Ca <- (ID<=13, K<=0.9, Mg<=1, Na<=1.3) [RHS<=3]` | #17684, #18286, #18293, #18299, #18301, #18304, #18473, #18493, #18496, #18707, #18712, #18715, #18716, #18718 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17685, #17773, #17975, #17992, #18292, #18503, #18705, #18706, #18711, #18758 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17981 `Ca <- (Al<=0.8, ID<=15, Mg<=0.3, Na<=1.3) [RHS<=3]` | #17686, #18300, #18303, #18713 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18753 `Ca <- (ID<=1, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17687, #17963, #18490 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17688 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #18339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17689 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #17696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18316 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17690, #17781, #18029, #18213, #18241, #18242, #18329, #19042 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17691, #18334, #18338, #18773 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17692, #17693, #17782, #17788, #18012, #18028, #18244, #18336, #18514, #18687, #18942, #18948, #19122 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18120, #18269, #18353, #18415, #18730, #18943, #18996, #19086 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #17695, #18229, #18257, #18452, #18453, #18688, #18981, #19080, #19081 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #17932, #18216, #18276, #18410, #18546, #18559, #18742, #18780 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17698, #17955, #18271, #18272, #18337, #18674, #18739, #18740, #18750, #18775, #18777, #18778, #18944, #18945, #18950, #18994, #19053, #19054 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17699 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #18210, #18793 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18406, #18417, #18567 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17705 `Ca <- (Ba<=1, ID<=5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18581, #18930 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17709 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #18722, #19107 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17712 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #17713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17913, #17917, #18138, #18150, #18180, #18222, #18249, #18252, #18255, #18835, #18978, #18982, #18985, #18993, #18998, #19074, #19089, #19090 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #17794, #18980, #18991 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #18173, #18983, #18989, #18990 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17720 `Ca <- (Al<=0, Ba<=2, Si<=0.2, Type<=2) [RHS<=3]` | #18228, #18356, #18573 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #19135 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #17723, #17993 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17729, #17732 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17730 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18669 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #17731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18664 `Ca <- (Al<=0.7, Ba<=0, ID<=15, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #18667, #18672, #19099 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18668 `Ca <- (Al<=1, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #17737 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18671 `Ca <- (Al<=0.4, Ba<=0, ID<=3, Si<=0.5) [RHS<=3]` | #17738 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18665 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.7) [RHS<=3]` | #17740 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17742, #17743 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #18849 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #17750, #17852, #17854, #17856, #18155, #18284, #18881 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364, #18382 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18422 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #17752, #18399, #18633, #18853, #18877, #19108, #19109 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17753, #17849, #17850, #17851, #17853, #18373, #18383, #18384 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18370 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17756 `Ca <- (ID<=3, Na<=0.7, Si<=0.3, Type<=0) [RHS<=3]` | #18889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17901, #18243 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #17764, #18234, #18238, #18239 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17893 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17865, #17866, #17898, #17900 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17771 `Ca <- (ID<=15, K<=0.6, Mg<=1.5, Si<=1) [RHS<=3]` | #17769, #17770 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #17983, #18291, #18709 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17775 `Ca <- (ID<=13, K<=0.6, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17774, #17994, #18957 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18512 `Ca <- (ID<=14, K<=0.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17776, #17777, #18298, #18302 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17779 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #17996, #18398, #18401, #18634 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18515 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #17783, #17787, #18521 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #19102 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17795, #17799, #17800, #17929, #17958, #18031, #18113, #18114, #18819 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17797 `Ca <- (Ba<=1, Mg<=0.7, Na<=1.2, Si<=1, Type<=2) [RHS<=3]` | #17796, #17798, #17806, #18683, #18893, #18895 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17952 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=1.4, Si<=1.5) [RHS<=3]` | #17802, #17824, #18549, #18557, #18566 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #18192, #18194, #18900, #18961 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17804 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #17810, #18901, #18928 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #18555, #18831 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17811, #17923, #17938, #18048, #18085, #18437, #18803, #18805, #18919, #19039 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17812 `Ca <- (Ba<=2, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=5) [RHS<=3]` | #17814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17813, #17815, #17816, #18137, #18250 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17820 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.3, Si<=1.4, Type<=2) [RHS<=3]` | #17819, #18428, #18438, #18924 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #17821, #18195, #18214 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17822 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #18920 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17825 `Ca <- (Al<=0.6, Ba<=2, K<=1.5, Mg<=1, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17829, #17831, #17832, #17833 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18102, #18827 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17830, #18115, #18209, #18424, #18425, #18432, #18790 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17834, #17939, #18026, #18049, #18089, #18090, #18108, #18430, #18431, #18457, #18623, #18678, #19038 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #18002, #18380 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17848 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19026 `Ca <- (Al<=0.5, ID<=9, K<=1.5, Si<=0.3) [RHS<=3]` | #17838, #18368 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17840 `Ca <- (Al<=0.4, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=3]` | #17839, #18369, #18390 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17842, #17844, #17860 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18160, #18281, #18884 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17846, #18377, #18378, #19019 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18372 `Ca <- (Al<=0.7, ID<=15, Na<=1.3, Si<=0.1, Type<=0) [RHS<=3]` | #17855, #18386, #18387 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18482 `Ca <- (ID<=14, K<=0.5, Si<=0) [RHS<=3]` | #17857, #17859, #18008, #18483, #18872, #18886, #19030, #19031 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17914 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #17858, #17998, #18003, #18721, #18971, #19007, #19022 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18236 `Ca <- (Al<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18619 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #17864 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17868, #17875, #18233 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18608 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17874 `Ca <- (Al<=0.4, K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17879, #17888, #17897, #18611 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17880, #17908, #17909 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17881, #18231, #18550, #18602, #19082 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17884 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #18655 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18610 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18166 `Ca <- (K<=1.5, Mg<=1.5, Si<=0, Type<=1) [RHS<=3]` | #17892, #18218, #18225 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17896, #18235, #18362 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18572 `Ca <- (Al<=0.1, K<=0, Na<=1.2, Si<=0.5) [RHS<=3]` | #17899 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18616 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18603, #18614 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17956, #18083, #18084, #18087, #18091, #18092, #18095, #18098, #18429 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18841, #18842, #19119, #19127 | condizione ridondante × 18; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18527 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=1.5, Si<=1) [RHS<=3]` | #17924, #17930, #17945, #17947, #18086, #18093, #18541, #18543, #18551, #18552, #18554 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17925, #18112, #18433, #18460, #18921, #18922, #18926 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17926, #18148, #18149, #18247, #18447, #18461, #18517 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17927, #17941, #18046, #18435, #18553, #18815, #19132 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18524 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.2, Si<=1.3) [RHS<=3]` | #17928, #18525, #18526, #18536, #18539, #18540, #18548, #18918 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #17934, #18100, #18442 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17935 `Ca <- (Ba<=1, K<=0.9, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #17936, #18197, #18217 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18021, #18030, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18153, #18436, #18812, #18828, #18840 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17940, #18073 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17942, #17943 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047, #18128 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17948 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.4) [RHS<=3]` | #18060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17950, #18248, #18404, #18440, #18463, #18519, #18830, #19035 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17951, #18058, #18116, #18140, #18444 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #17953, #18111, #18528, #18530, #18542, #18731, #18843 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18846 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17959, #17995, #19032, #19104 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18854, #18885 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17985 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17966, #19002 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18697, #18698, #18714, #18869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18470 `Ca <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=3]` | #17971, #17973, #18294, #18471 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17974, #18703 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17984, #18506, #18507, #18511 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17986 `Ca <- (Al<=0.9, ID<=14, Mg<=0.7, Na<=1.1) [RHS<=3]` | #17990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18295, #18502, #18704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17988 `Ca <- (Al<=1.2, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=3]` | #18509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18510 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.7) [RHS<=3]` | #17989, #18717, #18862 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17991 `Ca <- (Al<=1.4, ID<=15, Mg<=1.5, Na<=0) [RHS<=3]` | #18474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18376, #19006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #18004 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18005 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #19028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #18374 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18456, #18866 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18088, #18964 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18013 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=3]` | #19117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18771 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.3, Na<=1.4, Type<=3) [RHS<=3]` | #18014, #18024, #18206, #18958, #18963, #18968 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19075 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.2, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19133 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18019 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18018, #18096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18022 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1, Si<=1.1) [RHS<=3]` | #18027, #18035 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18023 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=3]` | #18768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18040 `Ca <- (Al<=1.3, K<=0.9, Mg<=1.1, Na<=1, Si<=0.9) [RHS<=3]` | #18032, #18044, #18064, #18183, #18187 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18033 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.9, Si<=1.5) [RHS<=3]` | #18075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18733 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=3]` | #18038, #18129, #18175, #18822, #19126 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18045 `Ca <- (Al<=0.7, K<=1, Mg<=1.5, Na<=1, Si<=0.8) [RHS<=3]` | #18041, #18071, #18097, #18101, #18621, #18625, #18627, #18693 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18130 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5, Type<=4) [RHS<=3]` | #18052, #18798 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #18057, #18118, #18124, #18125, #18182, #18829 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19130 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.5, Si<=0.5, Type<=3) [RHS<=3]` | #18059, #18074, #19128, #19131 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18061, #18110, #18144, #18411, #18426, #18427, #18556, #18820 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18443 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18068 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18439 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18407 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #18076, #18531 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18077 `Ca <- (Al<=0.8, Mg<=1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #18184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18938 `Ca <- (Al<=0.1, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=3]` | #18078, #18939, #18977, #19116, #19123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18992, #19087 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081, #18952 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #18103, #18104, #18181, #18185 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #18434 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18845 `Ca <- (K<=1.2, Mg<=1, Na<=0.1, Si<=1.4) [RHS<=3]` | #18121, #18122, #18348, #18935 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #18127, #18147, #18151, #18441, #18458, #18624, #19121 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #18143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18172 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #18135, #18136, #18142 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18836 `Ca <- (K<=1, Mg<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #18139, #18146, #18178, #18179, #18253, #18833 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18162, #18164 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158, #18873 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18875 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #18161, #18163 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18167 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=3]` | #18464 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18462, #19125 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18956 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18190, #18207, #18626 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18765 `Ca <- (Al<=0.3, K<=0.9, Mg<=1, Na<=1.5, Type<=1) [RHS<=3]` | #18191, #18772, #18800, #18965 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18212, #18784, #18795, #18796 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18196, #18905, #19046, #19064 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18198 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18201, #18791, #18904 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18799 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=1, Type<=3) [RHS<=3]` | #18199, #18774, #18906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Na<=1.3, Type<=2) [RHS<=3]` | #18903 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18202 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.3, Type<=4) [RHS<=3]` | #18534, #19049 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19047 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=0.6, Na<=1.5) [RHS<=3]` | #18203, #18685, #18908, #18966 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18204, #18331, #18354, #18967, #19045, #19048, #19051, #19062 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18205, #18315, #19043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18211 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18215 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #19044, #19065 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18267, #18594 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #18223, #18609 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18658 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18240 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #19124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18516 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #18258, #19078, #19093 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #18568 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18260 `Ca <- (K<=0, Na<=1.5, Si<=0) [RHS<=3]` | #18465, #18757 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #18488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18266, #18648 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18351 `Ca <- (Al<=1, K<=0.1, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18275, #18352, #18744 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19068 `Ca <- (Al<=0.9, ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=3]` | #18280, #18282 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18285 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18500 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=0.2) [RHS<=3]` | #18288, #18289, #18710 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18491 `Ca <- (ID<=13, K<=1.4, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18290, #18296, #18701, #18702 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18305 `Ca <- (Ba<=1, ID<=7, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=3]` | #18584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18307 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.3, Si<=1.4) [RHS<=3]` | #18308, #18309, #18585, #18592, #18764 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18311 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.1, Type<=1) [RHS<=3]` | #18728 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19101 `Ca <- (Ba<=0, ID<=12, Na<=0.8, Si<=0.2) [RHS<=3]` | #18313 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #18779, #19041 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18947, #18949, #19094 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18326, #19055, #19056, #19057 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18332 `Ca <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18333 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18767 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18342 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18340, #18341 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18345, #18745, #18748, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #18371, #18385, #18388, #18389 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18403, #18561, #18562 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18418 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #18593, #18595, #18613 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18476, #18887 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18888, #19025 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #18857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18891 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023, #19024 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18495 `Ca <- (ID<=13, K<=1.4, Mg<=1, Na<=1.1) [RHS<=3]` | #18504, #18696, #18760, #18762, #18763 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18497, #18641, #18642 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18523 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19066 `Ca <- (Al<=0.5, Ba<=2, K<=1.5, Mg<=0, Na<=0.7) [RHS<=3]` | #18532, #18533, #18801 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18537, #19050 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19077 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1, Si<=0.5) [RHS<=3]` | #18538, #18916 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18547 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #18560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19088 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=0.8) [RHS<=3]` | #18558, #19083 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18925 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18565 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #18915 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18586 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18587, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18588 `Ca <- (Al<=0.9, Ba<=0, ID<=14, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18617 `Ca <- (K<=0.1, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #18606, #18618 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18686 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.5, Si<=1, Type<=2) [RHS<=3]` | #18622 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18638 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #18874, #18878, #19071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18643 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=1.4) [RHS<=3]` | #18645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18870 `Ca <- (ID<=15, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #18647, #18883 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18652 `Ca <- (Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Type<=2) [RHS<=3]` | #18651, #18691, #18959, #18960 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18659 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=1) [RHS<=3]` | #19136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18676, #18692, #19114 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18680, #18909, #18914 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18902, #18913 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18682, #18907 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #18684, #18689, #18910, #18917 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18700 `Ca <- (Al<=0.6, ID<=15, K<=1.5, Mg<=1, Na<=1.1) [RHS<=3]` | #18708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18770 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18808 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18861 `Ca <- (Al<=1, ID<=14, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #18859, #18863 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18860 `Ca <- (Al<=1.1, ID<=15, Mg<=0.3, Na<=1.3, Type<=0) [RHS<=3]` | #18864, #18865 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #18894, #18899, #18911 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18896 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=1.1, Si<=1, Type<=3) [RHS<=3]` | #18897, #18898 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18976 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19017 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.6) [RHS<=3]` | #19021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19113 `Ca <- (ID<=7, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #19033 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19118 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=3]` | #19129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19120 `Ca <- (Al<=0.5, K<=0.5, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=3]` | #19134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #21154, #21157 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19718, #20490, #20882, #21047, #21395, #21403 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19141 `Ca <- (Al<=0.1, ID<=15, Na<=0) [RHS<=2]` | #19278, #19398, #19425, #19434, #19436, #19544, #19879, #19910, #20356, #20357, #20482, #20492, #20616, #20839, #20844, #20889, #20948, #20954, #20958, #21511 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21398 `Ca <- (Al<=0.8, ID<=4, K<=0.2, Si<=0.2) [RHS<=2]` | #19144, #20931, #21268 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415, #20480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21461 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1, Type<=1) [RHS<=2]` | #19146, #19150, #19419, #19430, #19727, #21021, #21521 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19148, #19429, #19720, #21411 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #19149, #19152, #19153, #19418, #19420, #19442, #19443, #20439, #20877, #20887, #21459, #21460, #21466, #21468, #21469 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19151 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.4, Type<=1) [RHS<=2]` | #19404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19155, #19721, #21039 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19156, #19416, #19437 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19157, #19618, #19619, #19659, #20419, #20989 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19920, #19967, #21311 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21044 `Ca <- (Al<=1, ID<=15, K<=1.1, Mg<=0.6, Na<=0.3) [RHS<=2]` | #19159, #21041, #21043, #21045, #21089 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19181 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #19160, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19161 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #21522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19717, #19730, #19732, #19735 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19167, #19168, #19170, #19664, #19670, #19678, #19681, #19685 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19680, #19690, #21013 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19644, #19663, #20630, #21040 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #21370 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19295, #21016, #21164 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19581, #20523, #20528, #20829, #20830, #21430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19183 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #19282, #20570, #20905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #19189, #20330, #21348, #21444 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #21131 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #19473, #19493, #19514, #19846, #20294, #20335, #20342, #20508, #20561, #20590, #20928, #20929, #21071, #21322, #21323 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20340, #21448 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19492, #19515, #19996, #20341, #20352, #20571, #20582, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19194 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0) [RHS<=2]` | #19267, #20113, #20181, #20183, #20901, #20902, #21175, #21176, #21177 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19262 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #20667 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19361 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #19198, #19764, #19776, #20376, #20489, #20491, #20653, #21046, #21271, #21516, #21531 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19199 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Si<=0) [RHS<=2]` | #19229, #19230, #19334, #19353, #19485, #19749, #19750, #19751, #19789, #19876, #20353, #20379, #20980, #21151, #21152, #21383, #21498 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19200, #19705 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19207 `Ca <- (ID<=11, K<=1.3, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #20985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19208, #20888 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19209, #19660, #19675, #20121, #20123, #20126, #20188, #20987, #20990 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20992 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19210, #19214, #21009, #21010 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20501 `Ca <- (Al<=0.7, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #19211, #19284, #19740, #19741, #21558, #21560 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20639, #20652, #21006 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19223, #19225 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21165 `Ca <- (Al<=0.7, ID<=12, Mg<=1.3, Na<=0.2, Type<=0) [RHS<=2]` | #19215, #19216, #19290, #19317, #19665, #20780, #20997, #20999, #21017 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19217, #20998, #21007, #21081 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19226, #19227 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19219 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #19305, #21160 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19228, #21023 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19221, #20646 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19222, #21034 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19224, #19409 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20914 `Ca <- (Fe<=0, ID<=13, K<=0.5, Si<=0) [RHS<=2]` | #19231, #19270, #20367, #20368, #20398, #20399, #20598, #20599, #20601, #20604, #20605, #20903, #21506 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19257, #19259, #19260, #20454, #20460, #20463, #20465, #21295 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19233 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19241 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.2) [RHS<=2]` | #19237, #19242, #19244, #19247 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20449 `Ca <- (Ba<=1, ID<=15, Mg<=0, Na<=1.5, Si<=1.4) [RHS<=2]` | #19238, #19453, #20782, #20783, #20916, #21072, #21284 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19239 `Ca <- (Al<=0.3, Ba<=0, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19243, #19249 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19240 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19256, #19314 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19245 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251, #20797 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20453 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.8) [RHS<=2]` | #19254, #20456, #20457 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19255, #19258, #21306 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19264 `Ca <- (Ba<=0, Fe<=0, Na<=0.9, Si<=0, Type<=0) [RHS<=2]` | #19916, #19917 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19265, #19572, #19918, #20403, #20840, #20841, #20907, #21158, #21159 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19269 `Ca <- (Ba<=1, Fe<=0, ID<=9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #20443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19824 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=2]` | #19272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19273 `Ca <- (Al<=0.4, Ba<=1, K<=0, Na<=0.7, Si<=0.4, Type<=2) [RHS<=2]` | #19274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19589, #19658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19276, #19277 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #19280, #21282, #21512 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19914 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #19281 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19285 `Ca <- (ID<=2, K<=1.2, Mg<=1.5, Na<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21000 `Ca <- (Al<=0.8, ID<=14, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19286, #19666, #19667, #20781, #21001 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19289 `Ca <- (ID<=14, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19287, #19288, #19291, #19292, #19293, #19294, #19297, #19299, #19308, #19309 | sbilanciata × 10 |
| RHS=Ca, soglia 2 | #19296 `Ca <- (ID<=12, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20427 `Ca <- (ID<=9, K<=0.4, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19300, #19301, #19303, #19688 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20429 `Ca <- (ID<=8, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19302, #19304 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19315 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.2, Type<=0) [RHS<=2]` | #19311, #19313 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19312 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19319 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19318, #19320 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #21352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19322 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #19329 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19323 `Ca <- (Al<=0, K<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19586, #21117, #21312 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #21111, #21365 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19328, #19545, #19574, #19575, #19591, #19790, #20415, #20617, #20827, #20910, #21490, #21493 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19762, #19765 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20635 `Ca <- (ID<=9, K<=0, Mg<=0, Na<=1.5) [RHS<=2]` | #19333, #19707, #20996 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19726, #19728, #20239, #20661, #21173, #21329, #21524 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19337, #19729, #19829, #21557 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19823, #20009, #20089, #20857 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20375 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.5, Si<=0) [RHS<=2]` | #19341, #19343, #19468, #19579, #19767, #19768, #19775, #19817, #19877, #19878, #19883, #19884, #19928, #19930, #19931, #19939, #19940, #19994, #20128, #20288, #20289, #20361, #20861, #20865, #20875, #20969, #20972, #20973, #20984, #21147, #21258, #21492 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19342 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19788, #20860, #21529 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21497 `Ca <- (Al<=0, Mg<=1, Na<=0.6, Si<=1.5) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19356, #19357, #19756, #19796, #19834, #19835, #19836, #19858, #19862, #19870, #19906, #19924, #19936, #19991, #20320, #20380, #20386, #20389, #20836, #20978 | condizione ridondante × 21; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20873, #21244, #21257 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20723 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Na<=1.5, Si<=1.4) [RHS<=2]` | #19348, #19351, #19352, #20724 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20766 `Ca <- (Al<=0, Ba<=0, Mg<=1.3, Si<=1) [RHS<=2]` | #19355, #20381, #20715, #20716, #21478, #21537 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20554 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=0) [RHS<=2]` | #19358, #19550, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20970, #21392, #21426 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19526 `Ca <- (Ba<=0, K<=0.4, Mg<=1.3, Na<=0.9, Si<=0.7) [RHS<=2]` | #19363, #19364, #20052 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19365 `Ca <- (Al<=1.1, Ba<=1, K<=0.3, Mg<=0, Na<=1.5, Si<=0.7, Type<=4) [RHS<=2]` | #19366, #19367 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20756 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #19368, #19491, #19557 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19369, #19370, #19513, #20099, #20591, #20595, #20743, #21233 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19371, #19531, #20020 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19373, #20026, #20067, #20713, #20725, #20742, #21180, #21231 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #20059, #20196 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19556 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.3, Si<=1.1) [RHS<=2]` | #19378, #19519, #19537, #19538, #19561, #20051, #20084, #20096, #20101, #20102, #20109, #20587, #20588, #20592, #21335, #21432 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20223 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.7, Si<=0.2, Type<=4) [RHS<=2]` | #19380 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20224 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19382 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19383, #19387, #19822, #20079, #20730, #20733, #20734, #20745, #20966 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19863 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.5, Na<=1.1, Si<=0.2) [RHS<=2]` | #19384, #19769, #19819, #19820, #19821, #20077, #20200, #20204, #20222, #20226, #21189 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #20219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19771 `Ca <- (Al<=0.3, K<=0.8, Mg<=1, Na<=1.4, Si<=0.2) [RHS<=2]` | #19386, #19780, #20012, #20025, #20212, #20729, #21191, #21221 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #20036, #20091, #20750, #21209 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20105 `Ca <- (Al<=1.1, Ba<=0, K<=0.3, Mg<=0.4, Na<=1.3, Si<=1.3) [RHS<=2]` | #19389, #20021, #20033, #20034, #20092 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20138 `Ca <- (K<=0.8, Mg<=0.4, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19390, #20309, #20594 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #19391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20711 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #19393 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20707 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=2]` | #19394, #20078, #20741, #21223, #21235 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19843, #20295, #20296, #20298, #20312, #21246 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #19408, #20529, #20532, #21267 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21004 `Ca <- (Al<=0.8, ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=2]` | #19399, #19692 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19400 `Ca <- (Al<=1.1, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #19413, #19440 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19402, #19411, #19433 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #20369, #20838, #20886 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19423 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #19424, #20438 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174, #20542, #20949 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #21409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20173, #20416 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19438 `Ca <- (Al<=0.8, ID<=3, K<=0.1, Na<=1.5, Si<=0.9) [RHS<=2]` | #20175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #19441, #20500, #21412, #21416 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21265 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #19444, #20177 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19445, #20178 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19941 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #20120 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19450 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #19474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19451 `Ca <- (Ba<=1, Mg<=1.5, Na<=1, Si<=0.2, Type<=0) [RHS<=2]` | #19470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19921 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #20130 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20124 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19454, #20190, #20252, #20315 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19806 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #19496 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19457, #19462, #19534, #20334, #20575, #20701, #20727, #20765, #20920, #21201, #21222, #21339, #21437 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19469 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=1, Type<=2) [RHS<=2]` | #19458, #19521, #20709, #21203 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19459 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #21204 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19460 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.2, Type<=0) [RHS<=2]` | #19484, #19976 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19476, #20338, #21251, #21252, #21254 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #20695 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19467 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #19881, #20579, #21237, #21238 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21425 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #20322, #21354 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19475 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.4, Type<=0) [RHS<=2]` | #19478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19477 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=1.3, Type<=0) [RHS<=2]` | #19479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19480, #19554, #19890, #20259, #20726, #21236 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19481 `Ca <- (Ba<=0, Mg<=0.1, Na<=1, Si<=1.4, Type<=1) [RHS<=2]` | #20337, #20593 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19542, #20273, #20739 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19979 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=1.5, Type<=0) [RHS<=2]` | #19486, #20160 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19487 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.4, Type<=2) [RHS<=2]` | #19547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19490, #19553, #20762 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19837 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=2]` | #19495, #19900 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19885, #20209 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19506 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.5) [RHS<=2]` | #19499, #19500, #19522, #20019, #20022, #20023, #20045, #20103, #20583 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #21500 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #19503, #20694 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20493 `Ca <- (Al<=0.5, ID<=13, Na<=0.2, Si<=0) [RHS<=2]` | #19504, #19567, #19573, #19807, #20557, #20843, #21149, #21488, #21489 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20408 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #19536, #20516, #21434 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19507 `Ca <- (Ba<=0, K<=0.5, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #19525, #20044, #20060 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19508 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=2]` | #20047 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19793 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19797, #19875, #20299, #20580, #20691 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #20184, #20581 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19516 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0.2, Si<=1.4) [RHS<=2]` | #19533, #20055, #20755 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19517 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Si<=1.4) [RHS<=2]` | #20921, #21337, #21341, #21436, #21451 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #20035, #20082, #20106, #20107, #20585 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20685, #20703, #20754 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19523, #20668, #20753 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #20104 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19563 `Ca <- (Ba<=0, K<=1, Mg<=0.6, Na<=0.3, Si<=1.1) [RHS<=2]` | #19527, #20056, #20057, #20720, #20749 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19529 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #19528, #19530, #20058, #20721, #20722 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19548 `Ca <- (Ba<=0, K<=0.9, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #19532, #20085, #20087, #20706, #20744 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19539 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.4, Si<=0.2) [RHS<=2]` | #19549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #20086, #20271, #20272, #20274, #20275, #21234 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19546 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #20081, #20095, #20596 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19551, #20080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19982 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=1.1, Type<=3) [RHS<=2]` | #19552, #19981 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #20700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19560 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19562, #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19828 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #19569, #19865, #19866, #20302, #21530, #21540 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20355 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #19571, #19576, #19590, #20358, #20362, #20364, #20481, #20876, #20962, #20971, #21361, #21367, #21525, #21553 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19588 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #19593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20502 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19592 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595, #21324 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20478 `Ca <- (Al<=0, K<=0, Si<=1.4, Type<=0) [RHS<=2]` | #19596, #20826, #20833, #21473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19599 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19600, #19601 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19606 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.4, Type<=0) [RHS<=2]` | #19603, #19604, #19605, #19607, #19610, #19612, #19613, #20390 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19609, #19611, #21301 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21513 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #19614, #20547, #20912, #21422, #21562 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19617, #20879, #20933, #21413, #21418 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19662, #19997, #20186, #20986, #20988, #21310 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19623, #20422, #20633, #20993, #21391 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20994, #21462 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20995, #21030 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19725 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19631 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.4) [RHS<=2]` | #20792, #20793 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19632, #21012, #21014, #21015 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #21011, #21161 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #21167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #21029, #21163, #21168, #21170 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #21031, #21169 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #20815 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21038, #21172 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19648 `Ca <- (Al<=0.7, ID<=15, Mg<=1.5, Na<=0) [RHS<=2]` | #20473, #20787, #21042, #21086 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20891 `Ca <- (Al<=0.1, ID<=3, K<=0.2, Na<=1) [RHS<=2]` | #19650, #20494 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #19673, #20637, #20645 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19709 `Ca <- (Al<=0.8, ID<=14, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=2]` | #19653, #19710 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19654 `Ca <- (ID<=3, K<=1.3, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #19655, #19742, #20634, #21281 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20934 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #19656, #21415 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19657 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20991 `Ca <- (Al<=1, ID<=15, K<=1.3, Mg<=0.7, Na<=0.1) [RHS<=2]` | #19661, #20474 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668, #19689, #19691 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #19669, #19672, #19674, #21289 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19682 `Ca <- (Al<=0.8, ID<=15, K<=0.5, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19676, #19677, #19703 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19701 `Ca <- (Al<=1, ID<=15, K<=0.8, Mg<=0.6, Na<=1.4, Si<=1.5) [RHS<=2]` | #19679, #19684, #19699, #19702, #21292, #21293 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19683 `Ca <- (Al<=0.8, ID<=12, K<=0.6, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19697 `Ca <- (Al<=1.2, ID<=15, K<=1.1, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19686, #19693, #19698 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19694 `Ca <- (Al<=1.3, ID<=14, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19695, #20628, #20629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19700 `Ca <- (Al<=1.3, ID<=15, K<=0.8, Mg<=0.4, Na<=1.4, Si<=1.5) [RHS<=2]` | #19696, #21285 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19704, #20425 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711, #21379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19715 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19716 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19719 `Ca <- (Al<=0.1, ID<=6, K<=1.5, Mg<=1.5, Si<=0.8) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19723 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=1.5, Si<=1.1) [RHS<=2]` | #21541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19731 `Ca <- (Al<=0, ID<=15, K<=0.5, Mg<=1.3, Si<=1.5) [RHS<=2]` | #20538, #21005 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21388 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.3) [RHS<=2]` | #19734, #21386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19736 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #20004, #20853, #21077, #21330 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20956 `Ca <- (Ba<=0, ID<=10, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=2]` | #19739 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19743 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #20939, #21397 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19744 `Ca <- (Al<=0, ID<=9, Si<=0.2, Type<=0) [RHS<=2]` | #20440, #20883, #20896, #21399 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19745, #19774, #19929, #20158, #20227, #20556, #21053, #21331 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #19747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21052 `Ca <- (Al<=0, ID<=9, Si<=0.1) [RHS<=2]` | #19748, #20442, #20884, #21464, #21472 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19752, #19753, #19755, #19999, #20659, #20660, #21097 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20268 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20075, #20260, #20702 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19801, #19803, #20236, #21190 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19772 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20225, #20233, #20234, #20235, #21192 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19882 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19874, #20010, #20066, #20201, #20202, #21193, #21205 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19778 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1.3, Si<=0.3) [RHS<=2]` | #19861, #20011 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21533 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #19779, #19864, #20862, #20870, #21549 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19782, #21528 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19784 `Ca <- (Al<=0.2, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #19860, #20024, #20203, #20211, #21206 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20828 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #19787, #19933, #20968 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971, #21480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20690 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #19795, #20735 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20656 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19798, #19808, #19809, #20218, #20692 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #19869, #20269 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20657 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19802, #20696, #20698 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #21220 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19810, #19811 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #21245 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19813, #19832 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #20198, #20258 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20197, #20199 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #19818, #20016, #20017, #20305 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20863, #21527 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19831 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #20038 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19833, #20053, #20255 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19838, #19854, #19891, #20216, #20303, #21208 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19850 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #19840, #19841, #19848, #19849, #20015, #20206, #20297 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215, #20719 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19852 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.6, Si<=1.3) [RHS<=2]` | #19851, #19853, #19927, #20306, #21186 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19856 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #19859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20220, #20267, #21216, #21230 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20977 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #19873, #20976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19880 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=2]` | #19905, #19978 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20350, #21344 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20228, #20229, #21188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19893 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19897, #20093, #20270, #20304, #20736, #20740 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19904 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=0.6, Si<=1.5) [RHS<=2]` | #19903, #19966, #20760 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20359 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #19907 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #21135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21485 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.5) [RHS<=2]` | #19909 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19912 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19968, #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913, #19937, #19995 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20392 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #19915, #20115, #20117, #20182, #20397, #20401, #20654, #20831, #20915, #21382 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19926 `Ca <- (Al<=0.5, Mg<=1.3, Na<=0.7, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #20192 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20825 `Ca <- (Al<=0, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #19934, #20967 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955, #20054 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19946 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #19948, #20245, #20248, #20249, #20277 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19959, #20246, #20251, #21185 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19950 `Ca <- (Al<=0.5, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #19961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20237, #20256, #20257 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19960 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.3, Type<=0) [RHS<=2]` | #19980, #20146, #20150 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19977 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #20154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20821 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #19985 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21358 `Ca <- (Al<=0, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #19992, #21538, #21555, #21556 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20002 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20000, #21214 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20005 `Ca <- (Al<=1.5, Ba<=1, K<=1.1, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=2]` | #21224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013, #20855 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20008 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #20856, #20867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20677 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1) [RHS<=2]` | #20028, #20094, #20673, #20704, #21241 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20029 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #20076, #21211, #21250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20975 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #20031 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20042, #21229 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20050 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=2]` | #20043, #20049, #20083 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20062 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.2, Si<=1.5) [RHS<=2]` | #20088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20063 `Ca <- (Al<=0.3, Ba<=1, K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #20074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20064, #20864, #20974 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21195 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7, Type<=2) [RHS<=2]` | #20068, #20069, #20070, #21182, #21194, #21196, #21197, #21198, #21199, #21200, #21249 | sbilanciata × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20396 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=1.1) [RHS<=2]` | #20110, #20395, #20602, #21505 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20114, #20779 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21366 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20621, #20626, #20851, #21428, #21551 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20122 `Ca <- (K<=0.9, Mg<=0.7, Na<=0.8, Si<=1.1, Type<=0) [RHS<=2]` | #20187 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20140 `Ca <- (K<=0.5, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #20125, #20189, #20191, #20263, #20278, #20314, #20318, #20574 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20280, #20282 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20132, #20137, #20324, #21547 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20193 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #20142, #20144 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21116 `Ca <- (Al<=0.8, K<=0, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=2]` | #20139, #20141, #20319, #21129 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20143 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #20254, #20264, #20265 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20145, #20156, #20266 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20162 `Ca <- (K<=0.8, Mg<=0.5, Na<=1, Si<=1.4, Type<=0) [RHS<=2]` | #20147, #20148, #20151, #20310, #20311 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20149 `Ca <- (K<=0.4, Mg<=0.7, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20316, #21127 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20159 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #20243, #20244, #20589 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20161 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #21109, #21110, #21124, #21130 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #21067, #21126, #21139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20164, #21274 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20165 `Ca <- (ID<=12, K<=0.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #20167, #20169 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20172, #20530, #20533 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #20436, #20437 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20171 `Ca <- (ID<=15, K<=0.2, Na<=0.2, Si<=0.3, Type<=0) [RHS<=2]` | #20536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20176 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.8, Type<=0) [RHS<=2]` | #20179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20417 `Ca <- (ID<=10, K<=1.2, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=2]` | #20194 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20205 `Ca <- (Al<=1.3, K<=0.5, Mg<=1.5, Na<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #20300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #20207, #20208 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20210 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.5, Na<=0.6, Si<=1.1, Type<=1) [RHS<=2]` | #20261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20221 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #20238, #20728, #21433 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20242 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20240, #20241, #20281 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20253 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21101 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #20262 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20279 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.7, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20283 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.6, Na<=0.8, Si<=0.3, Type<=3) [RHS<=2]` | #20291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20285 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.6, Na<=1, Si<=0.3, Type<=1) [RHS<=2]` | #20284, #20287 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #20290 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20292, #20293, #20964 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #20301 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21107 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20308 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #20333, #20662, #20666, #20676 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #20331, #21213, #21350, #21438, #21443 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20332 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #20665, #20675, #21181 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #20336, #21342 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21132, #21449 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20507 `Ca <- (Al<=0, K<=1, Mg<=0.4, Na<=1.3) [RHS<=2]` | #20345, #21321, #21325 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #21455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20347 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #20670, #21456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21474 `Ca <- (Al<=0.8, Mg<=0.1, Na<=1.4, Si<=0) [RHS<=2]` | #20354, #20600, #20603, #20669 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20363 `Ca <- (Al<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=2]` | #20382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20393 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20413, #20519, #21457 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21338, #21440, #21441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21445, #21447 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20426 `Ca <- (ID<=9, K<=1.1, Mg<=0.8, Na<=0.8, Si<=1.5) [RHS<=2]` | #20418, #21027 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20421 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.4, Si<=1.3) [RHS<=2]` | #20420, #20430, #20431, #20433 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20432, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20448 `Ca <- (Ba<=1, ID<=1, Mg<=1.5, Na<=1.4, Si<=1.4) [RHS<=2]` | #20814, #21073 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20784 `Ca <- (Al<=1, Ba<=1, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #21087 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20462 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #20791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21096 `Ca <- (Ba<=0, ID<=13, K<=1.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20469, #20475, #20812, #20817, #20818, #21095 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21515 `Ca <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=2]` | #20471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20499 `Ca <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.7) [RHS<=2]` | #20786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20504, #21134 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21452 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21102, #21106, #21119, #21125 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21103, #21113 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21104, #21105 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20514, #21318 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20534, #20537 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20535 `Ca <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #21519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20773 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #20540, #20541, #21145 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20543 `Ca <- (Ba<=1, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20655 `Ca <- (ID<=13, K<=0.3, Si<=0) [RHS<=2]` | #20545, #20546, #20930, #21270 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #20674, #20689, #20705, #20752, #21217, #21218 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #20777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #21146, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #20576 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20584 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #20586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20957 `Ca <- (Ba<=1, ID<=13, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #20606 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20607 `Ca <- (Ba<=0, ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=1) [RHS<=2]` | #21178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20955 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20608 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20940 `Ca <- (Ba<=1, ID<=9, K<=1.5, Na<=0.2, Si<=0.3) [RHS<=2]` | #20609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21320 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #20761, #20771, #21481, #21495 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21356 `Ca <- (Al<=0.6, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #20625, #21523, #21539, #21545 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #20642 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20658 `Ca <- (Al<=1.5, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #20758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #20684 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20699 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #20759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #20708, #21243 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20731 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20738 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.6) [RHS<=2]` | #20757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #21202 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20785 `Ca <- (Al<=0.7, Ba<=0, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20799 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.8, Na<=0.5) [RHS<=2]` | #20800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20802 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20804 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #20808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #21091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20811 `Ca <- (Al<=1.1, Ba<=0, ID<=7, Mg<=1.3, Na<=0.7) [RHS<=2]` | #20807, #21078 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #21092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20819 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.3, Na<=1.3) [RHS<=2]` | #21291 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #20849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20859 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=1.4, Si<=0.3, Type<=2) [RHS<=2]` | #20868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20894 `Ca <- (Al<=0.3, ID<=2, K<=0.1, Na<=1.5) [RHS<=2]` | #20898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21085 `Ca <- (Ba<=1, ID<=12, K<=1.5, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20913, #21179 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20924 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #20926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20925, #21332, #21336 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20935 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20941 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #21308 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20943 `Ca <- (Ba<=0, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #20947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20945 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #20946, #20950 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21003 `Ca <- (Al<=0.2, ID<=15, K<=0.3, Mg<=1.5, Na<=1) [RHS<=2]` | #21020, #21162 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21090 `Ca <- (Ba<=1, ID<=15, K<=0.4, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21024, #21302 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21025 `Ca <- (Al<=0.6, ID<=15, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #21026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21035 `Ca <- (Al<=1.3, ID<=10, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #21036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #21068, #21122, #21138 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #21108 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21063, #21128 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21123, #21137, #21326 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21075 `Ca <- (Ba<=1, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #21084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21093 `Ca <- (Ba<=1, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #21079, #21082, #21287 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21094 `Ca <- (Ba<=1, ID<=10, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #21303 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21099, #21121 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21120 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21210 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #21240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21212 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21226 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.3, Si<=1.3, Type<=0) [RHS<=2]` | #21225, #21242 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21227 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21290 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21286, #21309 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21288 `Ca <- (Ba<=1, ID<=15, K<=0.3, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #21299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21300 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #21294, #21296, #21297 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21304 `Ca <- (Ba<=0, ID<=14, K<=1.5, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21305, #21307 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #21334 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21340 `Ca <- (Al<=1.1, Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=2) [RHS<=2]` | #21345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #21343 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21346 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.3, Na<=1, Type<=2) [RHS<=2]` | #21347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21454 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21349 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #21535 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21420 `Ca <- (Ba<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #21561 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21423 `Ca <- (Ba<=0, ID<=2, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #21563 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21458 `Ca <- (Al<=0.8, Fe<=0, Na<=0.9, Si<=0, Type<=0) [RHS<=2]` | #21552, #21554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #21471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21877, #21878, #21880, #21902, #23321, #23322, #23631, #23743, #23754 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21569 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.4, Na<=0) [RHS<=1]` | #21854, #21903, #22058, #22061, #22413, #22920, #23104, #23203, #23297, #23377, #23476, #23763 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #22919, #23261 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21837 `Ca <- (Al<=0, Na<=0, Type<=2) [RHS<=1]` | #21572, #23103, #23620 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #22130 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21841, #21845, #22131 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21576 `Ca <- (Al<=0.2, ID<=3, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #21915, #21959, #22256 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23126 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21577, #21596, #21631, #21716, #21916, #21945 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21578, #23140 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23048 `Ca <- (Ba<=1, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #22065 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21581, #22213 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21708 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21835, #21844, #22187 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22242 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22579 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #21585, #21848, #22020, #22765 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #23494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21853, #22255 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #22142, #22279 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22991, #23059 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23698 `Ca <- (Al<=0, ID<=9, K<=1.3, Si<=0.1) [RHS<=1]` | #21594, #21597, #21603, #21605, #21606, #21640, #21641, #21888, #21948, #21949, #22141, #22149, #22156, #22159, #22275, #22283, #23717, #23725, #23768, #23817, #23830 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21799 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #21595, #21607, #22980, #23063, #23129, #23281, #23462, #23585, #23800 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22101 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #21598, #21599, #21659, #21669, #21714, #21917, #23039, #23040, #23272, #23380, #23383, #23724 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #21610, #22580, #23793 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21611 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=1]` | #22987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #21693, #21694, #22988, #22989, #22995, #23444, #23488 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #22174, #22180, #22190 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21616 `Ca <- (Al<=0.6, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #22278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21625 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21618, #21626, #22974, #22985, #22986 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21624, #23030 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #21620, #22241 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22243 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22048, #22990, #23092, #23147, #23811 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21628 `Ca <- (Al<=0.2, ID<=12, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22093 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21906, #21907, #21911, #21927, #22044 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21919, #21964, #22344 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23165 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #21633, #21924, #23361, #23569, #23699 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21962, #22137, #22345, #22371, #23469, #23512, #23872 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21637, #21905, #22343 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23151 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #21636, #21638, #21788, #21855, #21868, #21896, #21914, #21928, #21933, #21950, #22035, #22046, #22054, #22056, #22097, #22102, #22263, #22282, #22327, #22339, #22340, #22924, #22933, #23108, #23118, #23303, #23351, #23417, #23419, #23466, #23618, #23710, #23831 | condizione ridondante × 33 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21639, #21904, #21946, #23711 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21642 `Ca <- (Al<=0.1, ID<=8, K<=0, Si<=1.5, Type<=1) [RHS<=1]` | #21955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21644 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #21676, #23056 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21645 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=1]` | #21859, #21860, #22288, #22289, #22342, #22569, #22746, #23638, #23712, #23727, #23732, #23808 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21648 `Ca <- (Ba<=0, ID<=2, Mg<=0, Si<=0.4) [RHS<=1]` | #21733, #21783, #22090, #22677, #22705, #22960, #23044, #23072, #23073, #23074, #23098, #23357, #23456, #23457, #23600, #23612, #23617, #23643, #23645, #23658, #23663, #23689 | condizione ridondante × 22 |
| RHS=Ca, soglia 1 | #22913 `Ca <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #21650, #22268, #22306, #22393, #22522, #22935, #23266, #23681, #23682, #23683, #23792, #23807, #23814 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21654 `Ca <- (Al<=0.2, Ba<=0, ID<=13, Mg<=1.5, Si<=0.2) [RHS<=1]` | #23374 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21665, #23366 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21661 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21656, #21662 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21685 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Si<=0.1) [RHS<=1]` | #21663, #21715 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21664 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21766 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21668 `Ca <- (Al<=0.2, Ba<=0, ID<=4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21670, #22267, #23697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23127 `Ca <- (Al<=0, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #21671, #21674, #21792, #21947, #23369, #23381, #23427, #23705 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22299 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21672, #22302 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22304 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=0.9, Si<=1.5) [RHS<=1]` | #21673, #22336 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23283 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #21678, #21745 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23382 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #21679, #21689, #23089, #23273, #23286, #23463, #23465 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #23084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21763, #21770 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #21704, #21705, #21809, #22244, #23418, #23423, #23425 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21692, #21706, #21965, #22110, #22112, #22366, #22367, #22368, #23134, #23187, #23447, #23581, #23876, #23879, #23880 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #23420, #23421, #23470 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21697, #22138, #22249, #22967, #22979, #23426, #23439 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21698, #23023 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21699, #23025 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21700 `Ca <- (ID<=5, K<=1.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #23436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21701 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #23011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23181, #23185, #23489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21703, #23435, #23446 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22963 `Ca <- (Fe<=0, ID<=1, K<=1.3, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #22725, #22778, #22932, #22966, #23149, #23268 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21712 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.4) [RHS<=1]` | #23375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23274 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #21713, #23668 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21720, #21957 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #21721, #21803, #22073, #22077, #22151, #22184 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21728 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.1) [RHS<=1]` | #21722, #21727, #21729, #23647, #23677 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #22153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21724 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=0.7, Si<=1.3) [RHS<=1]` | #21726, #21781 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21725 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21730 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #23157 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23176 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.3) [RHS<=1]` | #21736, #22983, #23175, #23177 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21737, #21738 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #22063, #23672 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21741 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #21747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21742 `Ca <- (Al<=0.6, Ba<=0, ID<=8, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #21771, #22086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21753, #21756, #23078 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23075 `Ca <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #21744, #22072 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21746 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #21760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #21752, #23599 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750, #22188, #23598 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #21751, #21929, #22023, #22488, #22511, #22733, #23017 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21838 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Na<=0) [RHS<=1]` | #21757, #21817, #22085, #22179, #22192, #22202, #22204, #22372, #22388, #22495, #22496, #22497, #22848, #22849, #22931, #23069, #23101, #23121, #23276, #23350, #23468, #23515, #23603, #23744 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #21759 `Ca <- (Al<=0.5, Ba<=0, ID<=3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #21777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21778, #23085 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21779 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=0.9, Na<=0.7, Si<=1.5) [RHS<=1]` | #22250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21785 `Ca <- (Al<=0.3, Ba<=1, K<=0, Na<=0.7, Si<=0.3, Type<=1) [RHS<=1]` | #23313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21790 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #23038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21791, #21944, #23722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23803 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #21794, #23285, #23356, #23688, #23693, #23694, #23881 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #21796, #21953, #23064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21801 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22972 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=1]` | #21802 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21805, #21829, #23164 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21808 `Ca <- (ID<=6, K<=0.7, Mg<=0.6, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21807, #23152 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21810 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #21811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21818, #21823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21815 `Ca <- (ID<=15, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #21814, #21822, #21830, #22144, #22163, #22237, #22239, #23162, #23163 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21816, #22216, #22977 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22976 `Ca <- (ID<=9, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=1]` | #21819, #21831, #21834, #22178, #22222, #22238, #22997, #23161 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21820 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #22223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22219 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165, #22221 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #21826 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21827 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21828 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22161, #22164, #22173, #22189, #22193, #23156 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21842 `Ca <- (Al<=0.2, ID<=13, Mg<=1.5, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21849 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #21850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21857 `Ca <- (ID<=8, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #22260, #22471, #22485, #22934 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23483 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #21861, #21863, #22315, #22332, #23169, #23623 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #22319, #23624 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #22323 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23780 `Ca <- (Al<=0, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=1]` | #21866 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23292 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #21869, #21871, #22062, #22592, #22959, #23340, #23503, #23734 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22951 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #21870, #21875, #21898, #22392, #22394, #22396, #22397, #22402, #22410, #22430, #22432, #22440, #22465, #22513, #22519, #22521, #22523, #22525, #22529, #22539, #22561, #22572, #22585, #22588, #22604, #22782, #22947, #22950, #23316, #23342, #23348, #23402, #23413, #23568, #23784, #23785, #23838, #23839, #23866 | condizione ridondante × 35; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #21873, #21971, #22382, #22391, #22487, #22489, #22505, #22536, #22602, #22722, #22894, #23315, #23825, #23871 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #22387, #23312 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22943 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21879, #22059, #22401, #22431, #22573, #22783, #22905, #23107, #23338, #23341 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22945 `Ca <- (Al<=0, K<=0.4, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21881, #21894, #21900, #22443, #22458, #22545, #22824, #22833, #23252, #23256, #23343, #23396 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #21883, #21886, #21897, #22441, #22442, #22444, #22457, #22459, #22528, #22605, #22635, #22707, #22708, #22714, #22780, #22822, #22823, #22942, #22944, #23192, #23199, #23212, #23339, #23536, #23559 | condizione ridondante × 23; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22610 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23264 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #21887, #21893, #23202, #23247, #23317, #23403 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21889 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #21890 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21891 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22421, #22617 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #21892, #22618, #22791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21899 `Ca <- (Al<=0.3, Ba<=1, K<=0.4, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21908 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=1.4, Si<=0.7) [RHS<=1]` | #21961, #23035 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21909 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.2, Si<=1.5) [RHS<=1]` | #23037 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21910 `Ca <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=1.5) [RHS<=1]` | #21932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21918, #21921, #21960 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21920 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #21922, #22143, #23036 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23709 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #21923, #21930, #22127, #22129 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23378 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #21925, #21926, #21951, #22049, #22050, #22376, #22395, #22483, #22504, #22524, #22775, #22939, #22940, #22941, #23145, #23195, #23242, #23249, #23257, #23390, #23570, #23704, #23791 | condizione ridondante × 23 |
| RHS=Ca, soglia 1 | #21931 `Ca <- (Al<=0.1, ID<=11, K<=0, Na<=0.4, Si<=1.5) [RHS<=1]` | #22817, #22818 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21934 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #23111, #23114 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21935 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #22074, #23068 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #21939, #22240, #22507, #22554, #23113, #23136, #23748 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21940 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.5, Si<=0.7) [RHS<=1]` | #23490 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941, #22773 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23291 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0) [RHS<=1]` | #21952, #22034, #22490, #22500, #23041, #23043, #23481, #23579, #23815 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23363 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #21958, #22774, #23572, #23708 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21963 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21966, #22284, #22341, #23026, #23428, #23443, #23730 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23731 `Ca <- (Al<=0.7, ID<=1, K<=1.3, Si<=0.4) [RHS<=1]` | #21967 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21968, #23574, #23713, #23723 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22596 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=1]` | #21969, #22593, #22600 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23314 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=1) [RHS<=1]` | #21970, #21972, #22004 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21973 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=2) [RHS<=1]` | #21975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22678, #22713 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21978 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #22002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22625 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.4) [RHS<=1]` | #21979, #22676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #21980 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21984 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #21996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22664 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #21987, #21997, #22001, #23628 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21988 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.8, Si<=0.6, Type<=2) [RHS<=1]` | #21989, #21990 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #21999, #22000, #22630, #22631, #22719, #23330, #23331, #23332 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22462 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #22005 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22540 `Ca <- (Al<=0.2, K<=1, Mg<=0.7, Na<=1, Si<=0.2) [RHS<=1]` | #22006, #22886, #23198 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #22720, #23206 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22456 `Ca <- (Al<=0.3, K<=1, Mg<=0.7, Na<=1.4, Si<=0.1) [RHS<=1]` | #22009, #22439, #22706, #22850, #22889, #23564 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22914 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #22017, #22560, #22568, #22570, #22745, #22747, #22748, #22749, #22750, #22915, #23635, #23636, #23637, #23810, #23833, #23849, #23850, #23859, #23864 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #22018, #22026, #22412, #22556, #22582, #22632, #22662, #22756, #22757, #22762, #22855, #22860, #22862, #22867, #22869, #23204, #23250, #23630, #23745, #23781 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #22055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22045 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #22652, #22675 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22047 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1]` | #22594 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23787 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #22051, #22399, #22400, #22562, #22564, #23414 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22052 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.5, Type<=3) [RHS<=1]` | #22633 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23051 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22067 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22068 `Ca <- (Ba<=1, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22955 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22277 `Ca <- (Al<=0.4, ID<=11, K<=1.3, Mg<=1, Si<=0.1) [RHS<=1]` | #22070 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23042 `Ca <- (Ba<=1, ID<=6, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22075 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22080, #22081, #23685, #23687 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22082 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22084 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1, Type<=0) [RHS<=1]` | #22088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23271, #23433, #23706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #22098, #23445, #23487 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22100 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #22971, #23186, #23442 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23178, #23582 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23429 `Ca <- (Al<=0.5, ID<=4, K<=1.3, Mg<=0, Na<=0.5) [RHS<=1]` | #22111, #22236, #22285, #23431 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #22293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22116 `Ca <- (ID<=5, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #22117, #22262, #23440 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22121, #22122 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22363 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22124 `Ca <- (ID<=7, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #22126, #22152, #22248, #22365 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22128, #22295 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22134 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22135, #22136 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22139 `Ca <- (Al<=1.3, ID<=10, K<=0, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=1]` | #22140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22146 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22157 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.1) [RHS<=1]` | #22154, #22155, #22158 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22166, #22170 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22167 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #23159, #23160 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22168, #23155 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22175 `Ca <- (Al<=0.3, ID<=15, K<=1.3, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #23678 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22177 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22760 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22181 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #22183, #22200 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22185 `Ca <- (Al<=1.5, ID<=9, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #22191, #22196, #22215, #23004 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23060 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #22194 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23006 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #22198, #23001, #23012, #23013, #23029 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22205 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #22235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22207, #22211 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22208 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22294 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.3, Si<=0.3) [RHS<=1]` | #22210 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22217 `Ca <- (Al<=1, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #22220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22218 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22226 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22261 `Ca <- (Al<=0.5, ID<=15, K<=0, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22234, #22470, #22520 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22245, #23158 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #22246 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247, #23649 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22252 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.9, Na<=0.4, Si<=1.3) [RHS<=1]` | #22251, #22253 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22254 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22257 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22264 `Ca <- (Al<=1.3, ID<=13, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22259, #22307 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22265 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22266, #22287 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22271 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.9, Si<=1) [RHS<=1]` | #22269, #22270, #22281 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22337 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.8, Si<=1.5) [RHS<=1]` | #22272, #22333 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22348 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22280 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22286 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #22291, #22352, #23424, #23511, #23842, #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22290 `Ca <- (Al<=0.5, ID<=11, K<=0, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22292 `Ca <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22296 `Ca <- (Al<=0.8, ID<=5, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22922 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #22297, #22305, #22338, #22356, #22451, #23115, #23116, #23117, #23119, #23128, #23299 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #23508 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22300 `Ca <- (Al<=0.1, ID<=8, K<=1.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22349 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #22303 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22314 `Ca <- (Al<=0.6, ID<=15, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #22476, #22482, #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22324 `Ca <- (Al<=0.5, ID<=2, K<=1.3, Mg<=0.2, Si<=0.4) [RHS<=1]` | #22325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22331 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Si<=0.4) [RHS<=1]` | #22364 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22334 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0, Si<=0.4) [RHS<=1]` | #22956, #23644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23501 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22350, #22351, #23502 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23498 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=0.9, Si<=1.2) [RHS<=1]` | #22353, #22354, #22355, #22357, #22358, #23496, #23497, #23499 | sbilanciata × 8 |
| RHS=Ca, soglia 1 | #22359 `Ca <- (Al<=0.6, ID<=15, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23874 `Ca <- (Ba<=2, ID<=15, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #22360, #22361, #23873, #23877 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22370 `Ca <- (Al<=1, ID<=2, K<=1.1, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22369, #23882 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #22454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #22389, #22425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22381 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=0.8, Si<=0.2) [RHS<=1]` | #22398, #22638, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22481 `Ca <- (Al<=0.4, K<=1, Mg<=0.7, Na<=1.3, Si<=0.1) [RHS<=1]` | #22409, #22437, #22438, #22512, #22840, #22890, #22891, #23565 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416, #22575 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22418 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #22419, #22790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22420, #22532 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22509 `Ca <- (Al<=0.4, K<=0.1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22424, #22486, #22510, #22535, #22699, #23869, #23870 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #22789 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22428, #23819 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23862 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1, Type<=2) [RHS<=1]` | #22429, #22627, #22851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22566, #22587, #22702, #22827 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22626 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22492, #22825 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22449, #22636, #22826, #22829, #23537 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22828, #23219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22450, #23858 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22461 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #22515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #23234 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22466, #22514 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22478 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22484, #23238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22480 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22717 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22499 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #22842, #22883 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #23243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23777 `Ca <- (Al<=0.4, Mg<=1, Na<=0.4, Si<=0) [RHS<=1]` | #22502, #22781 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #23251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #22533, #22534, #23254 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22888, #23563 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22565, #22567, #22589, #23227, #23543 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22547 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #23809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22551 `Ca <- (Al<=0, Mg<=0.9, Na<=0.5, Si<=1.5, Type<=0) [RHS<=1]` | #22552, #22798, #22803, #22810, #23827, #23836, #23847 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #22571 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22595 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=1]` | #22703, #22716 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22715 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #22597, #23346 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22598 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22721, #23347, #23349 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #22693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22607 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22634, #22654, #23325, #23326, #23333 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22608 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23327 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.1, Si<=0.7, Type<=2) [RHS<=1]` | #22609, #23319 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22616 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22620, #22673 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23760 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #22629, #23633, #23759 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22641 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #22691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22645 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #22651, #22661 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #22660, #22682 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #23335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22671 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22684 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22685 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22686 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22688 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #23337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23779 `Ca <- (Al<=0, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22690 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23320, #23345 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22724 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.2) [RHS<=1]` | #23267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23453 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22795, #22897, #22903, #22908, #23452, #23467 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22728, #22882, #22895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788, #22834, #22864, #23520 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22896 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22764, #22881 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22741, #22792, #22871, #22872, #22876 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22742, #22766, #22772, #22873, #22877, #22899, #22900, #22901, #22902 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22744 `Ca <- (K<=0, Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23848 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #22911, #23863, #23865 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22755 `Ca <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22758, #22859, #22868 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22784 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22841, #22846, #23545 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22785 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22786, #22811 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23868 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22787 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23856 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #22796, #22799, #22800, #22807, #22808, #23846 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22806 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.7, Na<=1, Si<=1.1, Type<=0) [RHS<=1]` | #22797, #23528 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22801 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #22804, #22805 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22802 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22813 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #22814, #22815 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22844, #22847 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22830 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23837 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.3, Type<=0) [RHS<=1]` | #22838, #23826 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22843 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23813 `Ca <- (Al<=0.7, K<=0, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #22853, #22854 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22863 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22865 `Ca <- (Al<=0.3, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #23153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22904 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1, Si<=0.2, Type<=2) [RHS<=1]` | #23541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #23525 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22961 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.9) [RHS<=1]` | #22962, #23148, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #23799 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22969 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #23031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #23003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #23021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23575 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22999 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23000, #23007 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23002 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #23016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #23018, #23438 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23045 `Ca <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=1) [RHS<=1]` | #23095, #23097, #23587 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23052 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #23083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23053 `Ca <- (Ba<=1, ID<=1, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=1]` | #23690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23088 `Ca <- (Ba<=1, ID<=6, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23133 `Ca <- (Al<=0.2, ID<=15, Na<=0.2, Si<=0) [RHS<=1]` | #23305, #23639, #23824 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #23141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23197 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.1, Si<=1.5) [RHS<=1]` | #23221, #23244, #23551 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23783 `Ca <- (Al<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #23205, #23561 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #23210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #23211, #23218, #23232, #23246, #23412 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23215 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23216 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #23217, #23548 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #23560 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #23248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23229, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #23245 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23278 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #23279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23458 `Ca <- (Ba<=0, ID<=2, K<=1.5, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23280, #23360, #23696 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23359 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #23304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23821 `Ca <- (Al<=0, K<=1.3, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1]` | #23323 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23324 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #23702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #23720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23367 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #23368, #23370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23371 `Ca <- (Al<=0.6, Ba<=0, ID<=15, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23373, #23376 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #23372 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23397 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23398 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #23399, #23526, #23529 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23404 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #23405, #23840 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #23542, #23844 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23517, #23552, #23852 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23411 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #23530, #23845, #23855 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #23434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23437 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=1) [RHS<=1]` | #23441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #23679, #23684 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23451 `Ca <- (Al<=0.2, ID<=3, Si<=0) [RHS<=1]` | #23775 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #23471 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23460 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23592 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23464 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #23610, #23671 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23474 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23480 `Ca <- (K<=0.3, Mg<=1, Na<=0.3, Si<=0) [RHS<=1]` | #23778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23491 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #23510, #23586, #23641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23492 `Ca <- (Al<=0.5, Ba<=0, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #23674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23493 `Ca <- (Al<=0.3, Ba<=1, ID<=15, K<=0.4, Mg<=0.7, Si<=0.3) [RHS<=1]` | #23495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23726 `Ca <- (Al<=0.1, ID<=5, K<=0, Si<=1.5) [RHS<=1]` | #23500, #23729 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23513 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23660 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23524 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #23527, #23567 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23535 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23540 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=2) [RHS<=1]` | #23549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23594 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #23597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23595 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=1]` | #23615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #23596, #23606 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23607 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #23651 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23608 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23611 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23654, #23657 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23614 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23656 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23625 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #23627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #23632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23642 `Ca <- (Al<=0.9, Ba<=0, ID<=15, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23659 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23661, #23662, #23665, #23666 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23664 `Ca <- (Al<=0.3, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #23878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23823 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23835 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.7, Si<=1.5, Type<=0) [RHS<=1]` | #23841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23890 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4, Si<=0.7) [RHS<=0]` | #23949, #24028, #24220, #24227 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #23892 `Ca <- (Al<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0]` | #23919, #23920, #23921, #23922, #23924, #23931, #23934, #23937, #24022, #24045, #24048, #24129, #24161, #24164, #24165, #24167, #24168, #24171, #24183, #24184, #24186, #24193, #24194, #24196, #24208, #24231, #24257, #24258, #24288, #24298, #24311, #24313, #24314, #24495, #24496 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Ca, soglia 0 | #23893 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #24127, #24128, #24162, #24287, #24297 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #23894, #23953, #24075, #24111, #24228, #24235, #24357, #24384, #24400, #24452, #24489, #24492 | condizione ridondante × 12 |
| RHS=Ca, soglia 0 | #23896 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #24222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23946 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #23897, #23898, #23902, #23903, #23905, #23906, #23907, #23926, #23927, #23928, #24010, #24064, #24073, #24074, #24076, #24126, #24134, #24135, #24136, #24142, #24145, #24146, #24153, #24154, #24159, #24181, #24191, #24204, #24212, #24214, #24226, #24285, #24286, #24291, #24306, #24318, #24394, #24399, #24403, #24406, #24409, #24410, #24414, #24416, #24418, #24419, #24435, #24437, #24438, #24440, #24441, #24442, #24460, #24461, #24463, #24465, #24469 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #23989 `Ca <- (Ba<=1, ID<=1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23925, #23929, #23958, #24004, #24006, #24067, #24098, #24169, #24178, #24260, #24379, #24383, #24464, #24471 | condizione ridondante × 14 |
| RHS=Ca, soglia 0 | #23930 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #23952, #24217, #24321 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24177 `Ca <- (Al<=0.4, ID<=11, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23969 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24209 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #23970, #24119, #24124, #24125, #24130, #24160, #24173, #24174, #24176, #24179, #24189, #24197, #24198, #24200, #24224, #24289, #24310, #24316, #24317, #24407, #24408, #24423 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #23972 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #24018, #24205 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23973 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23975, #24027, #24039 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23976 `Ca <- (ID<=2, K<=1.3, Mg<=0, Na<=0.1) [RHS<=0]` | #24102, #24103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23997 `Ca <- (Al<=0.4, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #24011, #24050, #24056, #24082, #24213, #24236, #24276, #24411 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24012 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #24094, #24096, #24355, #24498 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24445 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=1.1) [RHS<=0]` | #24013, #24020, #24062, #24097, #24101, #24218, #24269, #24275, #24327, #24450, #24480 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24279 `Ca <- (ID<=1, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #24019, #24025, #24026, #24035, #24059, #24060, #24061, #24071, #24077, #24206, #24215 | condizione ridondante × 11 |
| RHS=Ca, soglia 0 | #24029 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24151 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24037 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24141, #24216, #24221 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24041 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #24063, #24072, #24079, #24430, #24433 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #24277 `Ca <- (ID<=2, K<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #24057, #24117, #24123, #24143, #24207 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24058 `Ca <- (Al<=0.7, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #24080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24069 `Ca <- (Al<=0.4, ID<=1, K<=0.5, Na<=0.2, Si<=0.2) [RHS<=0]` | #24070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24428 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24133 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24139 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24140, #24431 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24149 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #24150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24447 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #24225 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24475 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #24242 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24322 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #24342, #24345 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24324 `Ca <- (Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #24330, #24335, #24350, #24358, #24359 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #24329 `Ca <- (Ba<=0, ID<=3, K<=0.5, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=0]` | #24500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24343 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24352 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24353, #24392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24415 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24506 `Ba <- (K<=1.5) [RHS<=3]` | #24502, #24503, #24504, #24505, #24507, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24546 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #24513, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24514 `Ba <- (Al<=0.5, Na<=1, Si<=0) [RHS<=2]` | #24917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24565, #24643, #24704 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24722, #24895 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24521 `Ba <- (Al<=0.1, Na<=1.5, Si<=0) [RHS<=2]` | #24758 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24531 `Ba <- (Al<=0.1, K<=0.8, Na<=1.4, Type<=3) [RHS<=2]` | #24523 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24837 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.5) [RHS<=2]` | #24524, #24525, #24529, #24627, #24635, #24678, #24690, #24691, #24706, #24731, #24740, #24789, #24790, #24819, #24843, #24848, #24868, #24870, #24885, #24886, #24887, #24908, #24910, #24911, #24931, #24934, #24958 | condizione ridondante × 20; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24898 `Ba <- (Al<=0.1, K<=0.7, Na<=1.3) [RHS<=2]` | #24530, #24533, #24534, #24893, #24897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24603 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #24532, #24601 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24536, #24889, #24890, #24891 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24604 `Ba <- (K<=0.1, Na<=1.3, Type<=2) [RHS<=2]` | #24537, #24625, #24809, #24822, #24823, #24850 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24538 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #24584 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24542, #24543, #24547, #24636, #24680, #24732, #24739, #24857, #24888, #24909, #24930, #24933 | condizione ridondante × 12 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24905 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24907 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.5, Na<=0.5) [RHS<=2]` | #24549, #24692, #24697, #24912 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24630, #24677, #24765, #24830, #24873, #24878, #24880 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24551 `Ba <- (Ca<=3, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=2]` | #24681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24605, #24669, #24688, #24694, #24717, #24825, #24865, #24913 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24718 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24557 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #24558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24563 `Ba <- (Al<=0.6, Ca<=0, Si<=1.5) [RHS<=2]` | #24946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24566 `Ba <- (Al<=0.3, K<=0.8, Na<=1.4, Si<=1.5, Type<=3) [RHS<=2]` | #24582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24568, #24578, #24580, #24589, #24590 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24703, #24769 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24661, #24683, #24710 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24755 `Ba <- (Al<=0.4, K<=1.3, Na<=0.7, Si<=0.5) [RHS<=2]` | #24571, #24793 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24572 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.5, Type<=3) [RHS<=2]` | #24581, #24585, #24791, #24794 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24752 `Ba <- (Al<=0.1, K<=1.3, Na<=0.8, Si<=0.7) [RHS<=2]` | #24573, #24712 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24775 `Ba <- (K<=1.2, Na<=0.6, Si<=1.4, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24780 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24702, #24768 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24770 `Ba <- (K<=1.3, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24715, #24772 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24779 `Ba <- (K<=1.3, Na<=0.3, Si<=1.4, Type<=4) [RHS<=2]` | #24586 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24776 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24757 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #24591, #24600, #24665, #24668, #24707, #24709, #24759, #24762, #24854, #24859 | sbilanciata × 5; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24592 `Ba <- (Al<=0.7, K<=0.8, Na<=1.5, Si<=0.4, Type<=3) [RHS<=2]` | #24593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24761 `Ba <- (Al<=0.4, K<=1.3, Na<=0.8, Si<=0.3) [RHS<=2]` | #24594 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24596, #24597 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24774 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24787 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24606, #24808, #24817, #24820 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24608, #24639, #24645 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24920 `Ba <- (K<=0.8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24638, #24644, #24725, #24798 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24611, #24728 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24729 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #24612, #24662, #24738, #24844 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24833 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1) [RHS<=2]` | #24613 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24693 `Ba <- (Al<=1.2, K<=1.2, Mg<=0.9, Na<=0.6) [RHS<=2]` | #24614, #24696, #24906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24615 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24903 `Ba <- (Al<=0.2, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24616, #24674, #24846, #24847, #24861, #24929, #24935 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24672 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24670 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24622 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #24927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24950 `Ba <- (Al<=0.2, Na<=0) [RHS<=2]` | #24624, #24659, #24821, #24845, #24866, #24938, #24941 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24872 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24628, #24646, #24827, #24874 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24629, #24631, #24829, #24834, #24864, #24875 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24647, #24828, #24876, #24879, #24882, #24959 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24654, #24783 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24781 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24656 `Ba <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=2]` | #24945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24849 `Ba <- (Al<=0.6, Ca<=3, K<=0.6, Si<=0.5) [RHS<=2]` | #24663, #24664, #24795, #24796 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24666 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24667, #24676 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24698 `Ba <- (Al<=1, K<=0.7, Si<=1.2, Type<=1) [RHS<=2]` | #24675, #24679, #24711, #24881 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24695, #24877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24700 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24746 `Ba <- (Al<=0.2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #24705, #24741, #24748 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24713, #24812, #24923, #24943 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24714 `Ba <- (Ca<=3, K<=0.5, Na<=1.5, Si<=1.5, Type<=4) [RHS<=2]` | #24716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24902, #24918 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24763, #24842, #24884, #24926 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24749, #24750 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24751 `Ba <- (Al<=0.2, K<=1.3, Na<=0.7, Si<=0.7) [RHS<=2]` | #24753, #24754, #24792 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24767 `Ba <- (K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24773 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24803 `Ba <- (K<=0.7, Si<=0.2, Type<=4) [RHS<=2]` | #24782 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24785, #24818, #24840 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24824 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24815 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #24867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24832 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24853, #24862 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24960 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #24987, #25547, #25578, #25743 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25017, #25047, #25094, #25173, #25454, #25546, #25611, #25621, #25729, #25777 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25712 `Ba <- (Al<=0.1, ID<=3, Si<=1.5) [RHS<=1]` | #24963, #25150, #25497, #25612 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25788 `Ba <- (Ca<=1, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24966, #24967, #25816 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25012, #25048, #25269 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25099, #25234, #25254, #25471, #25476, #25569, #25877 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25483 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #24971, #24973, #25141 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24996 `Ba <- (Ca<=2, ID<=15, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24972, #25118, #25245, #25264, #25423, #25538, #25694, #25699 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25112, #25115, #25248, #25886 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24976 `Ba <- (Al<=0.6, ID<=15, K<=1.3, Si<=0.9, Type<=0) [RHS<=1]` | #24978, #25157, #25715, #25716 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #25314, #25374, #25375, #25376, #25576, #25606 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #24983, #25605 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24986 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #25275, #25288, #25289, #25322, #25331, #25577, #25607, #25683, #25734, #25836, #25911, #25913, #25914 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25018, #25572 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #24990, #25249, #25291, #25490, #25493, #25776 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #25111, #25292, #25479, #25887 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25104 `Ba <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #24992, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25543 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #24993, #24994 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25085, #25126, #25127, #25279, #25284, #25285, #25302, #25309, #25516, #25517, #25603, #25720, #25726, #25728 | condizione ridondante × 16 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25002, #25013, #25014, #25058, #25199, #25207, #25215, #25237, #25265, #25267, #25270, #25271, #25379, #25402, #25440, #25561, #25633, #25634, #25671, #25723, #25758, #25759, #25768, #25769, #25822, #25823, #25844, #25856 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25623 `Ba <- (Ca<=0, Mg<=1.5, Na<=0.6) [RHS<=1]` | #24999, #25057, #25221, #25319, #25564, #25731, #25732, #25780, #25892 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #25000, #25195, #25196, #25197, #25198, #25203, #25204, #25205, #25206, #25209, #25210, #25211, #25212, #25214, #25218, #25219, #25222, #25223, #25224, #25332, #25336, #25337, #25339, #25342, #25343, #25344, #25345, #25346, #25347, #25348, #25349, #25350, #25356, #25359, #25360, #25361, #25364, #25380, #25386, #25389, #25391, #25392, #25393, #25394, #25397, #25407, #25408, #25409, #25410, #25411, #25414, #25429, #25434, #25435, #25437, #25450, #25562, #25563, #25595, #25596, #25597, #25641, #25644, #25645, #25646, #25648, #25649, #25662, #25663, #25664, #25665, #25666, #25672, #25673, #25765, #25766, #25770, #25771, #25772, #25778, #25779, #25783, #25813 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25749, #25796, #25797, #25860, #25861, #25862 | condizione ridondante × 15; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25004, #25863 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25529 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25688 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #25007, #25060, #25239, #25690, #25881 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25618 `Ba <- (Al<=1.3, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25008, #25009, #25134, #25422, #25530, #25542, #25614, #25616, #25678, #25692, #25693, #25697, #25698 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25420 `Ba <- (Ca<=2, ID<=15, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25687, #25691, #25695 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25019, #25020, #25083, #25817, #25832 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25158, #25428, #25853 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427, #25685 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25028 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #25161, #25301, #25897 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25315 `Ba <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25030, #25444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25786 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25033, #25036, #25318 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25035 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #25122, #25703, #25814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25039 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25461 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043, #25320, #25448 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25044, #25088, #25089, #25090, #25124, #25167, #25168, #25180, #25433, #25462, #25464, #25525, #25661, #25902, #25903, #25939, #25940 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25046 `Ba <- (Al<=0, Ca<=0, Si<=0.2) [RHS<=1]` | #25120, #25153, #25186, #25201, #25208, #25216, #25238, #25266, #25297, #25401, #25416, #25439, #25509, #25670, #25756, #25760, #25843, #25859, #25896 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25049 `Ba <- (Ca<=2, K<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #25300 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25193 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #25050, #25357, #25358, #25365, #25419, #25527, #25675, #25792, #25795 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25523, #25574 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25524 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25164, #25165, #25177, #25575 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25233, #25470, #25492, #25689, #25775, #25879 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25475 `Ba <- (Al<=0.7, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25061, #25062, #25063, #25478 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25065, #25067, #25128, #25154, #25873, #25876 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25066, #25868, #25875 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25068, #25244, #25262, #25544, #25554, #25700 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25617 `Ba <- (Al<=1.3, ID<=15, K<=0.7, Na<=0.1) [RHS<=1]` | #25069, #25487 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25804 `Ba <- (ID<=10, K<=1.3, Na<=0.8, Si<=0.2) [RHS<=1]` | #25070 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25937 `Ba <- (Al<=1, K<=0.8, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25287, #25304, #25305, #25306, #25930, #25935, #25936 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25584 `Ba <- (Al<=1.3, K<=1.1, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25074 `Ba <- (Al<=1, K<=1.3, Na<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #25230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25600 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #25076, #25077, #25082, #25125, #25636, #25725 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25589 `Ba <- (Al<=0.8, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25078, #25081, #25354, #25582, #25587 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25084, #25226, #25227 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25091, #25092 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25467, #25705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #25473, #25878 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25498 `Ba <- (Al<=0.8, Ca<=4, ID<=4, Na<=0.4) [RHS<=1]` | #25101, #25151, #25469 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25103, #25250, #25491, #25888 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25613 `Ba <- (Al<=0.2, ID<=15, K<=0.7, Na<=0.3) [RHS<=1]` | #25105, #25106, #25240, #25484 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25135, #25481 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25615 `Ba <- (Al<=0.1, ID<=11, K<=0.7, Na<=0.5) [RHS<=1]` | #25109, #25110, #25242, #25482, #25680, #25874 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25848 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #25123, #25405, #25519, #25520, #25521, #25522, #25526, #25790, #25791 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25424, #25808 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25274 `Ba <- (K<=0.4, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25282, #25290, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25148, #25800, #25801 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25149, #25369, #25510, #25513, #25714, #25854, #25857, #25858, #25884 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25261 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.2) [RHS<=1]` | #25152, #25505, #25531 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25501 `Ba <- (Al<=0.7, Ca<=1, ID<=13, Si<=0.4) [RHS<=1]` | #25155, #25246, #25256, #25268 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25156, #25252, #25514 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25934 `Ba <- (Al<=1, K<=1.2, Mg<=0, Si<=1.3, Type<=0) [RHS<=1]` | #25159, #25278, #25303 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25793 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #25160, #25162 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25810 `Ba <- (Ca<=2, K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25166, #25176, #25181, #25183 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25169, #25172, #25192, #25326, #25418, #25904 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25188, #25190 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25191, #25225 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25591 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #25194, #25762 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25894 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #25200, #25213, #25334, #25406 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25220 `Ba <- (Al<=0.7, Ca<=0, Na<=0.8, Si<=0.8) [RHS<=1]` | #25317, #25333, #25338, #25340, #25341, #25351, #25352, #25353, #25355, #25362, #25363, #25381, #25382, #25383, #25384, #25385, #25387, #25388, #25390, #25395, #25396, #25399, #25400, #25403, #25412, #25413, #25415, #25431, #25436, #25441, #25449, #25451 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25231 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25818 `Ba <- (Al<=0.4, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25232, #25313, #25625, #25730 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25371 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1, Si<=1.5) [RHS<=1]` | #25235, #25373, #25629 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25251, #25515 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25243, #25247, #25370, #25372, #25485 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25837 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25253, #25500, #25849 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25257, #25494, #25496, #25610, #25742 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25567, #25807, #25880 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25263, #25532 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25803 `Ba <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25296 `Ba <- (Ca<=0, ID<=15, Si<=0.5) [RHS<=1]` | #25398, #25404, #25438, #25499, #25507, #25508, #25608, #25655, #25657, #25755, #25757, #25767, #25773, #25782, #25785, #25798, #25841, #25866, #25919 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25298 `Ba <- (Al<=0, Mg<=1.5, Type<=0) [RHS<=1]` | #25819 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25328, #25445, #25463, #25553, #25588, #25761, #25834, #25906 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330, #25910 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25366, #25528, #25799, #25867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25430 `Ba <- (Al<=0.6, Ca<=0, K<=0.6, Si<=0.5, Type<=3) [RHS<=1]` | #25637, #25638, #25639, #25640, #25642, #25643, #25647, #25650, #25651, #25652, #25653, #25654, #25656, #25658, #25659, #25660, #25667, #25668, #25669, #25674 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #25750 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #25432 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25781, #25821, #25845 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25865 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25466, #25604, #25609 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25502, #25850 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25559, #25805 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25706, #25852 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25789 `Ba <- (Ca<=0, Na<=0.7, Si<=1.5, Type<=3) [RHS<=1]` | #25518 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25545 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #25565, #25566, #25885 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25571 `Ba <- (Al<=0.4, K<=1.3, Na<=0.6, Si<=0.2) [RHS<=1]` | #25898, #25901 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25677 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #25592, #25593, #25738, #25764, #25794, #25846, #25893, #25895, #25925 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25869, #25870 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25735 `Ba <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=1]` | #25915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25840 `Ba <- (Ca<=1, ID<=15, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25739 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25820 `Ba <- (Al<=0.1, Ca<=4, K<=0.2, Type<=0) [RHS<=1]` | #25926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25927 `Ba <- (Al<=0.6, K<=1.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #25950, #25961, #25967, #25977, #25984, #25986, #25997, #25999, #26001, #26007, #26031, #26043, #26045, #26047, #26056, #26075, #26087, #26104, #26119, #26124, #26129, #26141, #26151, #26178, #26181, #26186, #26191, #26198, #26201, #26204, #26235, #26241, #26247, #26254, #26263 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25990, #25991, #26020, #26022, #26035, #26037, #26053, #26064, #26131, #26187, #26218, #26221, #26224 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25946 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #26072, #26076, #26096 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26193 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #25947, #25955, #25964, #25965, #25975, #25978, #25982, #25985, #25987, #25989, #25992, #25993, #25995, #25996, #25998, #26000, #26002, #26006, #26008, #26009, #26017, #26025, #26042, #26044, #26046, #26050, #26069, #26070, #26079, #26089, #26113, #26116, #26122, #26125, #26140, #26144, #26175, #26177, #26180, #26182, #26190, #26199, #26202, #26205, #26219, #26220, #26222, #26225, #26226, #26227, #26239, #26246, #26253, #26256, #26258, #26268, #26270 | condizione ridondante × 57 |
| RHS=Ba, soglia 0 | #26242 `Ba <- (Al<=0.3, ID<=13, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948, #25949, #26240, #26243 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #25951, #26055, #26058, #26061, #26159, #26249, #26264 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26102 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Na<=0.8, Si<=0.1) [RHS<=0]` | #25952, #26028, #26034, #26054, #26057, #26060, #26105, #26158 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26027, #26030, #26032, #26040, #26100, #26106, #26231 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ba, soglia 0 | #25954 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #25957, #25959, #25974, #25983, #26005, #26021, #26023, #26036, #26038, #26039, #26063, #26065, #26067, #26074, #26108, #26109, #26110, #26111, #26132, #26136, #26162, #26163, #26164, #26165, #26166, #26168, #26169, #26170, #26184, #26185, #26188, #26189, #26207, #26208, #26216, #26223, #26230, #26234, #26236, #26261, #26265, #26266 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25973, #26082, #26090, #26091, #26097, #26098, #26133, #26137, #26150, #26192, #26211, #26214 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #25988, #26003, #26052, #26152, #26154, #26228, #26229, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #25969, #26010, #26115, #26117, #26118, #26126, #26130, #26146 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #25979, #26081, #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26019, #26033, #26049, #26051, #26073, #26086, #26095, #26114, #26121, #26139, #26143, #26174, #26238 | condizione ridondante × 13 |
| RHS=Ba, soglia 0 | #26271 `Ba <- (Al<=0.1, ID<=14, K<=0, Type<=0) [RHS<=0]` | #26024, #26048, #26066, #26094, #26155, #26161, #26171, #26267 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26026, #26059, #26099, #26157 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26029 `Ba <- (Al<=0.3, ID<=9, K<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26103, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26112 `Ba <- (Ca<=2, ID<=1, Na<=0, Si<=0.2) [RHS<=0]` | #26062, #26077, #26088, #26120, #26138, #26142, #26153, #26176, #26179, #26195, #26200, #26203, #26217, #26257, #26259 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #26262 `Ba <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26080 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #26127, #26128, #26145 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26206 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #26196, #26197, #26210 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26250 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #26251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26281 `Fe <- (Type<=15) [RHS<=1]` | #26273, #26275, #26276, #26277, #26278, #26279 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26469, #26470 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26588 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26400 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26326 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #26295, #26331 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26587 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26397 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26415, #26593 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26558 `Fe <- (Al<=0.2, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=0]` | #26303, #26406 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26338, #26513, #26515 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26516 `Fe <- (ID<=8, Mg<=0.5, Na<=1.5) [RHS<=0]` | #26305, #26391, #26498, #26500, #26613 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26309, #26310, #26615 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26459 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #26311, #26551 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26313 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #26314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26327 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #26315, #26332 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #26328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26352 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26329, #26414, #26417, #26446, #26447, #26466, #26523, #26528, #26561 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26335 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26336 `Fe <- (K<=0.1, Na<=1.5, Type<=2) [RHS<=0]` | #26473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26395, #26430 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26339 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26346, #26471, #26496, #26556 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26557 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #26347, #26348, #26546, #26547, #26555 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26428 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #26350, #26431, #26582 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26578 `Fe <- (Al<=0.5, ID<=15, K<=0.7, Si<=0.4) [RHS<=0]` | #26351, #26427 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26353, #26356, #26376, #26505, #26506, #26507, #26531, #26568, #26589, #26592 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26359 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=1.5) [RHS<=0]` | #26360, #26527 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26434 `Fe <- (Al<=0.3, Ca<=0, ID<=9, Si<=1.5) [RHS<=0]` | #26363 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26365 `Fe <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.4) [RHS<=0]` | #26549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26370 `Fe <- (Ca<=2, ID<=9, Na<=0.8, Si<=0.7) [RHS<=0]` | #26367, #26518 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26565 `Fe <- (Mg<=1.5, Na<=1.1, Si<=0.4, Type<=2) [RHS<=0]` | #26373, #26564 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26377 `Fe <- (Al<=0.5, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26526 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26386, #26560, #26590, #26591 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26387, #26388, #26390, #26416, #26483, #26525, #26532, #26567 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26481, #26566, #26571 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26441 `Fe <- (Na<=0, Si<=1.5, Type<=1) [RHS<=0]` | #26405, #26437, #26497 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26425 `Fe <- (Al<=0.2, K<=0.7, Type<=1) [RHS<=0]` | #26419 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26421 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #26573 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26577 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26542 `Fe <- (Ca<=1, ID<=5, K<=0.7) [RHS<=0]` | #26432, #26544 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26545 `Fe <- (Ca<=2, ID<=4, Type<=0) [RHS<=0]` | #26433, #26543, #26605 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26520 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26450 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #26448, #26559, #26597 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26451, #26614 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548, #26575 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26553, #26581 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26462, #26552, #26580 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26460 `Fe <- (ID<=9, K<=0.7, Mg<=1.5, Na<=1.2) [RHS<=0]` | #26461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26603 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26485 `Fe <- (Al<=0.3, ID<=7, Si<=1.5) [RHS<=0]` | #26583 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26550 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26626 `Type <- (Ba<=15) [RHS<=6]` | #26619, #26621, #26623, #26624, #26625 | sbilanciata × 5 |
| RHS=Type, soglia 6 | #26620 `Type <- (Na<=1.5) [RHS<=6]` | #26622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638, #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26639, #26640, #26642, #26643, #26645 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26636 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #26631, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #26654 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #26662, #26665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 3 | #26671 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #26667 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26691, #26696, #26700, #26701, #26712, #26713, #26715, #26725, #26727, #26728, #26730, #26732, #26735, #26747, #26760, #26766, #26769, #26770, #26772 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26707 `Type <- (Ca<=0, ID<=15, Si<=0.9) [RHS<=2]` | #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26709 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #26757 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26764, #26765 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26726, #26749 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26943 `Type <- (ID<=3, Mg<=1.5, Si<=1.4) [RHS<=1]` | #26774, #26775, #26845, #26898, #26899, #26921, #26939, #26961, #27018 | sbilanciata × 9 |
| RHS=Type, soglia 1 | #27099 `Type <- (ID<=7, Na<=0.5, Si<=1.4) [RHS<=1]` | #26776, #26806, #26812, #26820, #26830, #26853, #26924, #26965, #26981, #27000, #27007, #27072, #27085 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Type, soglia 1 | #27089 `Type <- (ID<=8, Na<=0.3, Si<=1.4) [RHS<=1]` | #26777, #26966, #26982, #27073 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26778, #26972 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26779, #26798, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Type, soglia 1 | #27075 `Type <- (Ca<=2, ID<=3, Na<=0.8) [RHS<=1]` | #26780, #26838, #26963, #26968, #26983, #26995, #27006, #27033, #27098 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #27059 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26904, #27060, #27082, #27084 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26801, #26969, #26973, #26984, #26999, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26789, #26790, #26813, #26815, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26909, #26920, #26929, #26933, #26935, #26941, #26942, #26947, #26948, #26949, #26954, #27012, #27015, #27016, #27026 | condizione ridondante × 25; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #27020, #27106 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #27061, #27105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26795 `Type <- (Al<=0.7, ID<=15, Mg<=1.4, Na<=0.8, Si<=0.9) [RHS<=1]` | #26796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26912 `Type <- (ID<=1, Mg<=1) [RHS<=1]` | #26797, #26804, #26850, #26885, #27050 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26937 `Type <- (Ca<=0, ID<=15, Mg<=0.5) [RHS<=1]` | #26799, #26814, #26974, #26977, #27001, #27010, #27013, #27014, #27111 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26859, #27086 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26809, #26811 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26817, #26856, #26931 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26936 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #27092 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #26818, #26900, #26944, #26997, #27079, #27081, #27102 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045, #27046 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26835, #26878, #26958, #27031 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901, #26902 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26905, #26975, #27003, #27005, #27029, #27040, #27087, #27108 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #27043 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26848, #26852, #26875, #26938, #26951, #26959, #26994, #27022, #27024, #27056, #27076, #27101 | condizione ridondante × 12 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26860, #26870, #26986, #27017 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #27038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26864 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.5) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26987 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26927 `Type <- (Al<=0.5, ID<=14, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26872, #26991, #26992, #26993, #27062 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26873 `Type <- (Al<=0.4, Ca<=1, ID<=15, K<=0.1, Na<=0.5) [RHS<=1]` | #26887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26874 `Type <- (Ca<=2, Fe<=0, ID<=15, K<=0.1, Mg<=1.4) [RHS<=1]` | #27019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27055 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #26886 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26891, #26892 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #27100, #27107 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27069, #27070 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26914 `Type <- (Fe<=0, ID<=14, K<=0.1, Mg<=1.4) [RHS<=1]` | #26915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26930, #26989 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26932, #27021 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26957 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #26971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27103 `Type <- (Al<=0.4, Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #26990, #27028 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27080 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #26996, #27004 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27066 `Type <- (Al<=0.5, Fe<=0, ID<=14, Mg<=1.4) [RHS<=1]` | #27067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27436 `Type <- (Ca<=2, ID<=1, Na<=0.7) [RHS<=0]` | #27113, #27152, #27253, #27278, #27313, #27316, #27325, #27336, #27402, #27423 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27114, #27279, #27437 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27317, #27412, #27438 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27318, #27413, #27439 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27404 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #27118, #27164, #27172, #27174, #27175, #27190, #27191, #27192, #27223, #27224, #27237, #27300, #27403, #27421 | condizione ridondante × 14 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27320, #27326, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27123, #27242 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27121 `Type <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #27287 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27157, #27268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27319 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #27130, #27135, #27145, #27180, #27264, #27275, #27352 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27156, #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27133 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27141, #27147, #27148, #27158, #27159, #27165, #27256, #27269, #27276, #27311, #27391 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160, #27274 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27187, #27389 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27153, #27155, #27254, #27255, #27335 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27154 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27228 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27163, #27378, #27417, #27420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27307, #27309, #27387, #27388 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27197 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27428, #27430, #27431 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27271 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27321 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #27346, #27392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27367 `Type <- (Al<=0.3, ID<=8, Mg<=0.2, Si<=0) [RHS<=0]` | #27398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27379, #27380 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27425, #27426, #27427, #27429 | condizione ridondante × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16488 | `Ca <- (K<=1.5) [RHS<=10]` | 2262 |
| 16490 | `Ca <- (Type<=4) [RHS<=10]` | 1832 |

Copertura: Cov(A→B) = 79.93%, Cov(B→A) = 97.94%; il minimo è 79.93%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 13004 regole riduce il termine quadratico di circa **4.5 volte** ((27445/13004)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6400 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_2/soglia_15/rfd_potate_glass_107_2_soglia_15.csv`
