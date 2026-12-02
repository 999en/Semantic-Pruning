# Potatura semantica delle RFD — glass_43_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_43_2.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 10956 |
| RFD rimosse | 16489 |
| Riduzione | 60.1% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 10956 |
| Cluster con più di una RFD | 2666 |
| Cluster da una sola RFD | 8290 |
| RFD con donor set vuoto (non fuse) | 7391 |
| Stima del fattore quadratico (iniziali/finali)^2 | 6.28x |

## Lettura del risultato

La riduzione è 60.1% (16489 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2666 cluster fusi la copertura reciproca minima è 0.7013, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 7 regole; rappresentante scelta: #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 24580 | `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.6, Type<=4) [RHS<=2]` | 5 | 258 | 0.6966 | 0.1183 | sbilanciata (somma distanze 0.6966 contro 0.4904) |
| 24663 | `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | 5 | 281 | 0.4904 | 0.0000 | **rappresentante** |
| 24795 | `Ba <- (Al<=0.4, Ca<=2, K<=0.8, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | 6 | 279 | 0.4904 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #24795 ha 6 attributi LHS contro 5 di #24663, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 152 regole; rappresentante scelta: #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 18172 | `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | 4 | 302 | 22.7836 | 0.1293 | sbilanciata (somma distanze 22.7836 contro 19.1410) |
| 18333 | `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.6) [RHS<=3]` | 4 | 207 | 27.2428 | 0.1491 | sbilanciata (somma distanze 27.2428 contro 19.1410) |
| 18803 | `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | 4 | 251 | 19.9040 | 0.0797 | sbilanciata (somma distanze 19.9040 contro 19.1410) |
| 18828 | `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | 4 | 231 | 19.1410 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #18828 ha la somma di distanze minima (19.1410). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #18333 (27.2428). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #349 `Na <- (Al<=1, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #12, #14, #105 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #16 `Na <- (ID<=5, Si<=0.1) [RHS<=1.5]` | #185, #218, #290, #292, #357 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #32, #33, #38, #237, #239, #321, #374, #380 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #36 `Na <- (Al<=1.2, Ca<=1, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #88 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #39, #40, #41, #42, #44, #136, #138, #140, #201, #269, #278 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #43, #51 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #46, #173, #178, #256, #258, #259, #273, #274, #286 | condizione ridondante × 9 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #338, #373 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #53 `Na <- (ID<=1, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #54, #221 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #56, #57, #62, #65, #66, #67, #75, #85, #106, #109, #121, #123, #124, #130, #188, #210, #301, #302, #304, #305, #307, #309, #361 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #68, #71, #114, #115, #318 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #89, #147, #308 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #94 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #157, #265, #267, #372 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #242, #243, #291, #340, #356 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #370 `Na <- (Al<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #103, #131, #137, #266, #358 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #134, #135, #167, #270, #277 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #172 `Na <- (Al<=0.4, Ca<=1, ID<=4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #139 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #149 `Na <- (Ca<=1, Fe<=0, ID<=7, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #230 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #151 `Na <- (Al<=0.4, Ca<=1, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #244, #284, #285 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #162 `Na <- (Al<=0.3, Ca<=1, ID<=11, Mg<=1.3, Si<=0.8) [RHS<=1.5]` | #153, #159, #174, #276 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #160, #161, #264, #336 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #164, #165, #170, #177, #204, #245, #247, #249, #250 | condizione ridondante × 10 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253, #350 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #169, #347, #348 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257, #272 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #252, #254, #268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #217 `Na <- (Al<=0.3, K<=0, Si<=0) [RHS<=1.5]` | #298 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #224 `Na <- (Al<=0.9, Ca<=1, Fe<=0, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #241, #343 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #337 `Na <- (Al<=0.3, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #261, #335, #345 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #327 `Na <- (Ca<=1, ID<=3, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #371 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #541, #553, #674 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #599 `Na <- (Al<=0, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=1.4]` | #393, #396, #418, #422, #548, #556, #621, #654, #681, #686 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #405, #688, #697 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #407, #409, #410, #414, #440, #442, #446, #448, #474, #476, #477, #487, #488, #492, #494, #495, #496 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #447, #561, #562, #563, #612, #613, #622 | condizione ridondante × 9 |
| RHS=Na, soglia 1.4 | #456 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #411, #486 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #471, #526, #598, #600, #626, #642 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #443, #445, #463, #510, #559 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490, #544, #558, #644, #645 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #439, #475, #481 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #453 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.8) [RHS<=1.4]` | #441, #451, #493 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #444, #454, #455, #542, #554 | sbilanciata × 5 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #468, #601, #665, #666, #694 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #479, #540, #547, #568, #617, #618, #634, #635, #680 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #514, #575, #690 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #516, #533, #539, #574, #576, #578, #579, #582 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #519, #524, #577, #587, #604, #663, #664, #699 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #584 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=1) [RHS<=1.4]` | #528 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #698 `Na <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.4]` | #535 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #625 `Na <- (Al<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #549, #627, #628, #653, #682 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #560 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.4]` | #624 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #606, #701 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #671 `Na <- (Ca<=2, K<=0, Si<=0) [RHS<=1.4]` | #567, #588 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #573 `Na <- (Al<=0.8, Ca<=2, K<=0, Mg<=0) [RHS<=1.4]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #696 `Na <- (Al<=0.8, K<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1.4]` | #581, #585, #703 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #695, #700 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #727 `Na <- (Al<=0, Ca<=4, Mg<=0, Type<=0) [RHS<=1.3]` | #711, #728, #918, #1034 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #718 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.3, Si<=0.7, Type<=0) [RHS<=1.3]` | #770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #800 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #719, #726, #743, #783, #785, #837, #839, #848, #870 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #721, #722, #739, #741, #749, #750 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #723, #787 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #954 `Na <- (Al<=0.8, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #724, #847, #852, #938, #947, #979, #980, #1005 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #725 `Na <- (ID<=8, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.3]` | #755, #849 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #920, #1033 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747, #748, #831, #850 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #752, #836, #845 | sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #915 `Na <- (Al<=0.1, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #753, #774, #851, #941, #942, #943, #945 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #761, #1008, #1021, #1032 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #763, #809 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #798, #853, #929, #961, #968, #988, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #766 `Na <- (Ba<=0, Ca<=2, K<=0, Si<=0) [RHS<=1.3]` | #799, #856, #874, #909, #930, #949, #962, #990 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #778, #780 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #825, #827, #835, #869, #939, #977, #1004 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #838 `Na <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #782 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #786 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #901, #1015, #1030 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #795 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #801 `Na <- (ID<=8, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802, #1007, #1026 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #803, #804, #805, #807, #816, #876, #877, #878, #887, #892, #893, #894, #899 | condizione ridondante × 13 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #808, #813, #815, #819 | sbilanciata × 4 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #812, #823 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #814, #820, #821 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #818, #1022, #1036 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #826, #867, #868, #946 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #828, #830, #833, #989, #1023 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #855, #903, #904, #926, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #937 `Na <- (Al<=0.4, K<=0.1, Mg<=0, Si<=0.2) [RHS<=1.3]` | #885, #1035 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1029 `Na <- (Al<=0.7, K<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1.3]` | #889, #1039 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #992, #1020, #1025 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917, #966 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #922, #950 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #951 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #955, #1027 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1011 `Na <- (Al<=0.1, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #1009, #1028 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1289 `Na <- (Al<=0, Ca<=3, ID<=15, Mg<=0.3) [RHS<=1.2]` | #1050, #1052, #1053, #1057, #1058, #1066, #1067, #1068, #1154, #1155, #1160, #1189, #1190, #1342 | condizione ridondante × 14 |
| RHS=Na, soglia 1.2 | #1274 `Na <- (Al<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1.2]` | #1056, #1292 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1152 `Na <- (Al<=0.8, ID<=15, K<=0, Mg<=0, Si<=0.6) [RHS<=1.2]` | #1062, #1063, #1124, #1126 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1185 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #1064, #1076, #1100, #1101, #1144, #1169, #1307 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1080 `Na <- (ID<=1, K<=0.4, Mg<=0, Si<=1) [RHS<=1.2]` | #1065, #1082, #1083, #1174, #1214, #1225, #1230, #1232, #1248, #1258, #1262, #1265 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1191, #1244, #1257, #1276, #1344, #1345 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1181, #1188, #1293 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1073, #1074, #1104, #1156, #1157, #1183, #1298, #1311, #1312 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1087, #1091, #1107, #1182, #1228, #1259, #1306, #1332 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1079, #1267 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1105, #1118, #1119, #1148, #1168, #1295, #1330, #1331 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1099, #1173, #1254, #1260 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1245, #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1108, #1110, #1207, #1212, #1233, #1278 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1163, #1192, #1220, #1222, #1224, #1271, #1297, #1333, #1340, #1347, #1349, #1350, #1351 | condizione ridondante × 13 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1273 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1162 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1127, #1128 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1199, #1318, #1320, #1338, #1353 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1143 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #1200, #1201, #1210, #1236, #1277, #1319, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1205, #1352 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1213, #1243, #1261, #1343 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1266 `Na <- (Al<=0.2, ID<=15, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1223, #1249, #1255, #1270, #1272 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322, #1337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1336 `Na <- (Al<=0, K<=0.1, Si<=0.4, Type<=1) [RHS<=1.2]` | #1317, #1355 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1357, #1358, #1360, #1361, #1363, #1414, #1421, #1422, #1423, #1442, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1366 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #1403, #1470, #1473 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #1368 `Na <- (Al<=0, Ca<=2, K<=0.5, Si<=0.1) [RHS<=1.1]` | #1375, #1376, #1379, #1382, #1386, #1402, #1456, #1458, #1472 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1409, #1410, #1446, #1447, #1449, #1451 | sbilanciata × 6 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1415, #1444 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1448 `Na <- (Al<=0.8, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1373, #1408 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1391 `Na <- (Al<=0.3, Mg<=1.3, Si<=0, Type<=0) [RHS<=1.1]` | #1393, #1435, #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1392, #1464 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1463 `Na <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=1.1]` | #1395, #1429, #1441, #1479 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1500, #1518, #1520, #1540 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1495, #1496, #1497, #1502, #1514, #1515, #1522, #1531, #1533, #1537, #1538, #1541 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1508 `Na <- (K<=0, Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #1506, #1512 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1509 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #1507 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1556 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1560, #1564, #1584, #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1579, #1592, #1608 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | sbilanciata × 4 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1594 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1611 `Na <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=0.9]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1651 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #1615, #1619 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1621, #1631, #1646 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656, #1660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1626 `Na <- (Al<=0.4, Ba<=0, K<=0, Si<=0, Type<=0) [RHS<=0.8]` | #1659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #1697 `Na <- (Al<=0.4, K<=0, Mg<=0.1, Si<=0, Type<=0) [RHS<=0.7]` | #1675 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1680, #1685 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711, #1717 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.5 | #1769 `Na <- (Al<=0.1, ID<=11, K<=1.3, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2006 `Mg <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1826, #1843, #1855, #1859, #1887, #1890, #1893, #1914, #1916, #2009, #2012, #2100, #2103 | condizione ridondante × 13 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1915, #2013, #2052, #2069, #2127 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1947 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.5, Si<=0.8) [RHS<=1.5]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1880 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Si<=0.4, Type<=1) [RHS<=1.5]` | #1831, #1834, #1881, #1883, #1989, #1992, #2028, #2029, #2055, #2056, #2059 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #1952 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #1832, #1965, #1972, #1994, #2030, #2082, #2088, #2095 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1833, #1877, #1971, #2027 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #1841, #1874 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1837 `Mg <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.2, Type<=5) [RHS<=1.5]` | #1977, #1981, #2057, #2079, #2080, #2081, #2093, #2134 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #1842, #1878, #1882, #1898, #2026, #2033, #2036, #2073, #2074, #2099, #2109, #2137 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1840, #1873, #1879, #1967, #2075, #2084 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2022, #2031, #2077, #2078, #2085, #2089, #2090, #2091, #2096 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #1860, #2016, #2070 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1862, #1865, #1920, #1921, #1922, #1923, #1962, #1969, #1996, #2005, #2007, #2015, #2023, #2035, #2038, #2044, #2049, #2061, #2097 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 1.5 | #1869 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2076 `Mg <- (Al<=0.6, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.5]` | #1871, #2105, #2106, #2107, #2108, #2114, #2115 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1885, #2102, #2125 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1953, #1959, #2086, #2138 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1899 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1958, #1966, #2118, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1901 `Mg <- (Al<=0.5, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.5]` | #1955, #1986, #1995, #2000, #2021, #2087, #2139, #2146 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1960, #1961, #1988, #1990, #2054 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1913 `Mg <- (Al<=0.2, Ca<=0, ID<=4, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #1917, #1935, #1941, #2072, #2083 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1918, #2063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1924, #1932, #1936, #1943 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1926, #2064 | sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1933, #1944 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2025, #2101, #2116 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #2113 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1940 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=4, Na<=1.5, Si<=0.2) [RHS<=1.5]` | #2071 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1974 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1954, #1956, #1984, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1963 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1976, #1983, #1991 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2018 `Mg <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.2) [RHS<=1.5]` | #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2173, #2188, #2218, #2221, #2229, #2244, #2280 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2148, #2177, #2178, #2228, #2252, #2261, #2284 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149, #2150, #2263, #2265 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2194 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2212 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2154, #2171, #2190, #2193, #2213, #2247, #2257 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2273 `Mg <- (ID<=2, K<=0.1, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2166, #2192 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2210 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2183 `Mg <- (Al<=0.1, Ca<=0, ID<=14, Na<=1, Si<=1.1) [RHS<=1.4]` | #2250 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2204 `Mg <- (Al<=1, Ca<=0, K<=0.2, Na<=0.4, Si<=0.2) [RHS<=1.4]` | #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2216 `Mg <- (Al<=0.7, ID<=2, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #2274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2298 `Mg <- (Al<=0.1, ID<=15, Na<=0) [RHS<=1.3]` | #2317, #2337, #2355, #2359, #2380, #2381, #2382, #2421, #2424, #2448, #2452, #2475, #2484, #2520, #2523, #2537, #2544, #2589 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2481, #2494, #2534 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2300, #2302, #2435, #2465, #2514, #2516, #2626 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2301, #2305, #2368, #2409, #2436, #2440, #2513, #2568, #2572 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2414 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.5, Si<=0.9) [RHS<=1.3]` | #2303 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2306 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2459 `Mg <- (Al<=0.5, Ca<=1, Na<=0, Si<=0.8, Type<=3) [RHS<=1.3]` | #2307, #2309, #2470, #2518, #2519, #2547, #2548, #2549 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2312 `Mg <- (Al<=0.3, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2308, #2447, #2453, #2517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2319 `Mg <- (Al<=0, K<=0, Na<=0.4, Type<=2) [RHS<=1.3]` | #2318, #2354, #2438, #2445, #2462, #2594 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2434, #2444, #2541 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2485, #2621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2340, #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2335, #2411, #2420, #2422, #2439, #2463, #2478, #2566, #2604, #2605 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466, #2476 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2357, #2406, #2449, #2458, #2472, #2473, #2588 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2349 `Mg <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.3]` | #2351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2467, #2474, #2499 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2374 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.1, Si<=1) [RHS<=1.3]` | #2379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2375 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2377, #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2398 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2384 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2391 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2590 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2395, #2535, #2551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2401, #2486, #2507 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2430 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1.3]` | #2432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2487 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.9) [RHS<=1.3]` | #2479, #2480, #2493, #2503, #2557, #2610, #2611, #2612 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2508 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #2515 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2539 `Mg <- (Al<=0.6, Ca<=0, K<=0.3, Na<=0.2, Si<=0.5, Type<=4) [RHS<=1.3]` | #2543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2634, #2644, #2657, #2659, #2660, #2662, #2677, #2720, #2736, #2739 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2646 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2638, #2639, #2680, #2684, #2685, #2693, #2716, #2717, #2741, #2747 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.2 | #2663 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2637, #2679, #2692, #2714 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.2 | #2738 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #2642, #2665, #2725, #2729 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2737 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #2643, #2645, #2723, #2727, #2734, #2735, #2744 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #2655 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #2666, #2667, #2668, #2678, #2711, #2712 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #2661 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.2]` | #2689 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2702, #2710 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2726 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4, Si<=1.3) [RHS<=1.2]` | #2686, #2687, #2688, #2690, #2691, #2730 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2706 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=2) [RHS<=1.2]` | #2707, #2713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2797 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1, Type<=4) [RHS<=1.1]` | #2748, #2754, #2823, #2831, #2833 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2749, #2751, #2753, #2776, #2778, #2783, #2796, #2820, #2835, #2855, #2857 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.1 | #2798 `Mg <- (Al<=0.2, Ca<=0, Na<=0.3, Si<=0.9, Type<=4) [RHS<=1.1]` | #2750, #2800 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2762 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #2789, #2795, #2801, #2814, #2847, #2870 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2771, #2777, #2781, #2786, #2818, #2822, #2844, #2845, #2846, #2851, #2856 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2768, #2850 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2824, #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2852 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2869 `Mg <- (Ca<=0, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1.1]` | #2799, #2803, #2813 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2880 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #2805, #2807, #2871 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2817 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #2827, #2828, #2830 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2885 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #2979 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2989 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2887, #2934, #2936, #2946, #2997, #3010, #3050, #3060, #3061, #3069, #3071, #3073, #3105, #3112, #3117 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2966 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #2888, #2891, #3063 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2902 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #2904, #2958, #2990, #2991, #3006, #3007, #3008, #3033, #3034, #3039, #3043, #3044 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2903 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #2998, #3004, #3009, #3048, #3049 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #2910 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #3054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2919 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #2956, #2970, #2971, #2983, #2986, #2988, #3038, #3040, #3041, #3099 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2922 `Mg <- (Al<=0.5, Ca<=0, ID<=13, Na<=0.6, Si<=1.1) [RHS<=1]` | #2924, #2925, #2928, #2930, #2935, #2937, #2996, #3001, #3024, #3025, #3026, #3053, #3072 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2972 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2985 `Mg <- (Ca<=0, K<=0.4, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #3036 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3070 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #3005 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3019 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Na<=0.7) [RHS<=1]` | #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3299 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3124, #3328, #3392 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3365 `Mg <- (Al<=0, ID<=15, K<=0, Na<=1) [RHS<=0.9]` | #3140, #3189, #3210, #3261, #3403, #3464, #3478, #3480 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3184 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152, #3169 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3153 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #3235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3154, #3155, #3221, #3222, #3242, #3324, #3343 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3240, #3311, #3314 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3217, #3238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3197 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.2) [RHS<=0.9]` | #3269, #3270, #3274, #3275, #3280, #3282, #3286, #3325, #3327, #3389, #3398 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.9 | #3206 `Mg <- (Al<=0.8, Ca<=0, ID<=10, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3207, #3208, #3209, #3211, #3213, #3214, #3227, #3248, #3249, #3250, #3251, #3254, #3255, #3369, #3371, #3372, #3373, #3374, #3375, #3378, #3402, #3419, #3422, #3445, #3479 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3237, #3460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3268 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=0.4, Si<=0.5) [RHS<=0.9]` | #3418, #3420, #3443, #3452, #3491 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3348 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3433 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #3355 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3382 `Mg <- (Al<=0.2, Ca<=1, ID<=15, K<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3390 `Mg <- (Al<=0.2, Ca<=1, K<=0.1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #3399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3507, #3591, #3647, #3656, #3674, #3680, #3741 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #3527 `Mg <- (Al<=0.1, ID<=15, K<=0.1, Na<=0) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3575 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #3530, #3576, #3707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3553 `Mg <- (Al<=0.1, Ca<=0, ID<=15, K<=0.3, Na<=1) [RHS<=0.8]` | #3531, #3532, #3533, #3534, #3535, #3538, #3540, #3541, #3542, #3543, #3545, #3547, #3548, #3554, #3562, #3596, #3597, #3598, #3599, #3600, #3601, #3602, #3635, #3640, #3645, #3660, #3661, #3662, #3664, #3667, #3668 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.8 | #3624 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #3694 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3681 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3727 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3717 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #3743, #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #3737 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #3738, #3742 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3909 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #3758, #3770, #3771, #3772, #3774, #3776, #3777, #3778, #3779, #3785, #3787, #3790, #3791, #3792, #3795, #3818, #3819, #3827, #3828, #3835, #3838, #3839, #3844, #3845, #3847, #3860, #3861, #3862, #3865, #3866, #3867, #3868, #3879 | condizione ridondante × 33 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761, #3849, #3869, #3895 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3817, #3858, #3872, #3904 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3857 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.1) [RHS<=0.7]` | #3901, #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3888, #3898, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #3897 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #3899, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #4043 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #3930, #3934, #3935, #3937, #3938, #3941, #3942, #3944, #3953, #3954, #3960, #3965, #3966, #3968, #3970, #3975, #3985, #3993, #4013, #4029, #4030 | condizione ridondante × 21 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061, #4191 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4216 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #4074, #4075, #4080, #4082, #4083, #4092, #4099, #4104, #4106, #4107, #4110, #4114, #4116, #4117, #4129, #4130, #4133, #4134, #4135, #4140, #4147, #4150, #4151, #4152, #4159, #4162, #4163, #4166, #4183, #4184, #4185, #4186, #4187, #4196, #4217, #4222 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4112, #4123, #4234 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4220, #4229, #4232 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4313, #4339, #4375, #4388, #4389, #4403 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4373, #4386, #4387, #4397, #4398 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380, #4381 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4377 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #4399, #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4382, #4392 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4416, #4417, #4449 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #4484 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #4418, #4419, #4443, #4471, #4472 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.1 | #4565 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4674, #4709, #4737, #4764, #4786, #4791, #4821 | condizione ridondante × 7 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4710, #4766, #4782 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4654 `Al <- (Ca<=3, ID<=6, Mg<=0.6) [RHS<=1.5]` | #4595, #4597, #4629, #4652, #4711, #4716, #4738, #4740 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4599 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4596, #4628, #4799 | sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4598 `Al <- (Ca<=5, ID<=7, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #4690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4656, #4712, #4789 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4603, #4615 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4729, #4731, #4732, #4734, #4747, #4748, #4749, #4813 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4610 `Al <- (Ba<=0, Ca<=5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4621, #4622, #4697, #4790, #4798, #4823, #4825 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4623, #4682 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4625 `Al <- (Ba<=1, Ca<=3, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4753, #4756 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4695, #4755, #4816 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4812, #4830 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4634, #4810, #4811 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4636, #4793, #4829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4771 `Al <- (Ba<=1, Ca<=2, ID<=4) [RHS<=1.5]` | #4638, #4692 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4641, #4676, #4759, #4774 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4741 `Al <- (K<=0.4, Si<=1.5, Type<=0) [RHS<=1.5]` | #4640, #4668 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4643 `Al <- (ID<=15, K<=1.1, Na<=0.7, Type<=0) [RHS<=1.5]` | #4684, #4685, #4696 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4645, #4648, #4650, #4686 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4653, #4701, #4751, #4773 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4785 `Al <- (Ca<=3, ID<=4, K<=0.7) [RHS<=1.5]` | #4657, #4721, #4788 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4659 `Al <- (Ba<=1, Ca<=5, ID<=7, Na<=0.7) [RHS<=1.5]` | #4724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4664 `Al <- (Ba<=1, ID<=13, Na<=0.2) [RHS<=1.5]` | #4688 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4672 `Al <- (ID<=15, K<=1.5, Na<=0.7, Si<=1.5, Type<=0) [RHS<=1.5]` | #4735, #4739, #4770 | sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4675 `Al <- (Ca<=1, ID<=14, Si<=1) [RHS<=1.5]` | #4783, #4824 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4677 `Al <- (Ba<=0, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4803 `Al <- (Ca<=1, K<=0.5, Mg<=0.4) [RHS<=1.5]` | #4681, #4683, #4708, #4730, #4733, #4802, #4804, #4814 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4727 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4713 `Al <- (ID<=7, K<=1.5, Mg<=0.8, Na<=0.4) [RHS<=1.5]` | #4714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4719 `Al <- (Ba<=1, Ca<=5, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4736, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4723 `Al <- (Ba<=0, ID<=8, K<=0.5, Na<=1.5) [RHS<=1.5]` | #4819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780, #4822 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4852 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #4831, #4833, #4846, #4855, #4856, #4912, #4940, #4941, #4943, #4944, #4945, #4948, #4950, #4952 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4835 `Al <- (Ca<=1, Mg<=0, Si<=0.6) [RHS<=1.4]` | #4910 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4891 `Al <- (ID<=13, Mg<=0.2, Na<=0.2) [RHS<=1.4]` | #4836 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4837 `Al <- (Ca<=2, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #4839, #4884 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4840 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.3, Type<=4) [RHS<=1.4]` | #4859, #4860 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4843, #4844, #4849, #4863, #4880, #4881, #4890, #4899, #4919, #4921, #4955 | condizione ridondante × 11 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4861, #4927 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4904 `Al <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=1.4]` | #4862, #4925 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4902, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4871 `Al <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4874, #4915 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4918 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4897 `Al <- (Ba<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #4877, #4934 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4898 `Al <- (Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4885, #4920, #4929 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4888 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4903 `Al <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4935 `Al <- (Ca<=3, ID<=15, Na<=0) [RHS<=1.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4982 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #4961, #4974, #5000, #5041, #5046, #5064, #5080, #5082 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #5061 `Al <- (Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.3]` | #4964, #4989 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5021 `Al <- (ID<=4, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4971 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4975 `Al <- (Ba<=1, K<=0.9, Na<=0, Si<=1.1, Type<=4) [RHS<=1.3]` | #5088, #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4978 `Al <- (Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #4993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4979 `Al <- (Ca<=1, Mg<=0.6, Na<=0.2, Type<=2) [RHS<=1.3]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5050 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4994, #5057 | sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #5070 `Al <- (Ca<=1, Na<=0.1, Si<=0.4) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5054 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #5006, #5007, #5008 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #5016, #5024 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5017 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #5012, #5090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5014, #5019 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #5015, #5018, #5020 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5030 `Al <- (Ca<=5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.3]` | #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5033 `Al <- (Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.3]` | #5031, #5089 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5094 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #5155, #5218 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5095 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5144 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5125, #5147, #5148, #5175, #5180, #5182, #5183, #5192, #5193, #5246 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5105, #5107, #5108, #5186, #5200, #5202 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5117 `Al <- (Ba<=0, ID<=8, Si<=0.6) [RHS<=1.2]` | #5233, #5234 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5128, #5129, #5156, #5157, #5235, #5243 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5207 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5133 `Al <- (Ba<=0, Ca<=3, ID<=15, Na<=0.2) [RHS<=1.2]` | #5191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5134 `Al <- (Ba<=1, Ca<=3, ID<=13, Na<=0.2) [RHS<=1.2]` | #5190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5135 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5137, #5140, #5151, #5153, #5225 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5138 `Al <- (Ba<=0, Si<=0.2, Type<=0) [RHS<=1.2]` | #5212 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5139 `Al <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #5201 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5154 `Al <- (Ba<=2, ID<=15, K<=1.5, Na<=0.3, Type<=0) [RHS<=1.2]` | #5162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5163 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5206, #5208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5199 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5194 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.5, Type<=4) [RHS<=1.2]` | #5195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5203, #5239 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5229 `Al <- (Ca<=1, ID<=14, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #5222, #5227 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5318, #5323, #5397, #5511 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5401 `Al <- (ID<=9, K<=1.5, Mg<=1, Na<=0.2) [RHS<=1.1]` | #5253, #5255, #5398, #5403 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5254, #5324, #5325, #5443, #5444, #5482, #5483, #5484, #5485, #5490 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5329 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #5257, #5374, #5425 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5261, #5262, #5283, #5293, #5297, #5298, #5301, #5347, #5348, #5378, #5381, #5382, #5386, #5387, #5389, #5391, #5392, #5394, #5405, #5420, #5429, #5526 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5265, #5434 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5478 `Al <- (Ca<=5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #5266, #5481 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5267 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5489 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5426 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #5275, #5311, #5408, #5409, #5427, #5449 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5278, #5296, #5337, #5486, #5487, #5491, #5493, #5500 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5417 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5303 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5344, #5463, #5465, #5505, #5506 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5305, #5342, #5349 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5310 `Al <- (Ba<=0, Ca<=2, ID<=15, Na<=0.1) [RHS<=1.1]` | #5411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5320, #5321, #5326, #5355, #5356, #5370, #5371, #5372, #5469, #5470, #5471 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5440 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5330, #5373, #5407, #5439 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5332 `Al <- (Ba<=0, Ca<=1, K<=0.5, Na<=0.1, Type<=2) [RHS<=1.1]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5341, #5412 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5510 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #5350 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5369 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #5351, #5353, #5455, #5458 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5352 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5354, #5454, #5457 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5509 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5357, #5419 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5450 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5358 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5416, #5476, #5514 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5377, #5379 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5399 `Al <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5460 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5442 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5413 `Al <- (Ba<=1, ID<=11, K<=0.5, Na<=0.2) [RHS<=1.1]` | #5414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5517 `Al <- (Ca<=1, ID<=15, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5499 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5431, #5432, #5502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5448 `Al <- (K<=1.5, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #5501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5452, #5453 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5507 `Al <- (Ba<=0, ID<=8, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5456, #5459 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5468, #5520 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5658, #5726, #5757 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5531, #5532, #5653, #5862 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5535, #5651, #5652, #5695, #5696, #5731 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5536, #5603, #5650, #5683, #5692, #5772 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5541, #5690, #5691, #5728, #5758, #5760, #5761 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5737 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5546 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #5614, #5621 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5610 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5888 `Al <- (ID<=4, Na<=0.2, Si<=1.4) [RHS<=1]` | #5549, #5584, #5858 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5550, #5633, #5711, #5713, #5887 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5551 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5555, #5753 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5552, #5679 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5763 `Al <- (K<=0.5, Si<=0, Type<=0) [RHS<=1]` | #5553, #5733, #5806, #5821, #5848 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5843 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5556, #5600, #5723, #5812, #5841 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5565 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #5830 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5826 `Al <- (Ca<=2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5573, #5615, #5827 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5626 `Al <- (K<=0.4, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #5574, #5627, #5628, #5856, #5876 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5759 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5575, #5593, #5730 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5642 `Al <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #5580, #5581 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5585, #5719 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5588 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5591 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #5734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5751 `Al <- (ID<=15, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #5594, #5619, #5665, #5680, #5681, #5682, #5797, #5798, #5801, #5825 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693, #5694, #5762 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5842 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5599, #5647, #5722, #5811, #5815 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5601, #5602, #5678, #5799, #5800, #5824 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5604, #5889 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5727 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5617 `Al <- (ID<=15, K<=1.2, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #5689, #5796 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5724 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=1]` | #5618, #5688, #5729 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5622 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #5634, #5716 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5625 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5813 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #5646, #5648, #5816 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5884 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #5649, #5720, #5791, #5795 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5654, #5659, #5661, #5663, #5664, #5768, #5788, #5864, #5874 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5656 `Al <- (Ba<=1, ID<=13, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=1]` | #5784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5660 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #5789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5666, #5668, #5735, #5736 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5673 `Al <- (Ba<=1, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5674, #5677 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5871 `Al <- (Ba<=1, ID<=6, Na<=0.7, Si<=0.4) [RHS<=1]` | #5675, #5808, #5861, #5872 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5684 `Al <- (Ba<=1, ID<=4, Si<=0.3, Type<=1) [RHS<=1]` | #5685, #5818 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5855 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5710 `Al <- (Ca<=1, ID<=11, K<=0.7, Na<=0.3) [RHS<=1]` | #5857 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5712 `Al <- (ID<=10, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=1]` | #5718, #5779, #5828, #5851, #5853, #5854, #5891, #5892, #5893 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5750 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5732 `Al <- (Ba<=1, ID<=4, K<=1.5, Na<=0.3) [RHS<=1]` | #5868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5770 `Al <- (Ba<=1, ID<=13, K<=0.4, Na<=0.2, Si<=0.7) [RHS<=1]` | #5769, #5790 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5778 `Al <- (K<=0.5, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1]` | #5773 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5844, #5845 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5803 `Al <- (Ca<=1, Na<=0.1, Type<=0) [RHS<=1]` | #5885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5886 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #5865 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5870 `Al <- (Ba<=0, ID<=8, Na<=0.4, Si<=0.6) [RHS<=1]` | #5873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5895, #6075, #6077, #6149, #6326 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6083 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5899, #5900, #5903 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6376 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #5902, #6005, #6123, #6132, #6141, #6273, #6352 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5908, #6065, #6134, #6136, #6140, #6250, #6259 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5911 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #5913, #6124, #6246, #6350, #6372, #6387, #6388 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5997 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5998, #6021, #6104 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6231 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5916, #5989 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5931 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5917, #5929, #5933 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6325 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #5925, #6344, #6369 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6108 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #5927, #5994, #6011, #6102, #6146, #6191, #6204, #6228, #6278, #6305, #6308, #6340, #6378 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6062 `Al <- (ID<=7, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5932, #5937, #6054, #6056, #6057, #6058, #6059, #6060, #6063, #6064, #6172, #6173, #6174, #6175, #6180, #6310 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6148 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #5934, #6053 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #6055, #6061, #6151, #6327 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5999 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5940 `Al <- (ID<=8, K<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #5968, #6319 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6291 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5983, #5984 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5963 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #5965, #5985, #6181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #5966, #5986, #6076, #6079, #6081, #6084, #6085, #6086, #6251, #6254, #6311, #6355 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5967 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #5988 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6031 `Al <- (K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #5971, #6039, #6320 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5972, #6015, #6016, #6017, #6018, #6122, #6313, #6317 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #5973, #5975, #6023, #6105, #6163, #6167, #6218, #6221, #6314, #6335 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5987 `Al <- (Ba<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5992 `Al <- (Ca<=0, K<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5993, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5996 `Al <- (ID<=15, K<=0, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #6223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6269, #6295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6091, #6274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6285, #6287, #6354 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6013 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6014 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6019, #6020, #6096, #6201, #6239, #6318 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6205 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #6037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6069 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.9]` | #6067, #6070, #6164, #6300 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6071 `Al <- (Ca<=1, ID<=9, K<=0.7, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6283 `Al <- (ID<=9, K<=0.7, Na<=0.2, Si<=1) [RHS<=0.9]` | #6072, #6073, #6074, #6170, #6171 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6080, #6089, #6255, #6258 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6088 `Al <- (Ba<=1, ID<=4, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=0.9]` | #6257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6111 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #6347 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6121 `Al <- (Ba<=0, K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=0.9]` | #6112, #6244 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #6118, #6135, #6137, #6139 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6119 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #6120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6125, #6126, #6375, #6385 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138, #6241, #6343, #6368 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203, #6208 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6166, #6232, #6233 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6189 `Al <- (Ca<=1, ID<=14, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6162, #6176, #6182, #6184, #6187, #6216, #6217, #6219, #6225, #6235 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #6186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6185 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6224, #6234, #6236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6188 `Al <- (Ca<=1, ID<=15, Mg<=0.3, Na<=0.6, Si<=0.1) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6237 `Al <- (Ba<=1, Ca<=3, ID<=4, K<=1.5, Na<=0.2) [RHS<=0.9]` | #6282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6261, #6262, #6341, #6386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6266 `Al <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0.9]` | #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6267 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6284 `Al <- (ID<=8, K<=0.3, Na<=1.5, Si<=0.1) [RHS<=0.9]` | #6286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6348, #6379 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6367 `Al <- (ID<=14, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #6371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6424, #6430, #6479, #6525, #6531, #6543, #6544, #6588, #6630, #6682, #6683, #6706, #6721, #6728 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6393 `Al <- (ID<=15, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #6395, #6396, #6537, #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6394, #6579, #6583, #6624, #6647 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6536 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6404, #6410, #6420, #6427, #6599 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6423, #6602, #6641 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6454 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6407, #6422, #6492, #6511, #6589, #6710 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6601 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6603, #6644 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6429, #6527, #6530, #6534, #6535, #6614 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6542, #6545, #6546, #6547, #6550, #6551, #6552, #6654, #6655, #6658, #6661, #6662, #6663, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6417, #6418, #6487, #6500, #6541, #6569, #6598, #6604, #6607, #6640, #6643, #6673, #6686 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6431 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.6) [RHS<=0.8]` | #6660, #6732 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6437 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6490, #6561, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6460 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.8]` | #6446, #6571, #6572, #6574, #6651, #6653 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6554, #6566, #6610, #6612, #6613, #6615, #6620, #6623, #6691 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6455 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #6540, #6605, #6659 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6652 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6465 `Al <- (Ba<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6466, #6469 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6555 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6468, #6470, #6548 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6669, #6688, #6733, #6743 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6491 `Al <- (K<=0, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6694, #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6685 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6533 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6580 `Al <- (ID<=9, K<=0, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #6539, #6584, #6681 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6556, #6735 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6670 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6648 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6680 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6606 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6616, #6639, #6677 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6627 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #6628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6774, #6779, #6824, #6827, #6899, #6900, #6913, #6916, #6928, #6929, #6965, #6993, #7018, #7076, #7079, #7102, #7114, #7119 | condizione ridondante × 12; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6750 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #6780, #6829, #6911, #6943, #7019, #7092, #7117, #7122 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #6753, #6849, #6894, #6983 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769, #6893, #6906 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6773 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6811, #6812, #7000 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6992 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6761, #6770, #6813, #6998, #7001 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #6814, #6815, #6816, #6817, #6922, #6927, #6933, #6934, #6935, #6945, #6946, #7121 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6766 `Al <- (ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #6777, #7034 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6771, #6853, #6901, #6961, #7004, #7073 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7083 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #6772, #6775, #6909, #6921 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6856 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #6776 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6782 `Al <- (ID<=1, K<=1.3, Mg<=0, Si<=0.2) [RHS<=0.7]` | #6825 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7016 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #6788, #6970, #6971, #6975 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6810, #6850, #6907, #6987, #7107 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #7042 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6835, #7055, #7085, #7096, #7131, #7138 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6902, #6932, #7089, #7130 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7080, #7095, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #7086, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6854 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #6963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7084 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6855 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6868 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.3) [RHS<=0.7]` | #6869, #7124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6986 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6892, #6920 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6896, #6912, #6924, #7005 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6897, #6910, #6930, #6939, #6947, #6994 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6982 `Al <- (ID<=3, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #6898 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6903, #6904, #6908, #6926, #6999, #7006 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6915, #7036 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6980 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #7071, #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7008 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0) [RHS<=0.7]` | #7032 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7159 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #7220, #7279, #7292, #7293, #7294, #7298, #7301, #7340, #7473, #7482, #7485, #7492, #7494, #7495, #7496, #7497, #7499, #7506, #7510, #7511, #7513, #7516, #7522, #7526, #7527, #7550 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7461 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7174, #7210, #7364, #7466 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7193 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #7453, #7464 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7465, #7483 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7327, #7360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7361 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7641, #7662, #7744, #7803, #7812, #7839 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7592, #7618, #7654, #7714, #7759, #7806, #7822 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7838, #7840, #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7615 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #7629, #7807, #7823, #7844, #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7747 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7631, #7751, #7809, #7813, #7819, #7824, #7825, #7862, #7865 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8045, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066, #8074, #8075 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8280, #8297, #8305, #8307, #8344, #8346, #8387, #8526, #8559, #8596 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8263, #8507 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8259, #8266, #8268, #8269, #8270, #8271, #8277, #8278, #8283, #8289, #8292, #8304, #8306, #8309, #8311, #8312, #8313, #8314, #8316, #8325, #8329, #8330, #8342, #8345, #8349, #8350, #8351, #8352, #8353, #8360, #8361, #8362, #8372, #8373, #8380, #8382, #8384, #8385, #8391, #8392, #8393, #8394, #8399, #8400, #8401, #8405, #8406, #8407, #8410, #8411, #8412, #8413, #8416, #8419, #8420, #8421, #8422, #8433, #8435, #8436, #8437, #8438, #8439, #8440, #8441, #8442, #8450, #8451, #8455, #8456, #8457, #8462, #8463, #8464, #8467, #8468, #8471, #8481, #8483, #8486, #8487, #8489, #8490, #8497, #8499, #8501, #8502, #8511, #8515, #8517, #8520, #8540, #8541, #8543, #8544, #8546, #8548, #8555, #8556, #8557, #8562, #8564, #8576, #8578, #8586, #8589, #8591, #8594, #8595, #8597, #8598, #8599, #8600, #8611, #8616, #8627, #8628, #8629, #8630, #8631, #8632, #8633, #8644, #8647, #8658 | condizione ridondante × 123; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262, #8298, #8299, #8363, #8364, #8371, #8553 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521, #8522 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8378 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.5) [RHS<=1.5]` | #8275, #8336, #8339, #8340, #8506, #8524, #8547, #8643 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8279 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8288, #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8302, #8414, #8454, #8479, #8494, #8516, #8642 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8347 `Si <- (Ca<=3, ID<=6, K<=0, Mg<=0.4) [RHS<=1.5]` | #8282, #8287, #8408, #8452, #8453, #8477, #8478 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8538, #8567, #8568, #8623 | condizione ridondante × 7 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8286, #8418, #8443, #8579, #8580, #8581, #8602, #8603, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8290 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.2, Mg<=0) [RHS<=1.5]` | #8473, #8638 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8291, #8295, #8319, #8327, #8328, #8337, #8374, #8377, #8409, #8424, #8427, #8503, #8518, #8519, #8525, #8527, #8635, #8637 | condizione ridondante × 12; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574, #8577, #8648 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8650 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8294 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8300, #8303, #8370, #8383, #8426, #8428, #8469, #8529, #8610 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310, #8508, #8512 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315, #8505, #8619 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8510 `Si <- (Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6, Type<=3) [RHS<=1.5]` | #8321, #8322, #8326 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8331, #8356, #8475, #8509, #8613 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8608 `Si <- (Al<=0.1, Ca<=0, Mg<=0.5, Na<=1.1) [RHS<=1.5]` | #8332, #8470, #8612 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8389, #8550, #8551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8496, #8582, #8588 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8396, #8402 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8368 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8395 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8369, #8404, #8528, #8552 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8398, #8554 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8417, #8480 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8423 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8425, #8432, #8465, #8472, #8570, #8571, #8636 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8482, #8653, #8654, #8655, #8656 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484, #8514 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8495 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8458, #8537, #8573, #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8535 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8485, #8536, #8542, #8625 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8492, #8539, #8566, #8575, #8583, #8624, #8626 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8498, #8558, #8572 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8659 `Si <- (Al<=0.5, Ca<=0, Fe<=0, Na<=0.4, Type<=0) [RHS<=1.5]` | #8569 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8615 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=1.1) [RHS<=1.5]` | #8620, #8621 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8660, #8670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8855 `Si <- (Al<=0, Ca<=0, K<=0) [RHS<=1.4]` | #8663, #8666, #8673, #8676, #8677, #8678, #8679, #8680, #8686, #8687, #8688, #8690, #8691, #8694, #8695, #8698, #8699, #8700, #8702, #8703, #8711, #8716, #8717, #8718, #8719, #8720, #8721, #8724, #8725, #8737, #8738, #8739, #8746, #8747, #8753, #8754, #8755, #8756, #8757, #8758, #8759, #8760, #8761, #8762, #8763, #8766, #8767, #8768, #8769, #8770, #8774, #8775, #8777, #8778, #8779, #8781, #8783, #8785, #8787, #8790, #8796, #8797, #8798, #8800, #8801, #8803, #8804, #8805, #8806, #8810, #8811, #8816, #8817, #8818, #8821, #8824, #8825, #8830, #8831, #8832, #8833, #8835, #8840, #8842, #8847, #8849, #8852, #8853, #8854, #8862, #8863, #8864, #8865, #8866, #8874, #8875, #8876, #8880, #8882, #8883, #8889, #8895, #8896, #8897, #8898, #8899, #8908, #8909, #8912, #8914, #8915, #8916 | condizione ridondante × 112 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8772 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8669 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8672, #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8823, #8826 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8846 `Si <- (Al<=1.3, Ca<=0, K<=0, Na<=0.4) [RHS<=1.4]` | #8674, #8681, #8697, #8714, #8723, #8748, #8771, #8829, #8848, #8859, #8860 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8682, #8684, #8689, #8692, #8693, #8745, #8815, #8820, #8838, #8856 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8696, #8707, #8708, #8726, #8822, #8857, #8861 | condizione ridondante × 7 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8701, #8705, #8712, #8713, #8727, #8732, #8752, #8828, #8884, #8894 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8709, #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 7 |
| RHS=Si, soglia 1.4 | #8892 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #8728, #8749 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8729, #8872, #8878 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8730, #8742, #8773, #8812, #8813, #8836, #8837, #8845, #8901, #8903, #8904 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8885 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #8731, #8827 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8741, #8890 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8765, #8807, #8868, #8881 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8819 `Si <- (K<=0.1, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8887 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8843, #8873 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8870, #8871 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8879 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8900 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9051 `Si <- (Ca<=0, K<=0, Na<=0) [RHS<=1.3]` | #8918, #8932, #8934, #8941, #8947, #8948, #8962, #8963, #8978, #8979, #8980, #8981, #8982, #8986, #8987, #8988, #8989, #8994, #8995, #8996, #8998, #9000, #9006, #9007, #9008, #9009, #9010, #9012, #9014, #9015, #9016, #9019, #9031, #9036, #9038, #9039, #9048, #9049, #9050, #9052, #9053, #9056, #9057, #9058, #9062, #9065, #9069, #9070, #9071, #9072, #9075, #9080, #9081, #9082, #9083, #9086, #9087, #9088, #9090, #9091, #9092, #9101, #9102, #9119, #9125, #9127, #9128, #9129, #9144, #9145, #9149, #9150, #9151, #9152, #9154, #9155, #9156, #9157, #9158, #9159, #9160, #9161, #9162, #9164, #9166, #9175, #9176, #9177, #9180, #9186, #9188, #9205, #9211, #9213, #9214, #9215, #9217, #9223, #9226, #9229, #9230, #9231, #9232, #9233, #9241, #9242, #9244, #9249, #9250, #9253, #9254, #9255, #9256, #9278, #9282, #9287, #9289, #9293, #9295, #9296, #9297, #9298, #9299, #9300, #9301, #9302, #9303, #9305, #9306, #9307, #9311, #9312, #9315, #9317, #9318, #9319, #9321, #9322, #9323 | condizione ridondante × 134; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9196 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #8921, #9046, #9225 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929, #9184 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925, #9185 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9033, #9040, #9041, #9044 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8927, #8928, #8943, #8949, #8950, #8952, #8973, #9197, #9264 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #8939, #9100, #9103, #9113, #9114, #9115, #9116, #9170, #9202, #9208, #9316 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9279 `Si <- (Al<=1.5, Ca<=0, Mg<=0.5, Na<=0.3) [RHS<=1.3]` | #8942, #8977, #8983, #8984, #8985, #8993, #9005, #9183, #9187, #9216, #9240, #9248, #9280, #9281 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9203 `Si <- (Ca<=0, K<=0, Na<=0.4, Type<=3) [RHS<=1.3]` | #8944, #8945, #8953, #8990, #8991, #8992, #8997, #8999, #9035, #9179, #9218, #9219, #9220, #9245, #9247 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #8946 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Type<=0) [RHS<=1.3]` | #8957, #8958, #8959, #8970, #8971, #8972, #8974, #9030, #9093, #9094, #9146, #9167, #9195, #9234 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #8956, #9174 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #8960, #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9236, #9237, #9257 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966, #9097, #9123, #9228, #9252 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967, #9314 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968, #8969 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9285, #9286 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #9269 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9288, #9292 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9238, #9290, #9294 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9017, #9085, #9121, #9168 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9073 `Si <- (Al<=1.1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9024, #9054, #9191 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9105 `Si <- (Ca<=1, ID<=4, K<=0.5, Na<=0.5) [RHS<=1.3]` | #9028, #9067, #9104, #9153, #9165, #9206, #9212 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9029, #9192 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032, #9227, #9271 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034, #9042 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9043, #9283 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9120, #9173, #9201, #9224, #9275 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9063 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9055, #9059, #9142, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9076 `Si <- (Al<=0.2, K<=0.4, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9304 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9078, #9284 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209, #9313 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9118, #9133 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9126 `Si <- (Al<=0.3, Ba<=0, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9243, #9246 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #9139, #9239 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9138 `Si <- (Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.3]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9140, #9141 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163, #9200 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9171 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9169, #9210, #9235, #9251, #9310 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9193 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9272 `Si <- (Al<=0.5, Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9273, #9274 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9276 `Si <- (Al<=0.2, Ba<=2, Ca<=4, ID<=1, Mg<=0.2) [RHS<=1.3]` | #9277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9324, #9325, #9326, #9369, #9370, #9437, #9538, #9739 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #9524 `Si <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=1.2]` | #9327, #9336, #9343, #9347, #9349, #9352, #9353, #9354, #9355, #9363, #9368, #9372, #9373, #9376, #9377, #9378, #9380, #9381, #9386, #9388, #9389, #9392, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9400, #9405, #9406, #9408, #9409, #9414, #9419, #9420, #9421, #9422, #9423, #9435, #9439, #9444, #9446, #9447, #9448, #9455, #9457, #9459, #9460, #9464, #9477, #9478, #9482, #9483, #9484, #9485, #9488, #9489, #9490, #9492, #9510, #9515, #9519, #9520, #9522, #9523, #9525, #9536, #9544, #9547, #9554, #9559, #9565, #9567, #9569, #9571, #9573, #9585, #9586, #9592, #9593, #9594, #9602, #9603, #9615, #9634, #9637, #9641, #9644, #9648, #9653, #9654, #9655, #9665, #9667, #9668, #9669, #9670, #9673, #9681, #9687, #9690, #9709, #9713, #9715, #9717, #9724, #9729, #9731, #9732, #9733, #9736, #9741, #9746, #9754, #9760, #9764, #9766, #9769, #9772, #9774 | condizione ridondante × 114; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426, #9624, #9706 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9331 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9357, #9434, #9436, #9463, #9507, #9534, #9539, #9566, #9568, #9570, #9572, #9610, #9666, #9751, #9767, #9773 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.2 | #9728 `Si <- (Al<=0.6, Ca<=0, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9332, #9391, #9517, #9537, #9672, #9735 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9334, #9441, #9576, #9613, #9694, #9696, #9737, #9747 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9443, #9458, #9548 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9512 `Si <- (ID<=15, K<=1.5, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9337, #9403 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9339, #9453, #9513, #9516, #9549, #9590, #9755, #9761 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9646 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #9340, #9364, #9413, #9438, #9645 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9365, #9385, #9650, #9651, #9719 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9473 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9342, #9348 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9411 `Si <- (Ca<=0, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9344, #9611, #9647 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9350, #9351, #9533, #9551, #9560, #9562, #9563, #9581, #9587, #9588, #9621, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9346, #9360, #9387, #9540, #9596, #9652, #9671, #9682, #9725, #9734 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9531, #9677, #9679, #9692, #9711 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9358 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9685, #9686 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9382, #9383 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470, #9542 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9374, #9375, #9601, #9625, #9657, #9707 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9521 `Si <- (Al<=0.1, Ca<=0, Na<=0.3, Type<=4) [RHS<=1.2]` | #9379, #9649 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9595, #9597, #9604, #9609, #9674, #9684, #9768 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529, #9530, #9543, #9580, #9591, #9712 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9527, #9660 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9445, #9461, #9462, #9589, #9614, #9635, #9636, #9676, #9689, #9695, #9698, #9763 | condizione ridondante × 12 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9508 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9417, #9505, #9557, #9577, #9612, #9631 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9598 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=1) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9432 `Si <- (Al<=0, Ca<=2, K<=0.3, Mg<=0.6, Na<=0.5, Type<=1) [RHS<=1.2]` | #9427, #9433 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9430, #9431, #9472, #9474, #9620 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440, #9632, #9662, #9664 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9456, #9506, #9509, #9550, #9552, #9553, #9561 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9468 `Si <- (Al<=0.7, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9619, #9749 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9750 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9493, #9535, #9556, #9633, #9656 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9661, #9678, #9693, #9697 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9500, #9575, #9608, #9700, #9702 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9511 `Si <- (ID<=5, K<=0, Mg<=0, Na<=1.5) [RHS<=1.2]` | #9639, #9663, #9680, #9683, #9688, #9691, #9710, #9714, #9716, #9722, #9727, #9740, #9743, #9752, #9758, #9762, #9765 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9583 `Si <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9526, #9528, #9579, #9584 | sbilanciata × 4 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9564, #9756, #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9628 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.4, Type<=1) [RHS<=1.2]` | #9705 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9643 `Si <- (ID<=1, K<=1.3, Na<=0.2) [RHS<=1.2]` | #9730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #10045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9777, #9816, #9881, #9908, #9914, #10080 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #9956 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #9778, #9779, #9780, #9781, #9782, #9784, #9786, #9790, #9793, #9795, #9798, #9800, #9802, #9803, #9804, #9805, #9812, #9815, #9819, #9821, #9824, #9826, #9828, #9831, #9836, #9838, #9840, #9842, #9844, #9846, #9848, #9851, #9853, #9855, #9859, #9866, #9871, #9873, #9889, #9894, #9897, #9898, #9899, #9900, #9903, #9904, #9905, #9906, #9910, #9913, #9922, #9925, #9933, #9939, #9945, #9952, #9962, #9968, #9969, #9970, #9971, #9972, #9975, #9978, #9984, #9988, #9990, #9991, #9992, #9993, #9994, #9997, #9999, #10000, #10001, #10005, #10006, #10007, #10010, #10012, #10014, #10015, #10022, #10033, #10036, #10040, #10042, #10049, #10050, #10051, #10053, #10054, #10056, #10058, #10059, #10062, #10063, #10064, #10065, #10066, #10067, #10068, #10069, #10070, #10073, #10074, #10075, #10079, #10081, #10089, #10091, #10094, #10095, #10096, #10097, #10098, #10099, #10100, #10101, #10104, #10107 | condizione ridondante × 120; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9874, #9878, #9893, #10025, #10034, #10035, #10082 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9788, #9789, #9877, #10038 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9791, #9856, #9882, #9953, #9959, #10003, #10009, #10060, #10061, #10088 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9792, #9960, #9964, #10002 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9935 `Si <- (ID<=4, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9794, #9940, #10016 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9808, #9863, #9865, #9869, #9931, #9949 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9797, #9810, #9814, #9818, #9820, #9823, #9825, #9827, #9829, #9833, #9837, #9839, #9841, #9843, #9845, #9847, #9850, #9852, #9854, #9857, #9862, #9868, #9872, #9888, #9890, #9895, #9909, #9912, #9916, #9932, #9944, #9946, #9965, #9974, #9977, #9983, #10020, #10092, #10106 | condizione ridondante × 39 |
| RHS=Si, soglia 1.1 | #9799 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.2) [RHS<=1.1]` | #10017 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9867, #9936 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9919, #9937, #9979 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9809, #9891, #9892, #9941, #9942, #9951, #9957, #9996, #10018, #10024, #10057, #10103, #10105 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9811, #9976, #9982 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9817 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #9947, #10087 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #10039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #9880, #10052 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #10047 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #9849 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #9896, #9915, #9966, #9967, #10008 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9885 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9950, #9995, #10021, #10072, #10076, #10077 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9911 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #10028, #10029 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9918 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #9948, #9980, #10044 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9938 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9923, #9934, #10023 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955, #10055 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10086 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10019 `Si <- (Ba<=2, Ca<=0, ID<=8, Mg<=0, Na<=0.8) [RHS<=1.1]` | #10102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10030 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10108 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #10109, #10124, #10178, #10248, #10253, #10271, #10273, #10274, #10333, #10374, #10385, #10389, #10439, #10495 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10110, #10113, #10114, #10115, #10116, #10118, #10120, #10121, #10122, #10123, #10127, #10128, #10130, #10131, #10132, #10133, #10134, #10136, #10137, #10146, #10147, #10148, #10149, #10152, #10161, #10166, #10167, #10174, #10175, #10177, #10179, #10184, #10189, #10193, #10196, #10199, #10206, #10216, #10219, #10222, #10225, #10228, #10231, #10235, #10238, #10242, #10247, #10251, #10256, #10257, #10262, #10263, #10264, #10275, #10279, #10283, #10287, #10294, #10297, #10302, #10305, #10308, #10311, #10314, #10318, #10319, #10324, #10328, #10332, #10336, #10339, #10341, #10343, #10344, #10346, #10355, #10360, #10368, #10373, #10382, #10393, #10396, #10411, #10412, #10413, #10418, #10421, #10424, #10427, #10435, #10438, #10440, #10444, #10446, #10452, #10460, #10469, #10479, #10500, #10511, #10514, #10517, #10518, #10520, #10521, #10522, #10523, #10525, #10526, #10528, #10529, #10530, #10533, #10567, #10568, #10569 | condizione ridondante × 107; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10117, #10399, #10404, #10415 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10112, #10243, #10255, #10260, #10265, #10298, #10299, #10316, #10337, #10338, #10340, #10342, #10416, #10447, #10449, #10470, #10501, #10502, #10506 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10119, #10244, #10345, #10405, #10490 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10289, #10290, #10292 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10276, #10285 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10159 `Si <- (Al<=0.4, Ca<=0, Fe<=0, Na<=0) [RHS<=1]` | #10138, #10168, #10183, #10188, #10192, #10195, #10198, #10201, #10215, #10218, #10221, #10224, #10227, #10230, #10233, #10237, #10241, #10246, #10250, #10254, #10268, #10278, #10282, #10286, #10291, #10296, #10301, #10304, #10307, #10310, #10313, #10317, #10323, #10327, #10331, #10352, #10357, #10367, #10372, #10381, #10392, #10395, #10410, #10417, #10420, #10423, #10426, #10430, #10442, #10445, #10451, #10459, #10463, #10468, #10473, #10478, #10482, #10499, #10504, #10507, #10512, #10536, #10538, #10540, #10543, #10547, #10549, #10553, #10555, #10557, #10561 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139, #10150 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10140, #10142, #10143, #10144, #10145, #10180, #10208, #10213, #10267, #10269, #10270, #10335, #10364, #10365, #10387, #10388, #10454, #10455, #10457, #10488, #10519, #10545, #10546, #10560 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10141, #10153, #10181, #10391 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10205, #10209, #10348, #10358, #10380, #10390 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383, #10563 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10197 `Si <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=1]` | #10157, #10182, #10187, #10191, #10194, #10200, #10214, #10217, #10220, #10223, #10226, #10229, #10232, #10236, #10240, #10245, #10249, #10252, #10266, #10277, #10281, #10284, #10288, #10295, #10300, #10303, #10306, #10309, #10312, #10315, #10322, #10326, #10330, #10347, #10356, #10366, #10369, #10378, #10386, #10394, #10401, #10414, #10419, #10422, #10425, #10429, #10437, #10443, #10450, #10456, #10458, #10461, #10464, #10466, #10467, #10472, #10474, #10476, #10477, #10481, #10483, #10486, #10487, #10493, #10496, #10497, #10498, #10503, #10505, #10509, #10535, #10537, #10539, #10541, #10544, #10548, #10550, #10554, #10556, #10558, #10562, #10564 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10280 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10354, #10516, #10532 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176, #10204, #10207, #10361 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10510, #10531 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10272 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10185, #10397 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10202, #10239, #10320, #10534, #10559 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10293 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #10234, #10329 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462, #10484, #10524 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10349 `Si <- (K<=0.1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10398 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10403, #10409 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10377 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10432, #10448, #10453, #10465, #10471, #10475, #10480, #10485, #10489, #10508, #10551, #10570 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10492 `Si <- (Al<=0, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1]` | #10400, #10407, #10408, #10552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10402 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #10431 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10436 `Si <- (ID<=1, Mg<=1.2, Na<=0.1) [RHS<=1]` | #10491 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10579 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #10571, #10572, #10573, #10574, #10575, #10576, #10577, #10578, #10581, #10582, #10583, #10585, #10586, #10588, #10594, #10595, #10599, #10600, #10602, #10606, #10607, #10608, #10612, #10614, #10616, #10619, #10621, #10623, #10625, #10628, #10630, #10633, #10635, #10637, #10640, #10642, #10644, #10646, #10649, #10651, #10653, #10655, #10660, #10664, #10665, #10668, #10670, #10676, #10678, #10680, #10682, #10686, #10689, #10691, #10694, #10696, #10700, #10702, #10704, #10706, #10708, #10711, #10719, #10722, #10728, #10730, #10732, #10734, #10737, #10742, #10743, #10744, #10745, #10746, #10749, #10750, #10751, #10752, #10753, #10756, #10757, #10758, #10759, #10760, #10761, #10765, #10767, #10768, #10770, #10771, #10772, #10773, #10774, #10775, #10776, #10778, #10780, #10783, #10784, #10787, #10788, #10789, #10791, #10792, #10793, #10795, #10796, #10797, #10798, #10799, #10800, #10802, #10803, #10804, #10805, #10807, #10808, #10809, #10810, #10811, #10815, #10817, #10819, #10827, #10832, #10833, #10840, #10841, #10842, #10843, #10844, #10845, #10847, #10848, #10849, #10875 | condizione ridondante × 132; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10605, #10671, #10710, #10762, #10781 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10589, #10603, #10617, #10663, #10683, #10684, #10687, #10725, #10785, #10786 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590, #10693, #10720 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10763 `Si <- (Al<=1.2, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10591, #10596, #10597, #10598, #10610, #10611, #10657, #10659, #10661, #10712, #10713, #10723, #10740, #10766, #10779, #10820, #10836 | condizione ridondante × 9; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10813 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #10593, #10604, #10769 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10609, #10613, #10615, #10618, #10620, #10622, #10624, #10627, #10629, #10632, #10634, #10636, #10639, #10641, #10643, #10645, #10648, #10650, #10652, #10654, #10656, #10662, #10669, #10675, #10677, #10679, #10681, #10685, #10688, #10690, #10692, #10695, #10697, #10701, #10703, #10705, #10707, #10709, #10714, #10721, #10724, #10729, #10731, #10733, #10736, #10738, #10739, #10816, #10818, #10821, #10822, #10823, #10824, #10825, #10826, #10828, #10829, #10830, #10831, #10834, #10835, #10839, #10850, #10851, #10852, #10853, #10854, #10855, #10856, #10858, #10859, #10860, #10861, #10862, #10863, #10864, #10865, #10866, #10867, #10868, #10869, #10870, #10871, #10873 | condizione ridondante × 83; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10626 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10698, #10699, #10741, #10790, #10806, #10812, #10837, #10838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10647, #10658 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715, #10717 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726, #10777, #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10747 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #10748, #10801 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10874 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #10857 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10876, #10877, #10878, #10879, #10880, #10881, #10882, #10883, #10884, #10885, #10886, #10888, #10891, #10892, #10893, #10894, #10895, #10896, #10897, #10898, #10899, #10900, #10901, #10902, #10903, #10904, #10905, #10906, #10907, #10908, #10911, #10912, #10913, #10914, #10915, #10920, #10921, #10922, #10923, #10924, #10926, #10927, #10928, #10929, #10930, #10931, #10932, #10933, #10934, #10935, #10936, #10937, #10938, #10939, #10940, #10941, #10942, #10943, #10957, #10961, #10962, #10964, #10965, #10966, #10967, #10968, #10969, #10971, #10972, #10973, #10974, #10975, #10976, #10977, #10978, #10979, #10981, #10982, #10983, #10984, #10985, #10986, #10987, #10991, #10992, #10994, #10996, #10999, #11000, #11001, #11002, #11003, #11004, #11005, #11006, #11007, #11008, #11009, #11010, #11011, #11012, #11015, #11017, #11018, #11019, #11020, #11021, #11023, #11025, #11026, #11028, #11029, #11032, #11033, #11034, #11035, #11036, #11037, #11038, #11039, #11040, #11042, #11043, #11044, #11045, #11046, #11047, #11048, #11049, #11050, #11051, #11052, #11053, #11060, #11065, #11066, #11067, #11068, #11069, #11070, #11072, #11073, #11074, #11075, #11076, #11077, #11079, #11080, #11082, #11083, #11084, #11085, #11087, #11088, #11089, #11090, #11091, #11092, #11094, #11096, #11097, #11098, #11101, #11102, #11103, #11105, #11106, #11108, #11111, #11126, #11129, #11132, #11134, #11136, #11139, #11140, #11141, #11142, #11143, #11144, #11145, #11146, #11148, #11150, #11152, #11154, #11156, #11159, #11161, #11163, #11166, #11167, #11170, #11172, #11173, #11174, #11175, #11176, #11178, #11180, #11182, #11183, #11184, #11185, #11188, #11189, #11190, #11191, #11192, #11193, #11194, #11195, #11196, #11197, #11198, #11199, #11200, #11202, #11203, #11204, #11205, #11207, #11208, #11210, #11213, #11215, #11217, #11218, #11219, #11220, #11222, #11223 | condizione ridondante × 232 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #10917, #10918, #10925, #10980, #10993, #11027, #11055, #11110, #11158, #11221 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #10947, #11014, #11016, #11057, #11063, #11125, #11165 | condizione ridondante × 9 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10909, #10919, #10954, #10959, #10963, #10970, #10988, #10995, #11041, #11056, #11062, #11081, #11100, #11104, #11107, #11109, #11114, #11128, #11130, #11133, #11135, #11137, #11147, #11149, #11151, #11153, #11155, #11177, #11179, #11187 | condizione ridondante × 30 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944, #11022, #11030, #11113, #11160, #11171, #11201, #11209, #11211 | condizione ridondante × 9 |
| RHS=Si, soglia 0.8 | #10945 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10952, #10953, #10956, #11058, #11061, #11118, #11119, #11120, #11121, #11122, #11138, #11157 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.8 | #10946 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11013, #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #10948, #11115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11216 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.1) [RHS<=0.8]` | #10949, #11099 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10950 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #10989, #11024, #11031 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11131 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #11123, #11168 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10997 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #10998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11206 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11112 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11116 `Si <- (Al<=0.3, Ba<=0, ID<=8, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11117, #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11225, #11226, #11227, #11228, #11229, #11230, #11231, #11232, #11233, #11234, #11235, #11236, #11239, #11240, #11242, #11243, #11244, #11246, #11247, #11248, #11249, #11250, #11251, #11252, #11253, #11254, #11255, #11256, #11257, #11258, #11259, #11260, #11261, #11262, #11264, #11265, #11267, #11268, #11269, #11270, #11271, #11272, #11273, #11274, #11275, #11276, #11277, #11278, #11280, #11281, #11282, #11283, #11285, #11286, #11287, #11288, #11289, #11290, #11291, #11292, #11293, #11294, #11295, #11296, #11297, #11298, #11299, #11300, #11301, #11302, #11303, #11304, #11305, #11306, #11307, #11308, #11309, #11310, #11311, #11312, #11313, #11314, #11315, #11316, #11317, #11318, #11319, #11320 | condizione ridondante × 86; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #11266 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #11237, #11238, #11241, #11245, #11279 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11322, #11323, #11324, #11325, #11326, #11327, #11328, #11329, #11330, #11331, #11332, #11333, #11334, #11335, #11336, #11338, #11339, #11340, #11341, #11342, #11343, #11344, #11345, #11346, #11347, #11348, #11349, #11350, #11351, #11353, #11354, #11355, #11356, #11357, #11358, #11359, #11361, #11362, #11363, #11365, #11366, #11367, #11368, #11369, #11370, #11371, #11372, #11373, #11374, #11375, #11376, #11377, #11378, #11379, #11380, #11381, #11382, #11383, #11384, #11385, #11386, #11387, #11388, #11389, #11390, #11391, #11392, #11393, #11394, #11395, #11396, #11397, #11398, #11399, #11400, #11401, #11402, #11403, #11404, #11405, #11406, #11407, #11408, #11409, #11410 | condizione ridondante × 76; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11416 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #11411, #11412, #11413, #11414, #11415, #11417, #11418, #11419, #11420, #11421, #11422, #11423, #11424, #11425, #11426, #11427, #11428, #11429, #11430, #11431, #11432, #11433, #11434, #11435, #11436, #11437, #11438, #11439, #11440, #11441, #11442, #11443, #11444, #11445, #11446, #11447, #11448, #11449, #11450, #11451, #11452, #11453, #11454, #11455, #11456, #11458, #11459, #11460, #11461, #11462, #11463, #11464, #11465, #11466, #11467, #11468, #11469, #11470, #11472, #11474, #11475, #11476, #11477, #11478, #11480, #11481, #11482, #11483, #11484, #11485, #11486, #11487, #11488, #11489, #11490, #11491, #11492, #11493, #11494, #11495, #11496, #11497, #11498, #11499, #11500, #11501, #11502, #11503, #11504, #11505, #11506, #11507, #11508, #11509, #11510, #11511, #11512, #11513, #11514, #11515 | condizione ridondante × 83; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Si, soglia 0.5 | #11457 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.1) [RHS<=0.5]` | #11471, #11473, #11479 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.4 | #11534 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #11516, #11517, #11518, #11519, #11520, #11521, #11522, #11523, #11524, #11525, #11526, #11527, #11528, #11529, #11530, #11531, #11532, #11533, #11535, #11536, #11537, #11538, #11539, #11540, #11541, #11542, #11543, #11544, #11545, #11546, #11547, #11548, #11549, #11550, #11551, #11552, #11553, #11554, #11555, #11556, #11557, #11558, #11559, #11560, #11561, #11562, #11563, #11564, #11565, #11566, #11567, #11568 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Si, soglia 0.3 | #11569 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #11570, #11571, #11572, #11573, #11574, #11575, #11576, #11577, #11578, #11579, #11580, #11581, #11582, #11583, #11584, #11585, #11586, #11587, #11588, #11589, #11590, #11591, #11592, #11593, #11594, #11595, #11596, #11597, #11598, #11599, #11600 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #11601 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #11602, #11603 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11605 `K <- (Al<=0.8, ID<=4, Na<=0.4) [RHS<=1.5]` | #11630, #11636, #11653 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11606 `K <- (Al<=0.2, ID<=4, Na<=1.2) [RHS<=1.5]` | #11639, #11640 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11607 `K <- (Al<=1.1, ID<=7, Na<=0.1) [RHS<=1.5]` | #11638, #11649 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11608, #11609, #11677, #11678, #11679, #11682 | condizione ridondante × 6 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11625, #11628, #11629, #11642, #11658, #11664, #11665, #11667 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11655 `K <- (Al<=1.5, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11611, #11621 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648, #11681, #11683 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11614, #11615 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620, #11657, #11663 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11673 `K <- (Al<=0.5, Ca<=4, ID<=4) [RHS<=1.5]` | #11631, #11633, #11634, #11635, #11644, #11646 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11637, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11687 `K <- (Ca<=2, ID<=15, Na<=0.2) [RHS<=1.5]` | #11654 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #11716, #11995, #12186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11691, #11693, #11737, #11782, #11808, #11837, #11959, #11998, #12032, #12175 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11712, #11717, #11794, #11861, #11870, #11961, #11972, #11980, #11983, #11993, #12171, #12177, #12187 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11996, #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11697, #11698, #11722, #11739, #11742, #11745, #11749, #11751, #11752, #11753, #11772, #11773, #11774, #11815, #11816, #11824, #11887, #11954, #11970, #12010, #12023, #12027, #12028, #12044, #12045, #12046, #12049, #12054, #12072 | condizione ridondante × 29 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12018, #12020, #12047, #12055, #12074, #12111, #12134 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11700, #11701, #11702, #11732, #11733, #11750, #11760, #11814, #11826, #11830, #11832, #11833, #11834, #11854, #11885, #11893, #11946, #11947, #11949, #11953, #11974, #11976, #12012, #12029, #12048, #12053, #12057, #12063, #12064, #12065, #12067, #12068, #12075, #12076, #12077, #12078, #12080, #12089, #12090, #12114, #12115, #12116, #12117, #12119, #12141, #12167 | condizione ridondante × 43; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11703, #11730, #11812, #11942, #12103 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11704, #11835, #12099, #12105, #12106, #12154, #12156, #12161, #12164, #12168, #12169 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11708, #11771, #11823, #11866, #11920, #11958, #12024, #12031, #12041, #12121, #12166 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11950, #11957, #12013, #12014 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11725, #11731, #11775, #11786, #11791, #11793, #11797, #11827, #11828, #11843, #11845, #11846, #11859, #11863, #11875, #11878, #11881, #11888, #11889, #11907, #11914, #11937, #11960, #11997, #12005, #12006, #12007, #12008, #12009, #12043, #12073, #12084, #12085, #12086, #12127, #12129, #12130, #12172 | condizione ridondante × 36; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11756, #11919, #12019, #12022, #12110, #12135 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #11801 `K <- (Al<=0.3, ID<=4, Type<=0) [RHS<=1.4]` | #11723, #11836, #11867, #11873, #11967, #12001 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11922, #11928, #11948, #12059, #12069, #12113, #12165 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11884 `K <- (ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11729, #11838, #11839, #11857, #12087 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11779, #11780, #11805, #11807, #11848, #11868, #11906, #11932 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11735, #11736, #11847, #11852, #11904, #12030 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11743, #11746, #11747, #11769, #11770, #12096, #12101, #12147, #12148, #12149, #12150 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11744, #11765, #11766, #12040, #12050, #12082, #12152, #12153, #12157 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12104, #12122, #12155 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11892, #11894, #11895, #11896, #12026, #12136, #12137 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #12088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #11763, #11767, #11923, #11940, #11944, #11951, #12081, #12158, #12159, #12160 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12102, #12151 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11776, #11789, #11790, #11792, #11799, #11803, #11840, #11856, #11879, #11880, #11908, #11912, #11936, #11978, #11986, #11987, #11992, #12033, #12034, #12035, #12036, #12083, #12128, #12170 | condizione ridondante × 22; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11929, #11979 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11778, #11806, #11851, #11890, #11903, #11930, #11931 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11781, #11795, #11796, #11800, #11810, #11869, #11871, #11872, #11882, #11911, #11989, #12000, #12002, #12123, #12124, #12126, #12132, #12183 | condizione ridondante × 10; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.4 | #11934 `K <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11783, #11784, #11788, #11902, #11933, #11935, #11962 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11842 `K <- (Ca<=2, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11785, #11802 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #11798, #11874, #12181 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11809 `K <- (Al<=1.1, Ba<=0, Ca<=4, Fe<=0, ID<=3) [RHS<=1.4]` | #11938 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12037 `K <- (Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=1.4]` | #11813, #11897, #12025, #12118 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12079 `K <- (Al<=0.4, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=1.4]` | #11817, #11819, #11821, #11822, #11886, #11941, #12060, #12061, #12091, #12093, #12094, #12095, #12163 | sbilanciata × 12; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12011 `K <- (Ca<=2, Na<=0.4, Type<=0) [RHS<=1.4]` | #11831, #12112 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12051, #12052, #12120 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12144, #12146 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12138, #12143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11977 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12189, #12191, #12196, #12197, #12204 | condizione ridondante × 5 |
| RHS=K, soglia 1.3 | #12206 `K <- (Al<=0.5, Si<=0) [RHS<=1.3]` | #12190, #12198 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12239 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3) [RHS<=1.2]` | #12207, #12227, #12238 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12247, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12278 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12251 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12224, #12246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12222, #12223, #12244, #12250, #12261, #12266, #12267, #12274, #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12249, #12260, #12263 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12234, #12265 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12219 `K <- (Ba<=0, ID<=4, Si<=1.4) [RHS<=1.2]` | #12225 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12220, #12240, #12242, #12254, #12257, #12271, #12273 | condizione ridondante × 7 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12229, #12230, #12231, #12232, #12233, #12243, #12264, #12268, #12270 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12279, #12297, #12298, #12339, #12411 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12281, #12282, #12299, #12300, #12301, #12305, #12306, #12307, #12311, #12312, #12329, #12331, #12334, #12335, #12358, #12361, #12365, #12369, #12374, #12375, #12384, #12385, #12392, #12393, #12395, #12410, #12414, #12415, #12416, #12430 | condizione ridondante × 28; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12454 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #12284, #12292, #12294, #12295, #12296, #12310, #12323, #12324, #12348, #12440, #12446 | condizione ridondante × 11 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12291, #12317, #12319, #12326, #12421, #12447, #12452 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379, #12387, #12400 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12370, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12321, #12328, #12333, #12396, #12426, #12432, #12434, #12437, #12439 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320, #12418 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12337, #12338, #12364, #12367, #12368, #12376, #12377, #12391, #12394, #12397, #12398, #12417, #12433 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12405, #12406, #12424 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12359, #12360, #12419, #12428 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12314, #12325, #12341, #12441, #12450 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442, #12445 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12344 `K <- (Al<=0.6, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12407, #12408, #12409 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12366 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #12345 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12346 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #12349, #12380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12517, #12519, #12522, #12559, #12560, #12577, #12578, #12608, #12609, #12610, #12639, #12640, #12642, #12644, #12646, #12647, #12648, #12649, #12650, #12676, #12677, #12680, #12682, #12689, #12698, #12699, #12706, #12709, #12711 | condizione ridondante × 27; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12471, #12474, #12476, #12484, #12485, #12513, #12516, #12537, #12551, #12552, #12553, #12554, #12555, #12563, #12614, #12615, #12616, #12636, #12671, #12673, #12675 | condizione ridondante × 23; sbilanciata × 1 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12458, #12494, #12568, #12587, #12588, #12589, #12598, #12599, #12605, #12683 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12459, #12460, #12461, #12465, #12493, #12500, #12501, #12502, #12504, #12507, #12508, #12526, #12535, #12538, #12539, #12540, #12543, #12544, #12545, #12546, #12547, #12571, #12586, #12590, #12591, #12592, #12593, #12597, #12600, #12601, #12602, #12603, #12606, #12613, #12619, #12620, #12623, #12624, #12625, #12631, #12632, #12633, #12634, #12635, #12651, #12652, #12653, #12654, #12655, #12656, #12658, #12684, #12687, #12688 | condizione ridondante × 51; sbilanciata × 3 |
| RHS=K, soglia 1 | #12715 `K <- (Ba<=0, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12714 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12561, #12641, #12643, #12700, #12701, #12707, #12710, #12712 | condizione ridondante × 11 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12472, #12548, #12612, #12657 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12611, #12702 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12486, #12520, #12524, #12562, #12607, #12678, #12679, #12681 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12579 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12489, #12529, #12704, #12719 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12492, #12509, #12567 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499, #12556, #12565, #12697 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12583, #12584, #12594, #12621, #12663, #12668, #12691 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 1 | #12637 `K <- (Al<=0.4, Ca<=1, Mg<=1.5) [RHS<=1]` | #12528 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12618, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12564, #12572 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12569 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #12604 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12703 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12777, #12791, #12792, #12846, #12847, #12850, #12851, #12890, #12921, #12922, #12924, #12927, #12928, #12930, #12964, #12965, #12966, #12967, #12969, #12970 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12760, #12762, #12772, #12801, #12802, #12804, #12809, #12813, #12834, #12835, #12837, #12842, #12843, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12946, #12948, #12949, #12950, #12952, #12988, #12990, #12991, #12993, #12994, #13001, #13002, #13014, #13015, #13016 | condizione ridondante × 44; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12729, #12733, #12767, #12778, #12812, #12817, #12822, #12823, #12867, #12870, #12872, #12873, #12874, #12895, #12899, #12917, #12918, #12919, #12932, #12933, #12935, #12936, #12937, #12975, #12976 | condizione ridondante × 25 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12731, #12780, #12800, #12805, #12816, #12818, #12819, #12820, #12821, #12865, #12866, #12871, #12878, #12881, #12897, #12898, #12900, #12901, #12916, #12931, #12974, #12979 | condizione ridondante × 19; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12923 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=15, Na<=1) [RHS<=0.9]` | #12737, #12741, #12889, #12925, #12926, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12738, #12765, #12766, #12769, #12773, #12774, #12775, #12886, #12941, #12942, #13009 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12739, #12776, #12793, #12794, #12795, #12796, #12826, #12854, #12855, #12858, #12859, #12887, #12888, #12963, #12968, #12984, #12998, #13021 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12909 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #12742, #12781, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12745 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=3) [RHS<=0.9]` | #12746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12884, #12885, #12910, #12912, #12957, #13003, #13008 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12849 `K <- (Al<=1.2, Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #12757, #12783, #12803, #12807, #12808, #12810, #12836, #12838, #12839, #12840, #12841, #12944, #12947, #12951, #12955, #12958, #12961, #12962, #12982, #12992, #12995, #12996, #12997 | sbilanciata × 14; condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12989, #13012, #13013 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12764, #12779, #12868, #12869, #12892, #12893, #12943 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12784 `K <- (Al<=0.5, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.9]` | #12811 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12797, #12799, #12827, #12829, #12830, #12831, #12832, #13017 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12956 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #12848, #12959, #12980, #12981 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13007, #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12977 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #12983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13022 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #13158, #13576 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13024, #13025, #13029, #13048, #13049, #13053, #13056, #13066, #13085, #13087, #13147, #13152, #13178, #13230, #13232, #13244, #13246, #13250, #13252, #13253, #13254, #13255, #13256, #13258, #13259, #13338, #13339, #13342, #13423, #13424, #13426, #13428, #13433, #13452, #13453, #13484, #13485, #13492, #13493, #13494, #13495, #13524, #13525, #13559 | condizione ridondante × 39; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13026, #13027, #13031, #13050, #13051, #13052, #13086, #13144, #13260, #13575 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13105, #13106, #13145, #13146, #13148, #13151, #13156, #13157, #13164, #13177, #13243, #13247, #13257, #13290, #13337, #13341, #13343, #13425, #13437, #13438, #13440, #13483, #13488, #13489, #13490, #13545 | condizione ridondante × 27 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13032, #13277, #13474, #13478, #13479 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13033, #13045, #13075, #13096, #13168, #13174, #13186, #13187, #13188, #13190, #13191, #13192, #13212, #13236, #13307, #13317, #13318, #13371, #13400, #13401, #13406, #13408, #13409, #13481, #13482, #13561, #13568 | condizione ridondante × 27 |
| RHS=K, soglia 0.8 | #13272 `K <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=0.8]` | #13034, #13036, #13076, #13134, #13211, #13222, #13316 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13042 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=0.2, Si<=0.7, Type<=3) [RHS<=0.8]` | #13037, #13497, #13500 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13039, #13070, #13073, #13091, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13315, #13363, #13383, #13499 | condizione ridondante × 16 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13328, #13355, #13469, #13508 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13044, #13089, #13202, #13203, #13207, #13216, #13321, #13322, #13325, #13350, #13354, #13360, #13366, #13367, #13368, #13369, #13370, #13374, #13377, #13381, #13385, #13386, #13419, #13420, #13457, #13458, #13463, #13464, #13503, #13504 | condizione ridondante × 29; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13150 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.8]` | #13046, #13047, #13064, #13065, #13149, #13289, #13335, #13336, #13434, #13450, #13451 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13135, #13137, #13194, #13348, #13349 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13060, #13061, #13062, #13063, #13143, #13182, #13201, #13226, #13227, #13228, #13270, #13345, #13346, #13526, #13527, #13528, #13532, #13553 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415, #13516 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13071, #13078, #13234, #13294, #13376, #13475, #13505 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13214 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.8]` | #13072, #13301, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13365 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #13074, #13465 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517, #13519, #13571 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13171, #13295 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13122, #13124, #13205, #13502 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13094, #13162, #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13093, #13340, #13413, #13574 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13095, #13100, #13248, #13513, #13514, #13535, #13566, #13569 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13099, #13102, #13391, #13511, #13512, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13101, #13249, #13567 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390, #13397, #13398 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13114, #13116, #13165, #13274, #13275, #13297, #13302, #13305, #13306, #13309, #13311, #13312, #13353, #13417, #13496 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13140 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.4, Type<=0) [RHS<=0.8]` | #13117, #13138, #13141, #13351 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13118, #13125, #13127, #13136, #13195, #13557 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13560 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13405, #13555, #13558 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13120, #13123, #13131, #13132, #13133, #13206, #13219, #13221, #13308, #13319, #13320, #13323, #13352, #13358, #13359, #13459, #13462, #13501 | condizione ridondante × 18 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13220, #13296, #13310, #13326, #13347, #13357, #13361, #13362, #13375, #13384, #13421, #13460, #13461 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13155 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13159 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13334, #13427, #13435, #13487 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13163, #13285, #13444, #13523, #13582, #13583 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13507 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13170 `K <- (Al<=0.1, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13184 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13172, #13518, #13536 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13175, #13229, #13269, #13280, #13286, #13429, #13550, #13552 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13264, #13486, #13577 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #13344 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=0.8]` | #13179, #13439, #13491 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13204, #13209, #13213, #13217, #13303, #13304, #13314, #13372, #13379, #13382 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13378, #13380 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13238, #13240, #13407, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266, #13267, #13282 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13268, #13281, #13283 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13539 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430, #13431, #13449 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13543 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=12) [RHS<=0.8]` | #13432 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13448 `K <- (Al<=0.7, Ca<=1, ID<=3) [RHS<=0.8]` | #13522, #13546 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13586, #13685, #13738, #13739, #14003, #14004, #14198, #14199 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13681, #13682, #13684, #13687, #13740, #13743, #13747, #13968, #14005, #14086, #14089, #14119, #14279, #14281 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13589, #13649, #13744, #13748, #13788, #13816, #13953, #13979, #14027, #14049, #14075, #14090, #14123, #14187, #14317 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13590, #13597, #13599, #13693, #13694, #13696, #13826, #13990, #14145, #14304 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13591 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=13, Si<=0.4) [RHS<=0.7]` | #13593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13783, #14217, #14221 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #13598, #13600, #14146, #14253 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13605, #13701, #13704, #13814 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13608, #13702, #13804, #13891, #14127, #14132, #14133 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13803, #13809, #13849, #13892, #14128, #14131, #14134 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13611, #13725, #13731, #14059, #14269, #14283 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13839, #13886, #13947, #13989, #13994, #14041, #14139, #14143, #14243, #14270 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13613, #13615, #13618, #13728, #13749, #13752, #13753, #13998, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 15 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13726, #13963, #13999, #14288 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13727, #13729, #13770, #13772, #13939, #14112 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13617, #13730, #13771, #14054, #14055 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #14176 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13620, #13634, #13650, #13651, #13654, #13656, #13676, #13678, #13755, #13781, #13782, #13785, #13806, #13817, #13854, #13902, #13903, #13945, #13951, #13975, #13980, #14025, #14026, #14050, #14098, #14110, #14124, #14126, #14151, #14153, #14186, #14230, #14249, #14255, #14298, #14299, #14318 | condizione ridondante × 25; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13622, #13629, #13631, #13672, #13786, #13789, #13790, #13887, #13889, #13900, #13901, #13949, #13950, #13976, #14007, #14077, #14256 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13625 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.7]` | #13632, #13977, #13982, #13983 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13626, #13633, #13800, #13801, #13802, #13893, #13984, #13985, #13986, #14260 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #13797 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13627, #13630, #13791, #13799, #13981, #14006 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #13628, #13677, #13895, #13978, #13995, #14080, #14081, #14082, #14084, #14148, #14192, #14193, #14197, #14254, #14261 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13641 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #13763, #13851, #13897, #13923, #14258, #14303 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #14039, #14044, #14045, #14239, #14241, #14242, #14247 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13648, #13787, #13792, #13815, #14121, #14122, #14125, #14229 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #13652, #13653, #14085, #14087, #14088 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14017 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13657, #13658, #13769, #13932, #13956, #13957, #13958, #13959, #13960, #14015, #14016, #14019, #14023, #14117, #14118, #14275 | condizione ridondante × 8; sbilanciata × 8 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13955, #13961, #14102, #14292, #14293 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13818, #13881, #13883, #13884, #13935, #13936, #13964, #13966, #14012, #14013, #14034, #14066, #14096, #14142, #14271, #14273, #14278, #14314, #14316 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #13931, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14038 `K <- (Ba<=0, Mg<=1.3, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #13666, #13751 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14268 `K <- (Al<=0.6, Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #13669, #14037, #14040, #14237, #14238 | sbilanciata × 6 |
| RHS=K, soglia 0.7 | #13674 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #13671, #13855, #13973, #13974, #14079, #14149, #14184, #14185, #14188, #14189 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14259, #14297 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #13890, #14120, #14194, #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13691, #13719, #13720, #13762, #13896 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13715 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13692, #13718, #13820, #13898, #13921, #14302 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13710, #13711, #13777, #13911 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13723, #13831, #13872, #14326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14166 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13732, #14178 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #14158, #14169, #14236, #14284 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13735, #13874, #14028, #14063, #14064, #14104, #14282, #14287, #14296 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #14072, #14097 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13765 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #13764, #13766, #13767, #13848, #14052 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13773, #13774, #13912, #14042, #14099, #14101, #14294, #14295 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14200 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13779, #14201 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14076 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #13793, #13794, #13795, #13796, #13888, #13967, #14078, #14195, #14280 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13798 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #13808, #14129, #14130 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13819 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.5) [RHS<=0.7]` | #14252 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13825, #13830 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14009 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #13833, #13925, #13926, #13930, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13879, #13943, #14286 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13905, #13907, #13909, #14036, #14136, #14155, #14159, #14163, #14164, #14165, #14167, #14177, #14183, #14205 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13862, #13916 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13853 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #13924, #13927, #14008 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13857, #13859, #13906, #13908, #14137, #14160, #14206 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #13880, #13882, #14114 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14069, #14113, #14115 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #13904, #14035, #14053, #14161, #14162, #14170, #14171, #14172, #14173, #14174, #14179, #14180, #14181, #14203, #14204, #14207, #14211, #14212, #14213, #14214, #14215, #14244, #14248 | condizione ridondante × 23 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13987, #14011 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13933, #14022, #14060, #14070, #14276 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #14291 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13965 `K <- (Al<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #14094, #14109 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14083 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=11, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14191 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=0.7]` | #14196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14329, #14698, #14958 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14569, #14955, #14956, #14957, #14961, #15193 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #14683, #14880, #15375, #15383 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14332 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #15130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449, #15139 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14387, #14486, #14487, #14488, #14491, #14492, #14493, #14494, #14504, #14518, #14520, #14533, #14537, #14544, #14547, #14555, #14562, #14563, #14568, #14573, #14612, #14621, #14627, #14631, #14709, #14725, #14732, #14782, #14797, #14806, #14807, #14852, #14853, #14855, #14887, #14901, #14902, #14907, #14913, #14914, #15052, #15059, #15077, #15096, #15097, #15143, #15144, #15147, #15148, #15149, #15150, #15151, #15153, #15154, #15179, #15223, #15233, #15234, #15235, #15236, #15237, #15238, #15239, #15240, #15241, #15264, #15265, #15266, #15281, #15283, #15284, #15285, #15286, #15289, #15290, #15329, #15330, #15336, #15337, #15344, #15345, #15346, #15350, #15351, #15358 | condizione ridondante × 69; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14552, #14727, #14728, #14794 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357, #15359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14343 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14354, #14355, #14367, #14648, #14655, #15124 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14345, #14371, #14374, #14417, #14450, #14451, #14452, #14455, #14560, #14617, #14620, #14692, #14741, #14742, #14916, #14932, #15034, #15053, #15078, #15093, #15102, #15145, #15146, #15188, #15201, #15208, #15256, #15257, #15299, #15323, #15342, #15355 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #14513, #14514, #15209, #15211, #15221 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14347 `K <- (Al<=1, Ca<=1, Mg<=0.1, Na<=1.5, Type<=0) [RHS<=0.6]` | #14509, #14515, #15210 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14867 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14350, #14353, #14358, #14369, #14481, #14599, #14644, #14647, #14650, #14651, #14868, #14869 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14362 `K <- (Al<=0.8, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14351, #14831, #15000 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14352 `K <- (Al<=0.2, ID<=8, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14357, #14480, #14643, #14646, #15122, #15123 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645, #14877, #14996, #15001 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15002 `K <- (Ca<=2, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14361, #14836, #15003 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14365, #14366, #14414, #14482, #14653, #15004, #15173 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770, #14829, #15005 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14673, #14838, #14840 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14454, #14456, #14458, #14624, #14629, #14695, #14696, #14777, #15033, #15255 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14503, #14898, #14906, #15338 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14633, #14701, #14702, #15065, #15076, #15163, #15339 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14379, #14386, #14389, #14392, #14463, #14521, #15030, #15108, #15224 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14380, #14397, #14398, #14399, #14400, #14401, #14402, #14437, #14585, #14814, #14822, #14823, #14825, #14827, #14918, #15011, #15016, #15017, #15018, #15019, #15023, #15028, #15116, #15117, #15119, #15169, #15178, #15228 | condizione ridondante × 26; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14469 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #14382, #14412, #14446, #14447, #14468, #14472, #14522, #14591, #14812, #14820, #14821, #14826, #14835, #14842, #14888, #14889, #15008, #15024, #15105, #15106, #15109, #15126, #15167, #15175, #15180, #15229, #15287, #15365, #15366, #15367 | condizione ridondante × 20; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14384, #14403, #14448, #14464, #14478, #14523, #14581, #14594, #15082, #15107, #15177 | condizione ridondante × 11 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14425, #14686, #14711, #14712, #15098, #15129, #15244, #15252, #15272, #15376 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14390 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14391, #14393, #14395, #14396, #14407, #14408, #14409, #14410, #14411, #14413, #14416, #14579, #14817, #14818, #14819, #14839, #14841, #15047 | condizione ridondante × 9; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14394 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14404, #14405, #14406, #14816, #15009, #15010, #15012, #15021, #15044, #15045, #15046, #15225 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14415, #14602, #14689, #14706, #14771, #14828, #14846, #15013, #15014, #15015, #15121, #15160, #15171 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14441, #14538, #14540, #14541, #14716, #14717, #14719, #15083, #15084, #15086, #15133, #15137, #15181, #15183, #15191 | condizione ridondante × 15 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14718, #14721, #14722, #14723, #14942, #15036, #15091 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #14422, #15274 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14426 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14427, #14429, #14638, #14641, #14666, #14667, #14675, #14764, #14766, #14851, #14995, #15206, #15232, #15245, #15246, #15248, #15291 | sbilanciata × 8; condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14671, #14850, #15280 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14434, #14676, #14680, #15006 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14574, #14682, #14872, #14883, #15374 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14660 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15166 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #14457, #14697, #15162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15331 `K <- (Ca<=1, Na<=0, Si<=1.5) [RHS<=0.6]` | #14459, #14462, #14623, #14691, #15164, #15199, #15200 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14460, #14636, #14843, #15172, #15364, #15386 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14467, #14590, #14740 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14474, #14479, #14593, #14595, #14873, #15025, #15027, #15368 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14614 `K <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.6]` | #14476, #14577, #14608, #14864, #14879, #14882 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14496, #14505, #14517, #14808, #14809, #15212, #15213, #15307, #15308, #15309, #15310 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14497 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #15300, #15304 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #14970, #15155, #15202, #15320, #15340 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14748, #14751, #14752, #15195, #15196, #15220, #15321 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14556, #14746, #14749, #14779, #14781, #15215, #15222 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14508, #14512, #14516, #14804, #15296, #15297, #15302, #15303, #15305, #15306 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14511, #14743, #14755, #15325, #15326 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14714 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #14539, #14558, #14715, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14754, #14786, #14966, #15198, #15216, #15219, #15318 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14548, #14968, #15204, #15316, #15322 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14607, #14736, #14943, #14946, #14947, #14948, #14950, #14951, #14983, #14984, #14985, #14986, #15038, #15039, #15101, #15186, #15189 | condizione ridondante × 18 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14661, #14663, #15217 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #14704, #14705, #14824, #15020, #15031, #15110, #15120, #15125, #15170, #15372 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14586, #15022, #15029 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14589, #14609, #14703, #15267 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14596, #14597, #14598, #14757, #14761, #14762, #14763, #14765, #14847, #14848, #14991, #15227, #15247, #15249, #15293, #15294, #15295 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14600, #14759, #14760, #14767, #14768, #14769, #14992, #14993, #14994, #15007 | sbilanciata × 8; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14707 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=4, Si<=1.5) [RHS<=0.6]` | #14601, #15161, #15378, #15385 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14927 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14604, #14606, #14928, #14929, #14933, #14935, #14936, #14937, #15090, #15094 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14971 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.6]` | #14605, #14735, #14737, #14738, #14934, #14939, #14952, #14972, #14973, #15040, #15088, #15184, #15185, #15187 | sbilanciata × 7; condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14613 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #14734 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14634 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14784 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14640, #14642, #14670, #14997, #14998, #15292 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14652, #14657, #14731, #14870 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14658 `K <- (Al<=0.8, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.6]` | #14662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14844, #14854, #14871, #15174 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #14874, #14885, #15176, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14720, #14940, #14941, #14949, #15089, #15259 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14744, #14750 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14745, #14747, #14964, #14975, #15194, #15214, #15218, #15312 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14753, #15197 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14778, #14783 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14780, #15192, #15314 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15370 `K <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #14876, #14878, #15371 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14938, #14953, #15037 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14896 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.2) [RHS<=0.6]` | #14944 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14954, #14960 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14967, #15315, #15319 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15104 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #15057, #15260 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15072 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15276 `K <- (Al<=0.2, Ca<=1, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15398, #15442, #15463, #15533, #15603, #15622, #15625, #15635, #15663 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15414, #15415, #15433, #15434, #15441, #15443, #15453, #15454, #15457, #15488, #15489, #15495, #15497, #15499, #15520, #15528, #15537, #15538, #15600, #15611, #15612, #15615, #15621, #15624, #15637, #15647, #15648, #15656 | condizione ridondante × 28 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15390, #15435, #15455, #15479, #15491, #15506, #15510, #15569, #15638, #15657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15581 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0) [RHS<=0.5]` | #15393, #15403, #15467, #15578, #15602 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15394, #15396, #15428, #15429, #15522, #15545, #15591, #15599, #15654 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15531, #15532, #15547, #15618, #15619, #15629, #15630, #15649, #15653 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15481 `K <- (Al<=0.1, Mg<=0, Si<=0) [RHS<=0.5]` | #15406, #15459, #15475, #15516, #15540, #15549, #15556, #15564, #15566, #15575, #15577, #15579, #15590, #15616, #15617, #15627, #15631, #15651, #15661, #15662 | condizione ridondante × 20 |
| RHS=K, soglia 0.5 | #15416 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15448, #15462, #15465, #15570, #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15721, #15772, #15797, #15803, #15872, #15875, #15876, #15879 | condizione ridondante × 8 |
| RHS=K, soglia 0.4 | #15675 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #15681, #15722, #15723, #15770, #15789, #15791, #15824 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15817 `K <- (Al<=0.1, Mg<=0, Si<=0, Type<=1) [RHS<=0.4]` | #15679, #15683, #15684, #15710, #15711, #15713, #15714, #15715, #15755, #15767, #15780, #15781, #15783, #15784, #15786, #15816, #15832, #15858, #15860, #15861, #15862, #15863, #15874 | condizione ridondante × 23 |
| RHS=K, soglia 0.4 | #15686 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #15760 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15768 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15724, #15826 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15873 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #15735 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15782 `K <- (Al<=0.1, Mg<=0, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.4]` | #15828 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15891, #15900, #15917, #15918, #15958, #16007, #16009, #16016, #16020, #16022, #16031, #16032 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15903 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #15892, #15894, #15927, #15975, #15976, #15977, #15991, #15993, #15995, #15999, #16000, #16023, #16025, #16029, #16030 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15895, #15929, #15931, #15938, #15974 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #15907 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15897, #15898, #15916, #15932, #16008 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #16213 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #16045, #16054, #16087, #16089, #16131, #16172, #16173, #16174, #16204, #16222, #16225, #16235 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16046 `K <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #16169, #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16058, #16060, #16096, #16098, #16113, #16119, #16122, #16123, #16236 | condizione ridondante × 10 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245, #16259, #16272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #16374 `K <- (Al<=0.2, ID<=9, Mg<=0, Si<=0) [RHS<=0.1]` | #16299, #16305, #16306, #16311, #16312, #16313, #16347, #16350, #16351, #16375, #16385, #16391, #16393 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16482 `Ca <- (Fe<=15) [RHS<=11]` | #16479, #16481, #16483, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16485 `Ca <- (Mg<=1.5) [RHS<=10]` | #16489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16503, #16505, #16507 | condizione ridondante × 5 |
| RHS=Ca, soglia 9 | #16497 `Ca <- (Mg<=1.5, Si<=1.5) [RHS<=9]` | #16496, #16498, #16499, #16501 | sbilanciata × 4 |
| RHS=Ca, soglia 9 | #16506 `Ca <- (K<=1.5, Si<=1) [RHS<=9]` | #16502, #16504 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16510, #16513, #16519, #16521, #16524, #16527, #16528 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16514, #16516 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16515, #16525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16520, #16530, #16531, #16533, #16538 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16523 `Ca <- (Si<=0.2) [RHS<=8]` | #16529 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16558, #16559, #16595, #16618, #16620 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16580, #16581, #16585, #16606, #16607, #16610, #16627 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16586 `Ca <- (Al<=0.9, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16544, #16548, #16551, #16554, #16557, #16573, #16574, #16577, #16584, #16600, #16601, #16602, #16608, #16613, #16614, #16628 | sbilanciata × 11; condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16579, #16589 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16549, #16561 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16550, #16552, #16555, #16556, #16572, #16578, #16603, #16612 | condizione ridondante × 8 |
| RHS=Ca, soglia 7 | #16619 `Ca <- (Al<=0.2, ID<=15, K<=0.4) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16563 `Ca <- (ID<=6, Na<=1.1) [RHS<=7]` | #16564, #16596, #16598 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565, #16609, #16617, #16625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16568, #16569 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571, #16591 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16593, #16594, #16597 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16801 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #16630, #16683, #16756 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16632, #16633, #16656, #16660, #16662, #16665, #16666, #16667, #16674, #16675, #16694, #16714, #16735, #16736, #16737, #16740, #16742, #16746, #16747, #16751, #16752, #16753, #16754, #16761, #16763, #16767, #16768, #16770, #16774, #16776, #16778, #16781, #16799, #16800, #16808, #16809, #16811 | condizione ridondante × 25; sbilanciata × 12 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16669, #16686, #16760, #16765 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16638, #16670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16684, #16699, #16733, #16766, #16793 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640, #16757 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647, #16718 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16812 `Ca <- (Na<=1, Si<=0.2, Type<=4) [RHS<=6]` | #16645, #16648, #16678, #16716, #16720 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16649, #16677, #16693, #16709, #16710, #16711, #16712, #16729, #16730, #16731, #16786, #16803, #16807 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16782, #16788 | condizione ridondante × 12 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16653, #16657, #16658, #16659, #16661, #16663, #16664, #16723, #16738, #16739, #16741, #16750, #16764, #16772, #16773, #16775, #16780, #16789 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16655, #16680, #16698, #16758 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16745, #16749, #16794, #16796 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16685 `Ca <- (Al<=0.2, Si<=1.5, Type<=0) [RHS<=6]` | #16787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16688, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16743, #16813 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16815 `Ca <- (Al<=0.5, ID<=13, Na<=0) [RHS<=5]` | #16816, #17114, #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16817 `Ca <- (Al<=0.4, ID<=4, Na<=1.5) [RHS<=5]` | #17115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17116, #17192 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16821 `Ca <- (Al<=0.1, ID<=15, Na<=0.6) [RHS<=5]` | #16961, #16990, #17054, #17091 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16822, #16829, #16830, #16831, #16832, #16853, #16917, #16932, #16943, #16992, #17019, #17041, #17076, #17079, #17137 | condizione ridondante × 15 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824, #16845, #16897, #16898, #16997, #17028, #17044, #17125, #17139, #17159 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #16825, #17059, #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16933, #17020, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #17148 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16901 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #16836, #16837, #16838, #16842, #16871, #16872, #16883, #16884, #16904, #16905, #16907, #16908, #16910, #16911, #16926, #16954, #16955, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17068, #17075, #17092, #17093, #17094, #17096, #17097, #17098, #17105, #17107, #17143, #17144, #17146, #17160, #17163, #17165, #17168, #17169, #17175, #17176, #17196, #17197, #17198, #17199 | condizione ridondante × 48; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16869, #16870, #16886, #16906, #16909, #16924, #16925, #16931, #16935, #16938, #16939, #16940, #16941, #16948, #16956, #16957, #16991, #17023, #17027, #17032, #17034, #17035, #17036, #17037, #17038, #17039, #17042, #17069, #17095, #17106, #17109, #17120, #17145, #17155, #17161, #17162, #17164, #17166, #17167, #17177 | condizione ridondante × 30; sbilanciata × 10 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #16844, #16921, #16923, #16993, #17031, #17033, #17077, #17141, #17142, #17154 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 5 | #16846 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #17004, #17006, #17007, #17065 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16848, #16896, #16978, #16980, #17071, #17171, #17173 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16851, #16852, #16856, #16874, #16877, #16974, #16976, #16977, #16981, #17128, #17131, #17132, #17178 | condizione ridondante × 14 |
| RHS=Ca, soglia 5 | #17083 `Ca <- (Al<=0.2, ID<=14, Si<=0.6) [RHS<=5]` | #16850, #16875, #16975 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #16985, #17118, #17127, #17189, #17193 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16963 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #16858, #16966 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862, #16969 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16863, #17045, #17147 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16996 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #16864, #16867, #16964 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #16873, #16878, #16973, #17055 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16998 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16885, #16903, #16947, #17152 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16887, #16889, #16890, #16892, #16970, #16971, #17049, #17052, #17053 | condizione ridondante × 4; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17051 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #16888, #16916, #16972, #17050 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16899, #16930, #16946, #16994, #17074, #17078, #17156 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17135 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #16912, #16914, #17024, #17025, #17026, #17133, #17138 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16913, #16945, #17021, #17022, #17029, #17070, #17134, #17157 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17136 `Ca <- (Al<=0.3, Ba<=0, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17018 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17030, #17140 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16934 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5) [RHS<=5]` | #16942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17080 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16959, #16960, #17063 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #16979, #16989, #17090 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17191 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043, #17151 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #17100, #17172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17117, #17129 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #17149 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17086 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #17088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17409, #17539, #17540, #17628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17206, #17220, #17364, #17365, #17431, #17442, #17499, #17535, #17577 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17285, #17334, #17363, #17370, #17429, #17533, #17610 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476, #17592, #17596 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17211 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #17222, #17594 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17213 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17247, #17249, #17250, #17253, #17255, #17257, #17273, #17275, #17282, #17323, #17327, #17328, #17336, #17357, #17376, #17387, #17388, #17389, #17416, #17423, #17424, #17426, #17448, #17449, #17456, #17457, #17458, #17460, #17463, #17465, #17466, #17527, #17528, #17532, #17549, #17558, #17559, #17562, #17565, #17603, #17617, #17619, #17621, #17644, #17649, #17652, #17653, #17667 | condizione ridondante × 48 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17216, #17238, #17284, #17332, #17356, #17368, #17369, #17371, #17475, #17478, #17480, #17486, #17512, #17534, #17557, #17560, #17591, #17609, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 23 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471, #17548 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17433, #17441, #17547, #17575, #17606, #17616, #17645 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17223, #17315, #17675, #17676 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17482 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17224, #17312, #17515 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17597 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #17225, #17314, #17374 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17630 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #17226 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17227, #17228, #17507, #17633 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17229, #17237, #17271, #17590 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17395, #17408, #17520, #17626, #17627, #17629 | condizione ridondante × 4; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396, #17406, #17503, #17632 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400, #17583 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17556 `Ca <- (K<=1, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=4]` | #17246, #17248, #17252, #17258, #17274, #17276, #17277, #17278, #17280, #17283, #17321, #17322, #17324, #17325, #17326, #17330, #17333, #17335, #17337, #17338, #17339, #17342, #17358, #17360, #17362, #17443, #17444, #17445, #17446, #17447, #17450, #17451, #17459, #17461, #17464, #17467, #17468, #17469, #17470, #17501, #17510, #17529, #17530, #17531, #17543, #17544, #17545, #17555, #17561, #17563, #17564, #17598, #17601, #17611, #17615, #17636, #17637, #17638, #17654, #17666, #17668, #17669, #17671, #17672 | condizione ridondante × 38; sbilanciata × 26 |
| RHS=Ca, soglia 4 | #17251 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #17595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17256, #17279, #17420, #17425, #17428, #17472, #17473, #17474 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261, #17311 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17269, #17270, #17272, #17401, #17402, #17584, #17585, #17635 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17484, #17513 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17492 `Ca <- (K<=0.3, Na<=1.4, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17293, #17301, #17302, #17392, #17490 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17491 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17350 `Ca <- (Al<=0.3, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17291, #17305, #17347 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298, #17306 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17488, #17495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17319 `Ca <- (Mg<=1.5, Na<=0.3, Type<=0) [RHS<=4]` | #17300, #17498, #17500 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17662 `Ca <- (ID<=15, Na<=0.2, Si<=0.5) [RHS<=4]` | #17308, #17573 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17329, #17579, #17580, #17581 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17375, #17379, #17391, #17546, #17604, #17640 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17341, #17344, #17361, #17381, #17382, #17384, #17462, #17553, #17600, #17605, #17641, #17642, #17643, #17646, #17647, #17655, #17670 | condizione ridondante × 9; sbilanciata × 8 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17348, #17489 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613, #17674 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17372 `Ca <- (K<=0, Na<=0.4, Si<=1.3) [RHS<=4]` | #17373, #17386, #17481, #17483, #17497, #17524 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385, #17523 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17418, #17623, #17639 | sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17505, #17586 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17569 `Ca <- (ID<=4, K<=0.2, Na<=1.3) [RHS<=4]` | #17508 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17570 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #17509 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #17680, #17996, #17999, #18000, #18397, #18398, #18634, #18639, #18723, #18724, #19011, #19014 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #18401 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17681, #17730, #17740, #17741, #17846, #17847, #18377, #18378, #18396, #18632, #18665, #19015, #19016, #19019 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17682, #17985, #18381, #18630, #19002, #19005, #19009, #19069, #19070 | condizione ridondante × 4; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18503 `Ca <- (ID<=13, K<=1.5, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17684, #17685, #17686, #17980, #17981, #17984, #17986, #17992, #18286, #18292, #18293, #18299, #18300, #18301, #18302, #18303, #18304, #18473, #18492, #18493, #18496, #18504, #18506, #18507, #18512, #18705, #18706, #18707, #18713, #18715, #18716, #18760, #18763 | condizione ridondante × 20; sbilanciata × 13 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #17687, #17963, #18480, #18490, #18753, #18857, #19110 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17688, #17691, #17699, #17702, #17808, #17818, #17819, #17820, #17957, #18061, #18070, #18099, #18110, #18144, #18210, #18330, #18334, #18338, #18339, #18349, #18405, #18406, #18411, #18417, #18426, #18427, #18428, #18438, #18439, #18555, #18556, #18565, #18567, #18773, #18793, #18816, #18820, #18832, #18915, #18924 | condizione ridondante × 24; sbilanciata × 16 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17689, #17696, #17885, #17934, #18655 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #17783, #17787, #17788, #18012, #18028, #18029, #18078, #18213, #18241, #18242, #18244, #18258, #18316, #18329, #18336, #18514, #18515, #18516, #18521, #18687, #18938, #18939, #18942, #18948, #18977, #19042, #19078, #19093, #19116, #19122, #19123 | condizione ridondante × 36 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18009, #18269, #18353, #18415, #18456, #18730, #18866, #18943, #18996, #19086 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #18688, #19080, #19136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #17701, #17703, #17721, #17830, #17931, #17932, #17942, #17943, #18100, #18115, #18209, #18216, #18276, #18346, #18410, #18424, #18425, #18432, #18442, #18546, #18547, #18559, #18560, #18742, #18780, #18790, #18824, #18825 | condizione ridondante × 19; sbilanciata × 10 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17698, #17700, #17881, #17955, #18231, #18270, #18271, #18272, #18337, #18454, #18550, #18674, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18868, #18944, #18945, #18950, #18994, #19052, #19053, #19054, #19082 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #18307, #18308, #18309, #18585, #18588, #18590, #18591, #18592, #18650, #18764 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18295, #18296, #18382, #18491, #18502, #18589, #18701, #18702, #18704, #18727, #18858 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17712, #17713, #17769, #17770, #17771, #17773, #17774, #17775, #17776, #17777, #17959, #17975, #17988, #17989, #17990, #17995, #18298, #18495, #18508, #18509, #18511, #18696, #18700, #18708, #18711, #18712, #18717, #18718, #18759, #18762, #18859, #18860, #18861, #18863, #18864, #18865, #18957, #19032, #19104, #19111, #19112 | condizione ridondante × 40; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18726 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #17714, #18582, #18636, #18695, #18761, #19012 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #18423, #18607, #18997 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17914, #18138, #18150, #18180, #18249, #18252, #18595, #18971, #18978, #18982, #18998 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #17793, #17794, #18077, #18107, #18173, #18184, #18188, #18676, #18787, #18932, #18954, #18955, #18956, #18974, #18976, #18980, #18983, #18989, #18990, #18991, #19114 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17779 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #17720, #18228, #18356 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17993 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=3]` | #17723, #19135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #17726, #17835, #18666, #19020, #19021 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17727, #17728, #17729, #17731, #17732, #17733, #17739, #18663, #18669, #19095 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18670 `Ca <- (Al<=1, Ba<=0, ID<=9, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18311, #18728, #19098 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #18668 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17738, #18671, #19102 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #17752, #17991, #18399, #18422, #18474, #18602, #18633, #18847, #18849, #18853, #18856, #18877, #18972, #19108, #19109 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #17750, #17852, #17854, #17855, #17856, #18006, #18155, #18284, #18371, #18372, #18385, #18386, #18387, #18388, #18389, #18487, #18871, #18881 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364, #18505, #18890 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17753, #17849, #17850, #17851, #17853, #18004, #18373, #18383, #18384, #18879 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #17755, #18157, #18159, #18283, #18285, #18369, #18376, #18875 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #17756, #18007, #18263, #18374, #18400, #18488, #18889, #19013, #19025, #19029 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19004 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #17841, #17967, #19033, #19113 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #17758, #18239 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17759, #17763, #17765, #17766, #17768, #17880, #17893, #17895, #17899, #17907, #17908, #17909, #18358, #18598 | sbilanciata × 7; condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17894, #17901, #18243, #18572 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18617 `Ca <- (K<=0.1, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17762, #17911, #18606, #18618 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18234 `Ca <- (Al<=0, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #17764, #18238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18975 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #17767, #17866, #17898, #17900, #18933 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17772, #17974, #17979, #17983, #18291, #18501, #18703, #18709 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #18573 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17784, #17789, #18577, #19124 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17785, #17812, #17814, #17950, #18167, #18174, #18248, #18402, #18404, #18440, #18463, #18464, #18519, #18830, #19035 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786, #18513, #18518, #18520, #18523 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #17795, #17822, #17925, #17927, #17944, #17951, #17958, #18026, #18046, #18047, #18049, #18057, #18058, #18059, #18074, #18090, #18108, #18112, #18116, #18118, #18124, #18125, #18128, #18140, #18168, #18182, #18433, #18435, #18444, #18457, #18459, #18460, #18684, #18689, #18690, #18811, #18815, #18823, #18826, #18837, #18846, #18910, #18917, #18920, #18921, #18922, #18926, #19036, #19037, #19118, #19128, #19130, #19131, #19132 | condizione ridondante × 45; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #17796, #17797, #17798, #17799, #17800, #17804, #17806, #17807, #17811, #17825, #17829, #17831, #17832, #17833, #17834, #17919, #17923, #17924, #17930, #17935, #17936, #17937, #17938, #17939, #17945, #17946, #17947, #17956, #18018, #18019, #18021, #18022, #18023, #18027, #18030, #18031, #18032, #18040, #18041, #18044, #18045, #18048, #18052, #18053, #18054, #18055, #18063, #18064, #18071, #18083, #18084, #18085, #18086, #18087, #18089, #18091, #18092, #18093, #18094, #18095, #18096, #18097, #18098, #18101, #18103, #18104, #18109, #18113, #18114, #18126, #18127, #18130, #18134, #18135, #18136, #18142, #18143, #18147, #18151, #18153, #18170, #18171, #18172, #18181, #18183, #18185, #18187, #18190, #18195, #18197, #18198, #18200, #18201, #18207, #18333, #18429, #18430, #18431, #18436, #18437, #18441, #18458, #18527, #18541, #18543, #18551, #18552, #18554, #18621, #18622, #18623, #18624, #18625, #18627, #18682, #18683, #18686, #18767, #18768, #18770, #18791, #18792, #18803, #18804, #18805, #18810, #18812, #18813, #18840, #18893, #18894, #18895, #18896, #18897, #18898, #18899, #18901, #18903, #18904, #18907, #18911, #18912, #18919, #18928, #18962, #19034, #19039, #19046, #19120, #19121, #19134 | condizione ridondante × 138; sbilanciata × 13 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17802, #17803, #17823, #18062, #18192, #18194, #18900, #18961 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #18517, #18677, #19040 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #17809, #18176, #18215, #18326, #18462, #18652, #18691, #18735, #18743, #18749, #18785, #18797, #18960, #19044, #19055, #19056, #19057, #19065, #19125 | condizione ridondante × 14; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #17810, #17821, #17920, #17921, #17940, #17941, #18016, #18017, #18020, #18025, #18035, #18036, #18037, #18050, #18051, #18065, #18066, #18072, #18073, #18105, #18106, #18123, #18131, #18132, #18133, #18152, #18169, #18196, #18205, #18214, #18315, #18317, #18325, #18328, #18345, #18347, #18409, #18553, #18626, #18678, #18681, #18693, #18694, #18736, #18745, #18748, #18751, #18769, #18781, #18782, #18783, #18788, #18789, #18809, #18821, #18841, #18842, #18902, #18905, #18913, #19038, #19043, #19059, #19060, #19061, #19063, #19064, #19119, #19127 | condizione ridondante × 52; sbilanciata × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18178 `Ca <- (K<=1.1, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=3]` | #17813, #17815, #17816, #17817, #18137, #18139, #18146, #18179, #18250, #18253, #18256, #18596, #18648, #18807, #18833, #18834, #18836 | condizione ridondante × 8; sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18412 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #17824, #17952, #18549, #18557, #18566 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18067, #18102, #18274, #18335, #18350, #18563, #18779, #18802, #18827, #18925, #19041, #19058 | condizione ridondante × 12; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #17836, #17837, #17842, #17843, #17844, #17848, #17860, #18873 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #17838, #17839, #17840, #17997, #18005, #18368, #18379, #18390, #19006, #19023, #19024, #19026, #19028 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18282, #19067, #19068 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18236, #18619 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17862, #18015, #18056, #18661, #18986, #19075, #19084, #19133 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889, #18654 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18449 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #17864, #18660 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18235, #18362 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17867, #17868, #17875, #18227 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18361, #18363, #18608 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872, #17902, #17904, #17905, #17906, #18237, #18603, #18616 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17874, #17878, #17879, #17888, #17897, #18611, #18931, #18953, #18988 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #17877, #18080, #18081, #18604, #18752, #18951, #18952, #19000 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #17882, #17884, #18129, #18332, #18568, #18733, #18741, #18747, #19126 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17886 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18609 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18230, #18610, #18615 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #17917, #18222, #18255, #18985, #19074, #19089, #19090 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #18229, #18257, #18659, #18981, #19081 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #17922, #18279 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18526 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.4, Si<=0.9) [RHS<=3]` | #17928, #18524, #18525, #18536, #18539, #18540, #18548, #18918 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #17929, #18193, #18211, #18212, #18217, #18651, #18784, #18794, #18795, #18796, #18798, #18819, #18959 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17948, #17949, #17954, #18060, #18117, #18141, #18434, #18445, #18446, #18844, #18923, #18927 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18111, #18528, #18530, #18542, #18731, #18817 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18854, #18885 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19105 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #17964, #18467 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #17994, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #17969, #17971, #17973, #18294, #18305, #18394, #18468, #18470, #18471, #18584 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18878 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #17972, #17976, #18161, #18163, #18395, #18638, #18874, #19071 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #17978, #19008 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18288, #18289, #18500, #18710 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19094 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=3]` | #18011, #18033, #18075, #18088, #18203, #18318, #18320, #18535, #18537, #18538, #18620, #18685, #18908, #18916, #18936, #18946, #18947, #18949, #18964, #18966, #18979, #19047, #19050, #19077, #19115 | condizione ridondante × 17; sbilanciata × 8 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18013, #18014, #18024, #18034, #18042, #18191, #18199, #18204, #18206, #18322, #18331, #18354, #18545, #18679, #18680, #18765, #18771, #18772, #18774, #18799, #18800, #18906, #18909, #18914, #18958, #18963, #18965, #18967, #18968, #19045, #19048, #19051, #19062, #19117, #19129 | condizione ridondante × 32; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18038, #18343, #18570, #18575, #18580, #18822 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18068, #18202, #18319, #18529, #18532, #18533, #18534, #18544, #18801, #19049, #19066 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18414 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #18069, #18408, #18443, #18564, #18818 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18407 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #18076, #18531 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18120, #18121, #18122, #18348, #18558, #18673, #18845, #18935, #18992, #19072, #19083, #19087, #19088 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18164 `Ca <- (ID<=13, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18154, #18162 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #18156, #18158, #18160, #18280, #18281, #18510, #18862, #18876 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18391 `Ca <- (Al<=0.4, ID<=15, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #18165, #18375 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18166 `Ca <- (K<=1.5, Mg<=1.5, Si<=0, Type<=1) [RHS<=3]` | #18265, #18835, #18993 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18208, #18692, #18766, #18984 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18448 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #18220, #18267, #18594 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18658 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18226, #18937, #19076 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18254 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Si<=0.1) [RHS<=3]` | #18240, #18266, #19001 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18275, #18277, #18278, #18321, #18340, #18342, #18351, #18352, #18744 | sbilanciata × 9 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18646 `Ca <- (Al<=0.9, ID<=4, K<=0.2, Na<=0.8) [RHS<=3]` | #18297, #18306, #18929 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18310, #18365, #19103 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312, #18367 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19101 `Ca <- (Ba<=0, ID<=12, Na<=0.8, Si<=0.2) [RHS<=3]` | #18313, #18370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18583 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18380, #18729 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18403, #18561, #18562 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18476, #18481, #18494, #18887, #18891 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18477 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #18478, #18643, #18645, #18888 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18628, #18640, #18641, #18642, #18647, #18870, #18882, #18883, #19018 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 3 | #18586 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18587, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19141, #19278, #19279, #19280, #19281, #19322, #19329, #19425, #19436, #19570, #19574, #19591, #19648, #19899, #19914, #20356, #20473, #20492, #20787, #20827, #20839, #20844, #20847, #20889, #20909, #20910, #21042, #21086, #21153, #21154 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19149, #19152, #19153, #19420, #19622, #19718, #19731, #20439, #20440, #20877, #20882, #20883, #20887, #21005, #21047, #21387, #21395, #21403, #21459, #21460, #21466, #21468, #21469 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19140 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #19737, #20442, #21399, #21464, #21472, #21473 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495, #21050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19654, #19746, #19747, #20168, #21268, #21398 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20895 `Ca <- (Al<=0.1, ID<=8, K<=0, Na<=1.5) [RHS<=2]` | #19145, #19415, #20947, #21401 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #20606, #20957 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19148, #19213, #19223, #19225, #19399, #19400, #19413, #19423, #19429, #19440, #19445, #19692, #19720, #19723, #19724, #20176, #20178, #20179, #20881, #20899, #20941, #21004, #21035, #21036, #21094, #21264, #21303, #21308, #21410, #21411 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19151, #19403, #19738 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19416, #19437, #21404 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #20782 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19238, #19453, #19920, #19967, #20783 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20469 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=2]` | #19159, #19160, #19181, #19218, #19219, #19226, #19227, #19305, #20462, #20475, #20791, #20812, #20817, #20818, #21095, #21096, #21160, #21283 | sbilanciata × 16; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #19709, #19710, #20423, #20424, #20450, #21420, #21522, #21561 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #19162, #19235, #20792, #20793 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #21419, #21424 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19172, #19180, #19717, #19725, #19727, #19730, #19732, #19734, #19735, #21021, #21374, #21386, #21388, #21521 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19165, #19168, #19294, #19297, #19298, #19299, #19311, #19312, #19315, #19664, #19668, #19670, #19681, #19683, #19686, #19687, #19689, #19691, #21002, #21008, #21080, #21288, #21297, #21299 | condizione ridondante × 24 |
| RHS=Ca, soglia 2 | #19167 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.3) [RHS<=2]` | #19170, #19171, #19306, #19313, #19316, #19319, #19320, #19678, #19685, #19694, #19695, #20628, #20629 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19240, #19256, #19314, #19680, #19690, #20798, #21003, #21013, #21020, #21162 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19173, #19174, #19178, #19643, #19712, #19715, #20470, #20472, #20815, #21370 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19644, #19663, #20816, #21040 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19642 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19176 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19177, #20471 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19251, #19295, #19633, #19634, #20459, #20796, #20799, #20800, #21011, #21015, #21016, #21161, #21163, #21164 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #20528, #20665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19183 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #20332, #20523, #20570, #20675, #21181, #21430 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #19189, #19935, #19955, #20054, #20330, #20671, #21320, #21348, #21444 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19558, #19911, #20524, #20560, #20700 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #19395, #19490, #19527, #19528, #19529, #19530, #19553, #19563, #19840, #19841, #19843, #19847, #19848, #19849, #19850, #19894, #20015, #20056, #20057, #20058, #20206, #20238, #20295, #20296, #20297, #20298, #20312, #20343, #20564, #20720, #20721, #20722, #20728, #20749, #20762, #20925, #21100, #21115, #21131, #21246, #21332, #21336, #21433 | condizione ridondante × 42; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19187, #19345, #19346, #19349, #19350, #19354, #19355, #19357, #19756, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #19924, #19991, #20345, #20380, #20389, #20507, #20715, #20716, #20766, #20978, #21134, #21321, #21325, #21478, #21497 | condizione ridondante × 31 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #19188, #19192, #19263, #19493, #19514, #19544, #19545, #19846, #19879, #19910, #19993, #20294, #20342, #20415, #20508, #20561, #20569, #20590, #20620, #20764, #20928, #21322, #21493 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19190, #19502, #19886, #19887, #19983, #20518, #21500 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19465, #19492, #19515, #19552, #19560, #19880, #19905, #19932, #19978, #19981, #19982, #19996, #19998, #20340, #20341, #20351, #20352, #20407, #20413, #20513, #20514, #20519, #20549, #20562, #20571, #20576, #20582, #20688, #20927, #21098, #21133, #21144, #21318, #21327, #21328, #21448, #21457, #21475 | condizione ridondante × 39 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19197, #19261, #19262, #20794, #21083, #21376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19196, #19726, #19728, #20417, #21173, #21329 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21414 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #19201, #21423 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19202, #19203, #19233, #19269, #19276, #19277, #20111, #20394, #20443, #21394 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19204 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19266, #19268 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19205, #19711, #21379 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19206 `Ca <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=2]` | #20538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19207, #19215, #19216, #19217, #19290, #19317, #20171, #20416, #20780, #20913, #20951, #20998, #21165, #21462 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #19427, #19616, #19649, #20174, #20369, #20542, #20838, #20888, #20949 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20992 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19210, #19214, #19310, #21009, #21010, #21075, #21084 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19284, #19617, #19623, #19655, #19740, #19741, #19742, #20422, #20633, #20634, #20879, #20933, #20993, #21391, #21413, #21558, #21560 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #19638, #20640, #20652, #21006, #21028, #21078, #21167 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21023 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #19220, #21170 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20649 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #19221, #19222, #19304, #20420, #20427, #20429, #20433, #20643, #20646, #20650, #21027, #21034 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19224, #19409, #19411, #19414, #20893, #21279, #21280 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19228, #19237, #19241, #19250, #19252, #19254, #20453, #20456, #20457, #20785, #20788, #20795, #20797, #20813, #21012, #21014, #21025, #21026, #21033, #21076, #21082, #21092, #21093 | condizione ridondante × 23 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19257, #19258, #19259, #19260, #19603, #19604, #19605, #19613, #20454, #20458, #21295, #21306 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20530 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #19234, #19405, #20166, #20172, #20468, #20533, #20543 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602, #20805 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19239, #19242, #19243, #19244, #19245, #19246, #19247, #19248, #19253, #19606, #19607, #19608, #19610, #19612, #20390, #20460, #20463, #20465 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19249, #19611, #20802, #20810, #20811, #21301 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20834 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #19271, #19564, #19565, #19588, #19593, #19760, #19761, #19908, #20003, #20855, #21135 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19272, #19273, #19274, #19566, #19568, #19569, #19581, #19657, #19773, #19781, #19824, #19828, #19856, #19859, #19865, #19866, #19867, #19882, #20302, #20823, #20824, #20829, #20830, #21530, #21540 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20480 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19275, #19589, #19658, #20835, #20854 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20383, #20385, #20821, #20905 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19285, #19706, #21559, #21563 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #19286, #19666, #19667, #20180, #20437, #20438, #20781, #21000, #21001, #21286, #21287 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20995 `Ca <- (Al<=0.7, ID<=15, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #19287, #19288, #19289, #19291, #19292, #19293, #19307, #19308, #19309, #19676, #19677, #19679, #19682, #19684, #19693, #19696, #19697, #19698, #19699, #19700, #19701, #19702, #19703, #21285, #21292, #21293, #21294, #21296, #21300 | condizione ridondante × 29 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19296, #19300, #19301, #19302, #19303, #19688, #20421, #20430, #21030, #21298 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #19318, #19410, #19412, #19424, #19640, #19671, #20418, #20426, #20428, #20435, #20632, #20644, #20648, #21029, #21032, #21168 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #20365, #20619 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19323 `Ca <- (Al<=0, K<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19586 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #20504 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19328, #19398, #19434, #19575, #20127, #20335, #20357, #20482, #20929, #20948, #20954, #20958, #21071, #21275, #21323, #21511 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19333, #19707, #19736, #19765, #20004, #20635, #20853, #20880, #20959, #20996, #21077, #21330 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19338, #19342 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20856, #20867 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19340, #19380, #19382, #19384, #19769, #19770, #19803, #19819, #19820, #19821, #19823, #19863, #20009, #20077, #20089, #20200, #20204, #20221, #20222, #20223, #20224, #20226, #20236, #20286, #20674, #20689, #20705, #20752, #20768, #20857, #21189, #21190, #21217, #21218, #21219 | condizione ridondante × 34; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20379 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #19341, #19343, #19353, #19358, #19468, #19485, #19550, #19590, #19767, #19774, #19789, #19877, #19883, #19884, #19928, #19929, #19939, #20128, #20158, #20227, #20288, #20289, #20405, #20554, #20556, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20840, #20861, #20865, #20875, #20907, #20969, #20970, #20972, #20980, #21151, #21392, #21426 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19383, #19387, #19456, #19496, #19772, #19788, #19806, #19822, #20079, #20225, #20233, #20234, #20235, #20290, #20373, #20730, #20733, #20734, #20745, #20860, #20966, #20982, #21187, #21192, #21529, #21536 | condizione ridondante × 27; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19347, #19348, #19351, #19352, #19851, #19852, #19853, #19903, #19904, #19927, #19966, #20100, #20306, #20708, #20723, #20724, #20760, #20866, #20871, #20872, #20873, #20963, #21186, #21243, #21244, #21257 | condizione ridondante × 26 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19356, #19870, #19936, #20320, #20386, #20761, #20771, #21481, #21495, #21537 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #19360, #20623, #20777, #21393 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19362, #19374, #19375, #19379, #19497, #19509, #19546, #19816, #19885, #20035, #20049, #20050, #20059, #20072, #20081, #20082, #20083, #20095, #20106, #20107, #20196, #20209, #20585, #20596 | condizione ridondante × 19; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19363, #19364, #19368, #19369, #19370, #19371, #19372, #19373, #19388, #19393, #19394, #19488, #19491, #19498, #19507, #19513, #19520, #19525, #19526, #19531, #19532, #19543, #19548, #19557, #19810, #19813, #19830, #19832, #19838, #19854, #19888, #19891, #20020, #20021, #20026, #20028, #20033, #20034, #20036, #20044, #20052, #20060, #20067, #20078, #20085, #20086, #20087, #20091, #20094, #20099, #20105, #20207, #20208, #20210, #20216, #20271, #20272, #20274, #20275, #20303, #20558, #20584, #20591, #20595, #20664, #20673, #20677, #20686, #20687, #20703, #20704, #20706, #20707, #20711, #20713, #20725, #20738, #20741, #20742, #20743, #20744, #20750, #20756, #20757, #21180, #21183, #21184, #21208, #21209, #21210, #21213, #21223, #21231, #21233, #21234, #21235, #21240, #21241 | condizione ridondante × 97; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21182 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7, Type<=1) [RHS<=2]` | #19365, #19366, #19367, #20068, #20069, #20070, #21194, #21195, #21196, #21197, #21198, #21199, #21200, #21224, #21249 | sbilanciata × 10; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19855 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19376, #20041, #20043 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21432 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=2]` | #19378, #20008, #20051, #20062, #20088, #20096, #20101, #20102, #20587, #20588, #20592, #21335 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19381, #19389, #19391, #19517, #19535, #19536, #19759, #19811, #20071, #20075, #20090, #20092, #20260, #20261, #20262, #20329, #20331, #20510, #20512, #20586, #20685, #20702, #20754, #20921, #20924, #20926, #21101, #21102, #21104, #21105, #21106, #21119, #21125, #21239, #21333, #21337, #21341, #21346, #21347, #21349, #21350, #21436, #21438, #21443, #21449, #21451 | condizione ridondante × 44; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19385, #19801, #20219, #20371, #20693, #20759, #21215 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20372, #20680, #20682, #20699, #20729, #21191, #21221, #21528 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20148 `Ca <- (K<=0.5, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #19390, #19946, #19948, #20122, #20124, #20125, #20138, #20140, #20143, #20145, #20147, #20149, #20151, #20155, #20156, #20159, #20162, #20187, #20189, #20190, #20191, #20243, #20244, #20248, #20249, #20252, #20254, #20263, #20264, #20265, #20266, #20278, #20279, #20309, #20310, #20311, #20314, #20315, #20316, #20317, #20318, #20574, #20589, #20594 | condizione ridondante × 28; sbilanciata × 16 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19392, #19482, #19487, #19494, #19508, #19542, #19547, #19815, #19872, #20030, #20040, #20046, #20047, #20065, #20197, #20199, #20273, #20276, #20550, #20737, #20739 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19397, #19406, #19407, #19408, #20529, #20532, #20960, #21269, #21517, #21518 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19402, #19404, #19433, #19446, #19739, #21470, #21471 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20886 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #20484, #20499, #20890, #21508 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20884 `Ca <- (Al<=0, ID<=15, K<=0.1, Na<=1.1) [RHS<=2]` | #19418, #19442, #19443, #20896 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19421, #19435, #20173, #20609, #20940 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428, #21263, #21406 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #21261, #21274, #21409 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19432, #19719, #19721, #19722, #20441, #21039, #21385 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897, #20936 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19439, #20944 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441, #21402 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21265 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #19444, #19651, #19673, #20177, #20637, #20645 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19449, #19486, #19941, #19979, #20120, #20160 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19450, #20339 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484, #19942, #19943, #19944, #19976, #20325, #21357, #21427, #21546 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19452, #19475, #19478, #19921, #19956, #19960, #19961, #19980, #20130, #20146, #20150, #20327, #20917, #21062, #21136, #21313 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #19454, #19483, #19947, #19950, #19951, #19952, #19953, #19959, #20245, #20246, #20247, #20251, #20253, #20277, #20328, #21099, #21120, #21121, #21140, #21185, #21225, #21226, #21227, #21228, #21242, #21253 | condizione ridondante × 26 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19455, #19463, #19467, #19480, #19495, #19510, #19512, #19554, #19562, #19757, #19812, #19837, #19881, #19890, #19900, #20184, #20217, #20259, #20552, #20578, #20579, #20581, #20695, #20919, #20923, #21112, #21114, #21236, #21237, #21238, #21245, #21450 | condizione ridondante × 31; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19457, #19462, #19481, #19534, #19889, #20098, #20108, #20334, #20336, #20337, #20350, #20572, #20575, #20593, #20701, #20727, #20763, #20765, #20920, #20922, #21118, #21201, #21202, #21222, #21339, #21340, #21342, #21343, #21344, #21345, #21437, #21439, #21453 | condizione ridondante × 32; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19458, #19459, #19469, #19499, #19500, #19521, #19522, #19523, #19524, #20019, #20022, #20023, #20045, #20103, #20104, #20583, #20668, #20709, #20753, #21203, #21204 | condizione ridondante × 21 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19476, #19477, #19479, #19972, #20338, #20348, #20918, #21251, #21252, #21254 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #19987, #20136, #21354, #21425 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19473, #19919, #20496, #21148, #21282, #21512 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19503, #19800, #19892, #20220, #20228, #20229, #20231, #20267, #20694, #21188, #21216, #21230 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19505, #19541, #19818, #19895, #19896, #19897, #19898, #19901, #19902, #20016, #20017, #20032, #20093, #20097, #20269, #20270, #20304, #20305, #20344, #20408, #20506, #20509, #20516, #20521, #20736, #20740, #21132, #21232, #21434, #21452 | condizione ridondante × 25; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19555, #19791, #19793, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19516, #19533, #19551, #19842, #20037, #20055, #20080, #20410, #20563, #20717, #20726, #20755 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19519, #19537, #19538, #19556, #19559, #19561, #19763, #20006, #20007, #20013, #20084, #20109, #20414, #20503, #20517, #20858, #20869, #21334, #21431, #21442, #21445, #21447 | condizione ridondante × 19; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19539 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.4, Si<=0.2) [RHS<=2]` | #19766, #20906, #20911 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19540, #19825, #19826, #20018, #20409, #21103, #21113, #21338, #21435, #21440, #21441 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20502 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19592 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19596, #19907, #20478, #20826, #20833 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20391 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #19597, #20832 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19600, #19601, #20139, #20141, #20319, #20848, #20849, #21116, #21129, #21541 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20804 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #19609, #20461, #20806, #20808, #20809, #21091 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19614, #20448, #20501, #20547, #20814, #20912, #21054, #21073, #21418, #21422, #21562 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19618 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #20419, #20631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #20986, #20988, #21310 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #20985, #20994, #21007, #21017, #21074, #21081, #21085, #21087, #21179 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20483, #20790, #21507 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #19641, #21018, #21022, #21031, #21038, #21169, #21172 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19650 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19716, #21390 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20789, #20819, #20820, #20894, #20898, #21291 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20989 `Ca <- (Al<=0.8, ID<=10, K<=1.3, Mg<=0, Na<=1) [RHS<=2]` | #19659, #19660 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20642 `Ca <- (ID<=10, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19661, #20474, #20991 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20630 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19665, #20801, #20997, #20999 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19669, #19672, #19674, #19708, #20451, #21289, #21520 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20987 `Ca <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19675, #20990 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #19704, #20164, #20167, #20169, #20425, #20537, #21372 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713, #21037 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #19714, #20165, #20534, #20535, #21519 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19733 `Ca <- (Al<=0.1, ID<=5, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #20943, #20961 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #19743, #20494, #20500, #20891, #20939, #21397, #21412 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19752, #19753, #19755, #20346, #20659, #20660, #21455 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001, #21214 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #19758, #20000, #20002, #20073, #20268 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19768, #19775, #19817, #19876, #19878, #19930, #19931, #19940, #19994, #20362, #20375, #20973, #20984, #21258, #21491 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19873 `Ca <- (Al<=0.7, K<=1, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19778, #19783, #19827, #19861, #19874, #20010, #20011, #20031, #20066, #20201, #20202, #20205, #20283, #20284, #20285, #20287, #20291, #20292, #20293, #20300, #20301, #20859, #20863, #20868, #20964, #20975, #20976, #20977, #21193, #21205, #21526, #21527, #21534 | condizione ridondante × 21; sbilanciata × 13 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #19986, #20024, #20203, #20211, #20679, #20684, #21206, #21480, #21482, #21533, #21535, #21549 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #20683, #21207, #21359 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20617 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0) [RHS<=2]` | #19790, #20751, #21490, #21499 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19794, #19814, #19923, #19965, #19971, #20029, #20039, #20076, #20198, #20258, #21211, #21250, #21487 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20690 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #19795, #20735 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20692 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.1, Na<=1.5, Si<=0.2) [RHS<=2]` | #19798, #19808, #19809, #20218, #20656, #20658, #20758 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19802, #19893, #20657, #20696, #20698 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #20697, #21220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19805 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.1) [RHS<=2]` | #20232 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19829, #20239, #20852, #21524, #21557 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19831 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #19869, #20038, #20042, #20074, #20710, #20712, #21229, #21454 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #19964, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19839, #19845, #20215, #20718, #20719, #21212, #21248 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378, #20769, #20965 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485, #21494 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21484 `Ca <- (Al<=0.1, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=2]` | #19912, #19968, #19969, #19970, #20321 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913, #19937, #19995, #21369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #19922, #19926, #20131, #20135, #20142, #20144, #20161, #21065, #21109, #21124, #21127, #21130 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19934, #20731, #20967 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19984 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.4, Si<=1.1, Type<=0) [RHS<=2]` | #19949, #20153, #20157 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19954 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19962, #20573 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20118, #20250, #21108 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20237, #20256, #20257, #20308, #21107 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #19963, #19973, #19974, #19975, #20307, #21542, #21543 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #19977, #20152, #20154, #21068, #21122, #21138 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #20555, #21146, #21476 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21358 `Ca <- (Al<=0, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #19992, #21111, #21316, #21324, #21365, #21538, #21555, #21556 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19997 `Ca <- (Al<=0.9, Ba<=2, K<=1.3, Mg<=0, Na<=0.4, Si<=0.4) [RHS<=2]` | #20186, #20194 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20662 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=0.6, Si<=1.4) [RHS<=2]` | #19999, #20333, #20666, #20676, #21097 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20981 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20005, #20678 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20979, #20983 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20110, #20114, #20116, #20395, #20396, #20602, #20779, #21505 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20486, #21266, #21396 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20132, #20134, #20137, #20185, #20192, #20193, #20324, #20621, #20625, #20626, #20851, #21356, #21366, #21428, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20121 `Ca <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20123, #20126, #20188 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20133, #20240, #20241, #20242, #20280, #20281, #20282, #21110, #21128 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #20313, #21067, #21126, #21139 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #20681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20347, #20670, #20672, #21319, #21456, #21486 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20359 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #20363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21312 `Ca <- (Al<=0, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #20381, #21117, #21496 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20393, #20778, #21504 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20432, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20434 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #20436, #20607, #20608, #21079, #21178, #21290, #21309 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20446 `Ca <- (Ba<=0, ID<=5, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #20807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20449 `Ca <- (Ba<=1, ID<=15, Mg<=0, Na<=1.5, Si<=1.4) [RHS<=2]` | #21072, #21284 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20485 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #20892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20487 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #20488, #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21273 `Ca <- (ID<=13, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=2]` | #20536, #20539 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21088 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20773 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #20669, #21145, #21474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20803, #21166 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21147 `Ca <- (K<=1, Mg<=1.5, Na<=0.5, Si<=0) [RHS<=2]` | #20876, #20962, #20971, #21152, #21361, #21498, #21525, #21552, #21553, #21554 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21311 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #20916 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20945 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #20946, #20950, #20953, #20955, #20956 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21089 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #21024, #21041, #21043, #21044, #21045, #21090, #21302 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21070, #21123, #21137, #21326 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21305 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=2]` | #21174, #21304, #21307 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21564 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #21566, #21569, #21600, #21601, #21710, #21757, #21758, #21793, #21795, #21796, #21797, #21798, #21817, #21838, #21854, #21903, #21942, #22018, #22027, #22036, #22039, #22058, #22061, #22076, #22100, #22179, #22202, #22204, #22413, #22541, #22557, #22582, #22756, #22757, #22769, #22776, #22777, #22860, #22867, #22920, #22923, #22928, #22929, #22931, #23062, #23064, #23069, #23070, #23087, #23099, #23104, #23121, #23130, #23137, #23298, #23308, #23309, #23350, #23355, #23377, #23387, #23484, #23485, #23486 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #21567, #22551, #22552, #23399, #23619, #23847 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #22608, #22629, #22639, #23207, #23222, #23560, #23633, #23759, #23760 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #21570, #22414, #23197, #23221, #23244, #23518, #23519, #23551, #23557, #23758 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #22919, #23205, #23561, #23779, #23783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21573, #21578, #21839 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21587, #21629, #21780, #21840, #21853, #22130, #22226, #22233, #22255, #23415 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21582, #21708, #21841, #21843, #22131 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21576, #22067, #22108, #23051, #23487 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #23126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #21790, #21791, #21944, #22065, #23038, #23048, #23384, #23722 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #21580, #21842, #22066, #22132, #22246, #22273, #22292, #22309, #22348 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21618, #21814, #21831, #21834, #21844, #22093, #22144, #22215, #22238, #22974, #22986, #23030, #23161, #23420 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21845, #22068, #22227, #22242, #22955, #23602, #23606, #23655 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21721, #21750, #21803, #21820, #21848, #22077, #22151, #22188, #22223, #22994, #23066, #23598 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #21586, #21662, #22350, #22351, #22353, #22354, #22355, #22357, #22358, #23366, #23367, #23368, #23370, #23494, #23496, #23497, #23498, #23499, #23501, #23502, #23508 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21654 `Ca <- (Al<=0.2, Ba<=0, ID<=13, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21589, #23374 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #21616, #21660, #21664, #21675, #21685, #21715, #21766, #22070, #22142, #22254, #22276, #22278, #22279, #22280, #22303, #22322 | sbilanciata × 10; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22991, #23059, #23061 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21666 `Ca <- (Al<=0.1, Ba<=0, ID<=11, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21592, #21653, #21661 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21594, #21597, #21598, #21599, #21603, #21605, #21669, #21674, #21688, #21917, #22101, #22141, #22156, #22159, #22282, #22305, #22338, #22339, #22340, #22356, #23127, #23272, #23369, #23417, #23427, #23705 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #21595, #21607, #21935, #22075, #22980 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21604, #21720, #21744, #21957, #22072, #22073, #22074, #22184, #22996, #23042, #23068, #23075 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #22102 `Ca <- (Al<=0, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1]` | #21606, #21671, #21687, #21714, #22283, #23270, #23381 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21608 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #21620, #21832, #22062, #22161, #22164, #22173, #22181, #22193, #22234, #22241, #22334, #22959, #23043, #23156 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21610, #21612, #21700, #21751, #22010, #22189, #22580, #22859, #22868, #22993, #23041, #23045, #23095, #23436, #23444, #23488, #23774, #23793 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21799 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #21611, #22104, #22987, #23065, #23178, #23281, #23462 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21613, #21615, #21695, #21739, #21752, #21815, #21822, #21830, #21835, #22063, #22163, #22174, #22180, #22190, #22225, #22237, #22239, #22957, #23162, #23163, #23516, #23599, #23615, #23672 | condizione ridondante × 21; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #21850, #22247, #22328, #23049 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #21617, #21663, #21851, #21852, #22194, #22277, #23050, #23054, #23060 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21624, #21625, #21742, #21754, #21771, #23079, #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21627, #21806, #22182, #22243, #23055 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22969, #22990, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21626, #21819, #22178, #22191, #22196, #22222, #22976, #22992, #22997, #23004, #23027, #23088 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21628 `Ca <- (Al<=0.2, ID<=12, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #21731, #22162 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23706 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #21631, #21916 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21632, #21690, #21697, #21704, #21705, #21809, #21908, #21919, #21961, #21963, #21964, #22117, #22138, #22139, #22244, #22249, #22265, #22286, #22287, #22291, #22321, #22344, #22352, #22979, #23035, #23418, #23424, #23425, #23426, #23439, #23490, #23511, #23514, #23707, #23714 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21642, #21955, #21962, #22345, #22371, #23492, #23500, #23512, #23513, #23610, #23660, #23671, #23674 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21639, #21904, #21946, #23124, #23711 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #22323 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #21651, #21723, #21772, #21773, #21774, #21779, #22250, #22301, #22326, #22331, #23608, #23613 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #21652, #22082, #22083, #23372, #23373, #23661, #23662, #23664, #23665, #23669, #23670 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22271 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21656, #21657, #21665, #21672, #21673, #22269, #22270, #22272, #22281, #22298, #22299, #22300, #22302, #22304, #22333, #22336, #22337, #22349 | sbilanciata × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #21658, #21764, #21768, #22126, #22152, #22213, #22248, #22274, #22365, #23649 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21668, #21680, #21737, #21738, #21748, #21759, #21762, #21765, #21777, #22089, #23084 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21670 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Mg<=1.5, Si<=0.9) [RHS<=1]` | #22267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #22324, #22325, #23696 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23382 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #21679, #21689, #21794, #23089, #23271, #23273, #23286, #23356, #23385, #23433, #23463, #23688, #23693, #23694 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770, #23651, #23652 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21683, #21712, #21727, #21740, #21741, #21747, #23375, #23667 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21692, #21706, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23026, #23180, #23187, #23428, #23443, #23447, #23574, #23713, #23876, #23879, #23880 | condizione ridondante × 16; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21693 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #23429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #21828, #22988, #22989, #22995 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #22183, #22200, #22232, #23008, #23183, #23437 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21698, #21699, #22983, #22999, #23023, #23025, #23175, #23176, #23177 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21701, #21800, #21801, #21827 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #21937, #23141, #23181, #23489 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21703, #21716, #23284, #23359, #23445, #23446 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22963 `Ca <- (Fe<=0, ID<=1, K<=1.3, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #22932, #22961, #22962, #22966, #23148, #23149, #23798 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186, #22975, #23067 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23052 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #21717, #21719 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21718, #21722, #21724, #21725, #21726, #21728, #21729, #21730, #21781, #22146, #22160, #22364, #23157, #23304, #23495, #23646, #23647, #23677, #23678 | condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21736, #21745, #23278, #23279, #23280, #23283, #23360, #23432, #23434, #23458 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21743, #21753, #21756, #21776, #22064, #22078, #22081, #22084, #22088, #23081, #23685, #23695 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #21746, #21760, #22069, #22091, #22175, #23371, #23376, #23493, #23505, #23506 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #21769, #22086, #22187, #22985, #23595 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21755, #21775, #21778, #22080, #23083, #23085, #23687 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23292 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #21785, #21873, #21969, #21971, #22040, #22041, #22047, #22048, #22055, #22380, #22381, #22382, #22385, #22389, #22391, #22398, #22425, #22450, #22487, #22489, #22505, #22536, #22594, #22596, #22600, #22602, #22638, #22722, #22853, #22854, #22894, #22938, #22949, #23147, #23293, #23313, #23315, #23812, #23813, #23825, #23858, #23871 | condizione ridondante × 39; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22601 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #21786, #21970, #21972, #21976, #22004, #22603, #22693, #22694 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23296 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #21787, #21789, #22052, #23478 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21855 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #21788, #21868, #21896, #22035, #22046, #22054, #22056, #22933, #23108, #23831 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21802, #21938, #22114, #22128, #22293, #22330, #22972, #23728 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21823, #21836 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21805, #21825, #21829, #22195, #22958, #23164, #23875 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #21821, #21824, #22165, #22197, #22198, #22199, #22216, #22219, #22221, #22224, #22977, #23007, #23020, #23029, #23152 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23873 `Ca <- (Ba<=2, ID<=11, K<=0.5, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #21810, #22360, #23507, #23673 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #21811, #21812, #21813, #21818, #22359, #22361, #22362, #22363, #23650, #23874, #23877, #23878 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #23125 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #21846, #21847, #21934, #21939, #22981, #23031, #23111, #23113, #23114, #23131, #23136 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21857 `Ca <- (ID<=8, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #22260, #22314 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #21862, #22319, #23624 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21863 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #22332, #23169, #23623 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21866 `Ca <- (Al<=0, Ba<=1, K<=1.3, Mg<=0.2, Si<=0.7) [RHS<=1]` | #21877, #21878, #23321, #23323, #23821 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #21870, #21893, #22392, #22394, #22396, #22397, #22604, #23316, #23317, #23480, #23791, #23810 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21872 `Ca <- (Al<=1.5, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #22683, #23236, #23237 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #21885, #22387, #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #21875, #21887, #22393, #22430, #22502, #22513, #22522, #23814 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22943 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21879, #22401, #22431, #22783, #22905, #23338, #23341, #23393, #23817, #23830 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21880, #21895, #21902, #23209, #23322, #23631, #23754 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22945 `Ca <- (Al<=0, K<=0.4, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21881, #21894, #21900, #22443, #22458, #22545, #22824, #22833, #23256, #23343, #23396, #23822 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #21882, #23344 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21883, #22714, #22810, #23827 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #21901, #22609, #22610, #22710 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22944 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #21886, #21897, #22441, #22442, #22444, #22457, #22459, #22528, #22605, #22635, #22707, #22708, #22780, #22822, #22823, #23192, #23199, #23212, #23252, #23339, #23536, #23559, #23766 | condizione ridondante × 22; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22922 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #21888, #22059, #22451, #22573, #22924, #23107, #23299, #23768, #23780 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21889, #21890, #22005, #22462, #22467, #22473 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #22427, #22617, #22789 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21892 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22003, #22423, #22618, #22791 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22951 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #21898, #22440, #22465, #22525, #22529, #22539, #22572, #22588, #23264, #23266, #23402, #23777, #23866 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22456, #22474, #22706, #22850, #22889, #23218, #23246, #23412, #23564, #23861 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #21909, #21910, #21930, #21932, #21940, #22134, #22135, #22136, #22140, #22262, #22266, #22335, #22967, #22968, #23032, #23037, #23422, #23423, #23440, #23491, #23510, #23586, #23590, #23640, #23641, #23734 | condizione ridondante × 26 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21918, #21920, #21921, #21922, #21959, #21960, #22143, #23036 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941, #22773, #23575 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23697 `Ca <- (Al<=0.1, ID<=3, K<=1.3, Si<=0.9) [RHS<=1]` | #21945, #23379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22109 `Ca <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0) [RHS<=1]` | #21953, #22019, #22071, #22085, #22192, #22203, #22379, #22556, #22590, #22632, #22762, #22855, #22862, #22869, #22973, #22998, #23010, #23034, #23058, #23129, #23140, #23172, #23173, #23185, #23188, #23189, #23203, #23275, #23276, #23468, #23476, #23515, #23582, #23585, #23603, #23763, #23782, #23800 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 1 | #22313 `Ca <- (Al<=0.8, ID<=4, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21954, #22320 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23723 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #21965, #21966, #21967, #21968, #23465, #23730, #23731, #23881 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21973, #21975, #22606, #22645, #22701, #23191, #23213, #23223, #23539, #23629, #23741, #23742 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22433 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #21977, #21978, #22002, #22616, #22628, #22642, #22643, #22678, #22691, #22697, #22698, #22713 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #21979, #21980, #22463, #22625, #22648, #22650, #22651, #22661, #23328 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21981 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5, Type<=1) [RHS<=1]` | #21982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21983, #21988, #21989, #21990, #22660, #22676, #22682, #22704 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21984, #21992, #21994, #21995 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #21985, #21986, #22611, #22664, #22668, #22689, #23747 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #21987, #21997, #22001, #22595, #22607, #22634, #22654, #22703, #22716, #23314, #23324, #23325, #23326, #23333, #23626, #23628 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #21998, #22434, #22447, #22566, #22587, #22702, #22827, #23190, #23400, #23523, #23752, #23765 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23206 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.8) [RHS<=1]` | #21999, #22000, #22007, #22008, #22623, #22630, #22631, #22688, #22718, #22719, #22720, #23200, #23208, #23210, #23214, #23319, #23327, #23330, #23331, #23332, #23337, #23540, #23549, #23632, #23755 | condizione ridondante × 20; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #22937, #23198, #23541, #23819 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23809 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #22012, #22547, #22550, #22581, #23389 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #22752, #22819, #22821, #22852, #22856, #22857, #23408, #23534, #23554, #23555, #23834, #23848 | condizione ridondante × 8; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22584 `Ca <- (Al<=0.7, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22014, #22549 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22734, #22765 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22023 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #22598, #22655, #22700, #22721, #23347, #23349 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22025 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #23740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22026, #22372, #22388, #22412, #22495, #22496, #22497, #22662, #22848, #22849, #23204, #23250, #23757 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #23144 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #22031 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22043 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #23625, #23627, #23736 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22044, #22727, #22730, #22743, #22744, #22770, #22795, #22897, #22903, #23452, #23453, #23467, #23842, #23843, #23867 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23012 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22087, #23000, #23006, #23607, #23611 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23134, #23285, #23581, #23803 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22113 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22369, #22370, #23882 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22115, #22210, #22294, #23014 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22116, #22295 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22121 `Ca <- (ID<=10, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22118, #22124, #23015 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22122 `Ca <- (ID<=15, K<=1.3, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22310 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22125, #22153, #22154, #22155, #22157, #22158, #22208, #22212, #22228, #22229, #22230, #22231, #22317, #23001, #23003 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #22127, #22296, #23018, #23438, #23464, #23726 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22177 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22133, #22176, #22206 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22147, #22148, #22150, #22251, #22252, #22253 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22297 `Ca <- (Al<=0, ID<=15, K<=0.1, Mg<=1.3, Si<=0.9) [RHS<=1]` | #22149 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22166, #22168, #22169, #22170, #22207, #22209, #22211, #22214, #22217, #22220, #22316, #23154, #23155 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22167 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #23159, #23587 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22171, #22185 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #22205, #22235, #22256, #23011, #23024, #23435, #23441 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22218, #23021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23431 `Ca <- (Al<=0.5, ID<=4, K<=0.5, Mg<=0, Na<=1) [RHS<=1]` | #22236, #23022, #23589 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22245 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22875, #22883, #23158 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22264 `Ca <- (Al<=1.3, ID<=13, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22259, #22307, #23503 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23679 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #22308, #23684 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #23504 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22461 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22373, #22493, #22659, #23194 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22374, #22906 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23772 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #22375, #22454, #23816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383, #22599, #22696, #23733 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22386, #22593, #22687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23789 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=1]` | #22403 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22405 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22429, #22437, #22438, #22466, #22481, #22501, #22512, #22514, #22627, #22840, #22851, #22890, #22891, #23211, #23216, #23217, #23232, #23243, #23548, #23565, #23862 | condizione ridondante × 22 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #23220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22418, #22419, #22480, #22647, #22717, #22790, #23245 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22420, #22532, #22615, #23860 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22508, #22597, #23329 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22486 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #22424, #22509, #22510, #22535, #22619, #22646, #22695, #22699, #23857, #23869, #23870 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22449 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22445, #22446, #22448, #22626, #22636, #22825, #22826, #22828, #22829, #23215, #23219, #23318, #23320, #23537 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23233, #23547 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22665, #23234 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613, #22614, #22649, #22666, #23335 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22470, #22471, #22482, #22485, #22511 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22476 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #22530, #22658, #23226, #23229, #23544 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22516, #22531, #22533, #22534, #22537, #22888, #23251, #23254, #23563 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22542 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22543, #22565, #22567, #22577, #22589, #22657, #23227, #23543, #23761 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583, #22812, #23531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898, #23394, #23818 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22620 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22622, #22641, #22653, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22621 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22656, #22663, #22670, #22677, #22681, #22705 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22652, #22675, #22685 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22667 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22671, #22672, #22684 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23334 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23345 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #22712, #22715, #23346 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #22724, #23690 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #22726, #22778, #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22728, #22729, #22738, #22741, #22742, #22771, #22772, #22785, #22873, #22877, #22882, #22895, #22896, #22899, #22900, #22901, #22902 | condizione ridondante × 10; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #23471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22911 `Ca <- (K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22739 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22820, #22844, #22847, #22858, #22884, #23863, #23865 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22764, #22767, #22768, #22872, #22874, #22876, #22881 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22784, #22836, #22841, #23521, #23545 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22786, #22811, #22830, #22831, #22843, #22861, #22885, #23517, #23552 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22787, #22815, #23868 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788, #22863, #22864, #23520 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22792, #22793, #22794, #22866, #22871, #22879, #22892 | sbilanciata × 7 |
| RHS=Ca, soglia 1 | #23844 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22802, #22804, #22805, #22806, #22807, #22808, #22838, #22917, #22918, #23397, #23404, #23405, #23406, #23407, #23411, #23473, #23474, #23475, #23524, #23525, #23527, #23528, #23530, #23542, #23567, #23823, #23826, #23835, #23837, #23840, #23841, #23845, #23855, #23856 | sbilanciata × 20; condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #23836 `Ca <- (Al<=0, K<=1.3, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22798, #22803, #22916, #23398, #23466, #23526, #23529 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809, #23832 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22814 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22813, #23532 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #22816, #22817, #22818, #23312, #23872 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22865 `Ca <- (Al<=0.3, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22842, #23153 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22956 `Ca <- (Ba<=1, ID<=15, K<=1.3, Mg<=0, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #23160, #23644 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #23799 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #22978, #23013, #23616 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23002 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #23016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23053 `Ca <- (Ba<=1, ID<=1, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=1]` | #23267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23086 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #23609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #23110, #23302 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23138 `Ca <- (Al<=0.7, ID<=12, Na<=0, Si<=0.2) [RHS<=1]` | #23139, #23297, #23454, #23573, #23577, #23580, #23583, #23584, #23630, #23744, #23801, #23804 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23193 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23636 `Ca <- (Al<=0.4, Mg<=1, Si<=0, Type<=1) [RHS<=1]` | #23202, #23247, #23792 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23225, #23770 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #23720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23401, #23409, #23535, #23550, #23828, #23852, #23853 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23593 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #23596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23614 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23656, #23657, #23659, #23666 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23653 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #23642, #23648, #23654, #23675, #23676 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23781 `Ca <- (Al<=0.4, Mg<=1.4, Na<=0, Si<=0.5) [RHS<=1]` | #23745 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23883 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #23885, #23908, #23909, #23910, #23912, #23913, #23914, #23917, #23933, #23938, #23939, #23973, #23974, #23975, #23988, #23989, #23992, #23993, #24003, #24005, #24065, #24066, #24068, #24069, #24070, #24083, #24098, #24108, #24110, #24111, #24114, #24152, #24192, #24195, #24211, #24225, #24235, #24249, #24261, #24268, #24281, #24282, #24283, #24305, #24329, #24352, #24353, #24361, #24392, #24400, #24420, #24426, #24428, #24429, #24447, #24452, #24466, #24467, #24478, #24479, #24482, #24484, #24485, #24490 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23894 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #23901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24112 `Ca <- (Al<=0, ID<=4, Mg<=0.9, Na<=0.2) [RHS<=0]` | #23895, #23918, #23931, #23934, #23935, #23936, #23937, #23944, #23955, #23962, #23980, #23983, #24163, #24494 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23896 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #23951, #23959, #24222 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24103 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #23900, #24118, #24119, #24148, #24159, #24173, #24174, #24405, #24413, #24430, #24459 | condizione ridondante × 11 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958, #24004, #24006, #24067, #24075, #24169, #24379, #24383, #24464 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23940, #23969, #23970, #24027, #24134, #24135, #24142, #24155, #24175, #24176, #24177, #24179, #24180, #24198, #24212, #24214, #24226, #24290, #24304, #24434, #24443, #24471, #24473 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 0 | #23952 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #23953, #24228, #24492 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24023 `Ca <- (Al<=0, ID<=2, K<=1.3, Mg<=0.6, Na<=1.5) [RHS<=0]` | #24219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24105 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #24024, #24033, #24107 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24037 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24345 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24133, #24217, #24321, #24322, #24323 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24147 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #24140, #24141 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #24431 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #24149, #24150, #24404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24310 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #24316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24343 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #24486, #24500 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #24501 `Ba <- (Mg<=1.5) [RHS<=3]` | #24505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24506, #24507, #24508, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24841 `Ba <- (ID<=15, K<=0.5, Na<=0.6) [RHS<=2]` | #24511, #24633 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24546 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #24513, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24559, #24658, #24723, #24867, #24917 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24515, #24730, #24899 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24516, #24565, #24643, #24704, #24888 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24519, #24548, #24598, #24618, #24642, #24744, #24856 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24895 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24573, #24627, #24678, #24690, #24691, #24706, #24712, #24740, #24789, #24819, #24843, #24848, #24868, #24870, #24885, #24887, #24893, #24898, #24910, #24934, #24958 | condizione ridondante × 23; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24787 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24808, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24535, #24824 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24890, #24891, #24900, #24954 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24538, #24615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24542, #24543, #24547, #24636, #24680, #24739, #24857, #24909, #24930, #24933 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24719, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24697, #24833, #24907, #24912 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24569, #24588, #24614, #24629, #24630, #24631, #24647, #24661, #24675, #24677, #24679, #24683, #24698, #24703, #24710, #24711, #24714, #24716, #24765, #24766, #24767, #24769, #24776, #24784, #24828, #24829, #24830, #24831, #24834, #24836, #24864, #24873, #24875, #24876, #24878, #24879, #24880, #24881, #24882, #24959 | condizione ridondante × 42 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24605, #24669, #24688, #24693, #24694, #24696, #24717, #24775, #24780, #24825, #24865, #24906, #24913 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24557, #24558, #24571, #24628, #24652, #24657, #24783, #24827, #24849, #24948 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24562, #24623, #24635, #24648, #24752, #24790, #24908, #24911 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24563, #24942, #24946 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24612, #24616, #24674, #24701, #24741, #24748, #24846, #24847, #24861 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24768 `Ba <- (K<=0.7, Na<=1.5, Si<=0.6, Type<=4) [RHS<=2]` | #24568, #24575, #24576, #24578, #24590, #24607, #24646, #24664, #24702, #24708, #24778, #24826, #24874 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24570, #24572, #24581, #24584, #24585, #24791, #24794, #24853, #24860, #24862 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24592, #24700, #24715, #24735, #24770, #24772, #24855 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24579, #24622, #24662, #24751, #24753, #24792 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24583, #24589, #24793, #24795, #24796 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24591, #24600, #24665, #24668, #24707, #24709, #24757, #24759, #24762, #24854, #24859, #24863, #24937 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24593, #24649, #24666, #24671, #24742 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24620, #24650, #24667, #24672, #24676, #24761 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24596, #24597, #24609, #24771, #24777, #24919, #24949 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24599, #24638, #24673, #24760 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24728 `Ba <- (Al<=0.7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24774, #24786 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24608, #24639, #24645, #24799, #24921 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24610, #24644, #24725, #24782, #24803, #24920 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24670, #24755 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24659 `Ba <- (Ca<=2, K<=1.3, Na<=0) [RHS<=2]` | #24624, #24845, #24938 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24872 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24656, #24773, #24800, #24832, #24945 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24746 `Ba <- (Al<=0.2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #24705, #24889 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24943 `Ba <- (ID<=15, Na<=1.5, Si<=1.5) [RHS<=2]` | #24713, #24811, #24812, #24923 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24738, #24749, #24750, #24844, #24884, #24894, #24926 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24733, #24842, #24892, #24896 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24785, #24818, #24852, #24924 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24941 `Ba <- (Ca<=4, Na<=0, Si<=1.4) [RHS<=2]` | #24821, #24866 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24897 `Ba <- (Al<=0.1, K<=0.3, Na<=1.5) [RHS<=2]` | #24837, #24886 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24903, #24935 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24947 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25443 `Ba <- (Al<=0.1, ID<=1) [RHS<=1]` | #24964, #25713, #25740, #25802 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25600 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #24966, #24967, #25076, #25077, #25082, #25084, #25226, #25788, #25816 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #24969, #25626, #25702 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25099, #25234, #25254, #25471, #25476, #25569, #25877 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #24971, #25007, #25060, #25100, #25108, #25239, #25473, #25483, #25503, #25690, #25852, #25878, #25881 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #24996 `Ba <- (Ca<=2, ID<=15, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24972, #25069, #25118, #25245, #25264, #25423, #25487, #25538, #25617, #25694, #25699 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #24973, #25061, #25063, #25478 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25112, #25115, #25248, #25886, #25888 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #24975, #25113, #25489, #25555, #25806 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24976, #24978, #24979, #24980, #25157, #25294, #25715, #25716, #25855 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25314, #25374, #25375, #25606, #25734, #25911, #25913, #25914 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25915 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #24990, #25249, #25291, #25490, #25493, #25776 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #25111, #25292, #25479, #25887 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25544 `Ba <- (Ca<=2, ID<=11, K<=0.7, Na<=0.2) [RHS<=1]` | #24992, #25068, #25104, #25244, #25262, #25696, #25700 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25543 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #24993, #24994, #25107, #25481 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25085, #25125, #25126, #25127, #25274, #25279, #25282, #25284, #25285, #25290, #25302, #25309, #25516, #25517, #25603, #25636, #25720, #25725, #25726, #25728, #25932, #25943 | condizione ridondante × 24 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25002, #25120, #25319, #25434, #25767, #25768, #25769, #25773, #25813, #25822, #25844, #25856 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #24999, #25057, #25219, #25221, #25222, #25223, #25359, #25361, #25563, #25564, #25597, #25731, #25732, #25765, #25770, #25771, #25772, #25779, #25780, #25892 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #25000, #25196, #25198, #25209, #25212, #25224, #25339, #25340, #25341, #25350, #25352, #25360, #25363, #25364, #25380, #25388, #25413, #25414, #25518, #25562, #25623, #25640, #25652, #25668, #25669, #25766, #25778, #25789 | condizione ridondante × 26; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25749 `Ba <- (ID<=8, K<=0.1, Na<=1.5) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25460, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25746, #25796, #25797, #25860, #25861, #25862, #25865 | condizione ridondante × 16; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25149 `Ba <- (Al<=0.1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25004, #25369, #25513, #25863, #25884 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25529 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25424, #25565, #25566, #25688, #25808, #25809 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25008, #25009, #25134, #25422, #25530, #25614, #25616, #25618, #25678, #25692, #25693, #25697, #25698 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25695 `Ba <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25011 `Ba <- (Al<=0.1, Ca<=1, K<=0.2, Mg<=0.7, Type<=4) [RHS<=1]` | #25048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25269 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=1]` | #25012 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25270 `Ba <- (Al<=0.1, Ca<=0, K<=0.2, Mg<=0.9) [RHS<=1]` | #25013, #25271, #25758, #25823 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25014, #25440, #25561, #25633, #25634, #25723, #25759, #25764, #25846 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25015, #25701 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25175, #25308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25820 `Ba <- (Al<=0.1, Ca<=4, K<=0.2, Type<=0) [RHS<=1]` | #25020, #25926 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25232, #25283, #25313, #25724, #25818 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25824, #25825, #25827 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25028 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #25050, #25161, #25527, #25795, #25897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25030 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=1]` | #25444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25042, #25043, #25448, #25635, #25814 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25167, #25168, #25169, #25180, #25189, #25192, #25417, #25418, #25586, #25786, #25902, #25903, #25904, #25939, #25940 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25033, #25036, #25123, #25317, #25318, #25332, #25343, #25344, #25347, #25355, #25356, #25362, #25384, #25386, #25389, #25393, #25409, #25429, #25431, #25435, #25436, #25437, #25441, #25449, #25450, #25451, #25522, #25526, #25638, #25641, #25643, #25645, #25646, #25647, #25654, #25664, #25672, #25783 | condizione ridondante × 38 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25073, #25188, #25190, #25584 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25927, #25929, #25933, #25941 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25833 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25454, #25621 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25086, #25091, #25092, #25160, #25162, #25193, #25354, #25357, #25365, #25419, #25524, #25582, #25583, #25587, #25589, #25675, #25792, #25793 | condizione ridondante × 13; sbilanciata × 8 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25432, #25523, #25574 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25059, #25102, #25103, #25116, #25233, #25250, #25470, #25491, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25263, #25475 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25502, #25871 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25136, #25868, #25873, #25875 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25261, #25505, #25531, #25869 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25287 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25304, #25305, #25306, #25930, #25935, #25936, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25230, #25928 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25181, #25329, #25571, #25579, #25580, #25810, #25898, #25901 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25088, #25089, #25090, #25172, #25326, #25433, #25462, #25464, #25525, #25581, #25585, #25661 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25500, #25705, #25837, #25849, #25922 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25469, #25494 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25241, #25484, #25613, #25679 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25109, #25110, #25242, #25367, #25482, #25510, #25615, #25680, #25854, #25857, #25858, #25874 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25842 `Ba <- (Ca<=1, K<=0.1, Mg<=0.7) [RHS<=1]` | #25122 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25131 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0.3, Si<=1) [RHS<=1]` | #25130, #25132, #25138, #25139, #25140, #25426, #25427, #25685 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25146, #25514, #25801 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25148 `Ba <- (Al<=0.3, ID<=15, Si<=0.9, Type<=0) [RHS<=1]` | #25739, #25800 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25498, #25610, #25924 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25152 `Ba <- (Ca<=2, ID<=15, K<=0.4, Si<=0.2) [RHS<=1]` | #25870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25925 `Ba <- (Ca<=0, ID<=15, Na<=0.6) [RHS<=1]` | #25153, #25237, #25238, #25266, #25499, #25507, #25841, #25859 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25155 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25163 `Ba <- (Al<=1.3, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #25164, #25177 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25447 `Ba <- (Al<=0.2, Ca<=2, Mg<=1.5, Si<=0.2) [RHS<=1]` | #25170, #25835, #25909 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25379 `Ba <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #25173, #25608, #25738 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25174 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #25307 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25182 `Ba <- (Al<=1.3, K<=1.3, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=1]` | #25900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25452, #25826 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25191, #25225, #25889 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25591 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #25194, #25762 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25848 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #25195, #25205, #25208, #25348, #25396, #25399, #25400, #25406, #25410, #25415, #25430, #25439, #25521, #25660, #25667, #25674, #25785 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #25197 `Ba <- (Al<=0.4, Ca<=0, Na<=0.8, Si<=1.4) [RHS<=1]` | #25210, #25346, #25351, #25353, #25383, #25391, #25392, #25637, #25644, #25648, #25653 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25893 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25199, #25200, #25333, #25334, #25405 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25203 `Ba <- (Al<=0.4, Ca<=0, Na<=1.1, Si<=0.8) [RHS<=1]` | #25206, #25211, #25218, #25336, #25337, #25342, #25345, #25381, #25382, #25385, #25387, #25390, #25397, #25407, #25408, #25411, #25519, #25520, #25639, #25642, #25650, #25662, #25663, #25665, #25666, #25673, #25790, #25791 | condizione ridondante × 23; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25214 `Ba <- (Al<=0.5, Ca<=0, Na<=1, Si<=0.6) [RHS<=1]` | #25204, #25207, #25349, #25395, #25403, #25651, #25656, #25658, #25659 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25894 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #25213, #25215, #25398, #25401, #25655, #25657, #25670, #25671, #25757, #25794 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25220 `Ba <- (Al<=0.7, Ca<=0, Na<=0.8, Si<=0.8) [RHS<=1]` | #25338, #25394, #25412, #25649 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25231, #25599 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25252, #25371, #25373, #25504, #25545, #25570, #25629, #25885 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25243, #25247, #25368, #25370, #25372, #25512, #25882 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #25246, #25256, #25501, #25805 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25251, #25472, #25515, #25839, #25850 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25296 `Ba <- (Ca<=0, ID<=15, Si<=0.5) [RHS<=1]` | #25265, #25267, #25297, #25508, #25509, #25798, #25866 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25275 `Ba <- (K<=1.3, Mg<=1.5, Si<=0, Type<=1) [RHS<=1]` | #25288, #25289, #25836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25558 `Ba <- (ID<=15, K<=1.3, Si<=0.1) [RHS<=1]` | #25295, #25704 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25298 `Ba <- (Al<=0, Mg<=1.5, Type<=0) [RHS<=1]` | #25819 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25817, #25832 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25300 `Ba <- (Al<=1, K<=1.3, Mg<=0.4, Na<=0.4, Si<=0.4, Type<=4) [RHS<=1]` | #25301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25315 `Ba <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25358 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25320 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25321, #25703 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25323, #25750 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25328 `Ba <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.5) [RHS<=1]` | #25445, #25463, #25572, #25588, #25761, #25834, #25906 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25376 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #25331, #25576, #25577, #25607, #25683 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25821, #25845 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25461, #25466, #25604, #25609 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25495, #25496, #25537, #25539, #25556, #25923 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25554 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25625 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25677 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #25799 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25737 `Ba <- (K<=1.3, Mg<=0.2, Na<=1.4, Si<=0) [RHS<=1]` | #25912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25811 `Ba <- (Ca<=2, K<=1.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #25899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25851, #25853 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25840 `Ba <- (Ca<=1, ID<=15, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25883 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #25946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25990, #25991, #25995, #25996, #26020, #26021, #26022, #26023, #26035, #26036, #26037, #26038, #26063, #26064, #26065, #26108, #26110, #26162, #26164, #26165, #26166, #26168, #26169, #26170, #26184, #26185, #26186, #26187, #26188, #26218, #26221, #26222, #26223, #26224, #26227, #26259, #26261, #26265, #26266 | condizione ridondante × 37; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25948, #25950, #25951, #25952, #25967, #26034, #26054, #26055, #26057, #26058, #26061, #26105, #26121, #26159, #26178, #26183, #26246, #26249, #26250, #26254, #26264 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #25949, #26028, #26060, #26102, #26158, #26240, #26242 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #25953, #26030, #26032, #26040, #26068, #26100, #26101, #26106, #26160, #26231, #26262 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25955 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #26217 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #26090, #26091, #26098, #26150, #26192, #26211, #26214 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26117, #26118, #26126, #26130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25977 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #26089 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26081, #26128, #26145 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260, #26269 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26070 `Ba <- (Al<=0, Ca<=1, ID<=3) [RHS<=0]` | #26024, #26066, #26161, #26171 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26059, #26099, #26157 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #26029 `Ba <- (Al<=0.3, ID<=9, K<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26103, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26189 `Ba <- (Al<=0, ID<=14, K<=1.3, Si<=0.5) [RHS<=0]` | #26039, #26067, #26109, #26111, #26163 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #26050, #26182, #26219, #26267, #26271 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #26115 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5) [RHS<=0]` | #26146 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #26279 `Fe <- (Ba<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26392, #26422, #26469, #26470, #26573, #26577 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26284, #26341, #26411, #26423, #26433, #26511, #26520, #26605 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26288, #26442 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26294 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #26290, #26378, #26439, #26541 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #26292, #26327, #26332 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26295 `Fe <- (Al<=0.3, Na<=1.3, Si<=0.4) [RHS<=0]` | #26314, #26326, #26331, #26449 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26587 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26397 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26510, #26537, #26574 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26360, #26379, #26405, #26441 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26562, #26593 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26329, #26371, #26406, #26414, #26419, #26425, #26446, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 19 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26305, #26338, #26340, #26346, #26396, #26426, #26460, #26461, #26471, #26500, #26501, #26513, #26515, #26516, #26517, #26536, #26556, #26613 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26347, #26348, #26367, #26368, #26370, #26451, #26456, #26459, #26462, #26502, #26518, #26546, #26547, #26551, #26552, #26553, #26555, #26557, #26581, #26614 | condizione ridondante × 18; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26312, #26345, #26351, #26361, #26362, #26364, #26427, #26452, #26548, #26575, #26578 | condizione ridondante × 11 |
| RHS=Fe, soglia 0 | #26313 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #26325, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26318, #26319, #26323, #26344, #26354, #26357, #26374, #26384, #26407, #26529, #26535, #26540, #26595 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26321, #26385, #26503, #26504 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26598 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #26334, #26440 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26335, #26417 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26444, #26473, #26483, #26533, #26567, #26569, #26596 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26350, #26428, #26431, #26580, #26582 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26353, #26356, #26373, #26376, #26377, #26386, #26404, #26420, #26436, #26474, #26505, #26506, #26507, #26531, #26539, #26560, #26564, #26565, #26568, #26572, #26589, #26590, #26591, #26592 | condizione ridondante × 25 |
| RHS=Fe, soglia 0 | #26586 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #26358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26612 `Fe <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=0]` | #26365, #26549 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550, #26554, #26610 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26455, #26499 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26402 `Fe <- (Ca<=0, K<=0, Na<=1.5) [RHS<=0]` | #26375, #26534, #26594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26421 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #26381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26390 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.4, Si<=1.5) [RHS<=0]` | #26388, #26416, #26525, #26532 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26481, #26566, #26571, #26597 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26496 `Fe <- (ID<=7, K<=0.7, Mg<=1.5) [RHS<=0]` | #26391, #26458, #26498, #26579 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26487 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #26393, #26435 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26485, #26583 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26398, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26432, #26477, #26542, #26543, #26544, #26545, #26603 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26611 `Fe <- (ID<=15, Na<=0, Si<=1.5) [RHS<=0]` | #26437, #26497 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26509 `Fe <- (Al<=0, Mg<=1.5) [RHS<=0]` | #26445, #26616 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26576 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26626 `Type <- (Ba<=15) [RHS<=6]` | #26619, #26620, #26621, #26622, #26623, #26624, #26625 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26633 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #26627, #26629, #26635, #26638, #26644 | condizione ridondante × 5 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26639, #26640, #26642, #26643, #26645 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26636 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #26631, #26646 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661, #26665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26674 `Type <- (Al<=0.5, ID<=15, Na<=0.3) [RHS<=2]` | #26768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26680, #26745, #26749, #26750 | condizione ridondante × 4 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26764 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26774, #26775, #26838, #26898, #26899, #26963, #27033 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26859, #26965, #26967, #26981, #27007, #27072, #27085, #27086, #27099 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26982, #27073, #27089 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26779, #26883, #26913, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26780, #26845, #26921, #26939, #26943, #26957, #26961, #26968, #26971, #26983, #26995, #27006, #27018, #27075, #27098 | condizione ridondante × 15 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26801, #26969, #26973, #26984, #26999, #27059, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26787, #26861, #26904, #27038, #27060, #27082, #27084 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #27042 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26789, #26790, #26813, #26815, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26909, #26920, #26929, #26933, #26935, #26941, #26942, #26945, #26947, #26948, #26949, #26954, #27012, #27016, #27026 | condizione ridondante × 25; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26792 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=1]` | #26791, #26805, #27020 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #26926, #26928 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26919 `Type <- (ID<=15, K<=0.4, Mg<=0.5) [RHS<=1]` | #26795, #26796, #26802, #26803, #26826, #26827, #26828, #26843, #26876, #26877, #26882, #26932, #26950, #27011, #27015, #27021, #27030, #27045 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26797 `Type <- (ID<=1, Si<=1.4) [RHS<=1]` | #26804, #26850, #26885, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #26806 `Type <- (Ca<=2, ID<=8, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26800, #26812, #26820, #26830, #26853, #26924, #27000 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26808, #26809, #26887, #26927, #27046 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26817, #26831, #26856, #26931 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26930, #26936 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26944 `Type <- (ID<=7, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26818, #26997, #27029 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26829, #26878, #26958, #27043 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26970 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #26835, #26879, #27031 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26900, #26905, #26975, #27003, #27005, #27040, #27079, #27081, #27087, #27092, #27102, #27108 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26849 `Type <- (Al<=0.1, Ca<=1, Fe<=0, ID<=15) [RHS<=1]` | #27068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26862, #26888 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26864 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.5) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27061 `Type <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.5) [RHS<=1]` | #26871, #26987, #27105 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26872 `Type <- (Al<=0.4, Ca<=1, ID<=14, K<=0.3, Na<=0.5) [RHS<=1]` | #26873, #26992, #26993 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26890 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26893, #26894 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26902 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #27034 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27067, #27069, #27070 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26988 `Type <- (Al<=0.4, Ca<=2, ID<=13, Na<=0.4, Si<=0.8) [RHS<=1]` | #26989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26991 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27004, #27080 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27025 `Type <- (Ca<=1, Fe<=0, ID<=14, Mg<=1.3) [RHS<=1]` | #27023, #27066 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27093 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #27094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27152, #27253, #27278, #27313, #27316, #27321, #27325, #27336, #27346, #27392, #27402, #27410, #27423, #27436 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27131, #27139, #27156, #27271, #27273 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27317, #27412 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27134, #27142, #27160, #27274, #27318, #27413, #27416, #27439 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27415 `Type <- (ID<=2, Na<=0.2, Si<=1.4) [RHS<=0]` | #27119, #27281, #27320, #27326, #27441 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #27319 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #27130, #27135, #27145, #27180, #27264, #27275, #27352 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27254, #27425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27155 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=1.4) [RHS<=0]` | #27255, #27426, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27438 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27270, #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27437 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #27279, #27315 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27306, #27347, #27399 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27335, #27409, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27338, #27349 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16486 | `Ca <- (Al<=0.7) [RHS<=10]` | 835 |
| 16488 | `Ca <- (K<=1.5) [RHS<=10]` | 1213 |

Copertura: Cov(A→B) = 99.16%, Cov(B→A) = 69.84%; il minimo è 69.84%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 10956 regole riduce il termine quadratico di circa **6.3 volte** ((27445/10956)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7391 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_2/soglia_15/rfd_potate_glass_43_2_soglia_15.csv`
