# Potatura semantica delle RFD — glass_64_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_64_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 15454 |
| RFD rimosse | 11991 |
| Riduzione | 43.7% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 15454 |
| Cluster con più di una RFD | 3315 |
| Cluster da una sola RFD | 12139 |
| RFD con donor set vuoto (non fuse) | 10207 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.15x |

## Lettura del risultato

La riduzione è 43.7% (11991 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3315 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 32 regole; rappresentante scelta: #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17333 | `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | 4 | 488 | 1.7321 | 0.0000 | **rappresentante** |
| 17335 | `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | 4 | 459 | 2.2277 | 0.0635 | sbilanciata (somma distanze 2.2277 contro 1.7321) |
| 17444 | `Ca <- (Ba<=2, K<=1.1, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | 5 | 476 | 1.7354 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17444 ha 5 attributi LHS contro 4 di #17333, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 31 regole; rappresentante scelta: #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 24731 | `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | 3 | 49 | 4.2434 | 0.1400 | sbilanciata (somma distanze 4.2434 contro 1.5682) |
| 24868 | `Ba <- (Al<=0.1, Ca<=1, K<=0.7) [RHS<=2]` | 3 | 59 | 2.2151 | 0.0357 | sbilanciata (somma distanze 2.2151 contro 1.5682) |
| 24931 | `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | 3 | 57 | 1.5682 | 0.0000 | **rappresentante** |
| 24934 | `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | 3 | 55 | 2.3887 | 0.0351 | sbilanciata (somma distanze 2.3887 contro 1.5682) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #24931 ha la somma di distanze minima (1.5682). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #24731 (4.2434). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #53, #105, #349, #352 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379, #381 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #377 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=1.5]` | #24, #108, #110 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #32 `Na <- (Al<=0, Ca<=1, K<=0.5, Mg<=1.3, Type<=0) [RHS<=1.5]` | #33, #38, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #361 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Type<=1) [RHS<=1.5]` | #35, #85, #116, #188, #191, #301 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #36, #88, #94 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #39, #43, #138, #140, #269, #270, #278 | sbilanciata × 7 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #40, #42, #136, #164, #165 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #273, #285 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #51, #141, #276 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #338, #373 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #54 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #57 `Na <- (Al<=0.3, Ca<=0, Mg<=1, Si<=1, Type<=1) [RHS<=1.5]` | #65, #66, #67 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #58, #206 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #205 `Na <- (Al<=0.9, Ca<=0, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #60, #107, #208, #303, #366 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #71, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #75 `Na <- (Al<=0.7, Ca<=0, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=1.5]` | #106, #109, #123, #124, #130, #302, #304, #305, #307, #309, #365, #367, #368 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #81 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #235 `Na <- (Ca<=0, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.5]` | #84, #86, #90, #91, #92, #187, #189, #360 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #89, #147, #308 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #99 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #157, #265, #267 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #242, #243, #291, #340 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #358 `Na <- (Ba<=2, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #103, #131, #370 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #152, #277 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #172 `Na <- (Al<=0.4, Ca<=1, ID<=4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #139, #272 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #151, #274, #284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #159 `Na <- (Al<=0.3, Ca<=2, ID<=10, Mg<=1.3, Si<=0.6) [RHS<=1.5]` | #162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #204, #245, #247 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #177 `Na <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #167, #249, #250 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253, #350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257, #327 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259, #286 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200, #248, #268 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #185, #290, #292 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #224 `Na <- (Al<=0.9, Ca<=1, Fe<=0, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #356 `Na <- (Al<=0.9, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.5]` | #241, #357 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #339 `Na <- (Al<=0.9, ID<=11, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #654 `Na <- (Al<=0, Ca<=1, ID<=15, Mg<=0.7) [RHS<=1.4]` | #393, #396, #418, #422, #556, #681 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #483, #541, #551 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #488 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #407, #409, #410, #476, #477, #495 | sbilanciata × 6 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #440 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #570, #601, #665, #666, #694 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #425, #627, #630, #656, #657, #682 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #661 `Na <- (Al<=0.1, Ca<=2, ID<=13, K<=0) [RHS<=1.4]` | #427, #610 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510, #550, #552 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #434 `Na <- (Al<=0.8, Ca<=3, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.4]` | #433, #437, #470, #490, #544 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436, #645 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #481 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.4]` | #439, #475, #480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442, #494 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #443 `Na <- (Ca<=1, Fe<=0, ID<=15, K<=0, Mg<=1.5) [RHS<=1.4]` | #520 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #448, #449, #492, #496 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #447, #622 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453, #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #542 `Na <- (Al<=0.8, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #461, #554 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #468 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #526, #625, #642 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #473 `Na <- (Al<=0, ID<=10, Si<=0.5) [RHS<=1.4]` | #636, #684 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #568, #618, #680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696, #703 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #515 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #516, #574, #578 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #579 `Na <- (Al<=0.9, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #547, #617, #634, #635 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #626 `Na <- (Al<=0, ID<=15, Mg<=0.4, Si<=1) [RHS<=1.4]` | #548, #621 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #628 `Na <- (Al<=0, ID<=10, Mg<=0.6, Si<=1.5) [RHS<=1.4]` | #549, #629, #653, #683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #560 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.4]` | #624 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #695, #700 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #996 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #974 `Na <- (Al<=0.1, ID<=5, K<=0, Si<=1.5) [RHS<=1.3]` | #709, #846 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #710 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #726, #783 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #749, #750 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #721, #722 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #723 `Na <- (Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #770, #784 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747, #801, #831, #832, #850 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #787 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #748 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #842, #844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #753, #847, #922, #947, #954 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #761, #1021 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #765, #853, #961, #968, #1018 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #825, #835, #869, #939, #1004 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1039 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802, #1007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #877 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #804 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #899 `Na <- (Al<=0.4, Ca<=0, K<=0.3, Mg<=0.8, Si<=0.7) [RHS<=1.3]` | #805, #807 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #815, #817 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #814 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #816, #878, #887, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #827 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #828 `Na <- (Al<=0.2, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #830, #833, #843 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971, #1023, #1024 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #867 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=1, Type<=1) [RHS<=1.3]` | #868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013, #1030 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #886 `Na <- (Al<=0.7, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #890, #900, #965, #997, #998, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #892, #894 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #927, #991, #1017 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #955 `Na <- (Al<=0, Ca<=5, K<=0.3, Si<=0.5, Type<=1) [RHS<=1.3]` | #1027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1008 `Na <- (Al<=0, K<=0.2, Mg<=1.5, Si<=1.2, Type<=0) [RHS<=1.3]` | #1032, #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011, #1028 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1036 `Na <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1031 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1046, #1082, #1083, #1225, #1230, #1232, #1248, #1258, #1262, #1265 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1050 `Na <- (Al<=0, Ca<=4, ID<=15, K<=0.3, Mg<=1.3) [RHS<=1.2]` | #1052, #1053, #1066, #1067, #1154, #1155, #1189, #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1271 `Na <- (Al<=0, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.2]` | #1057, #1058, #1068, #1160, #1289, #1342 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1191, #1244, #1257, #1276, #1344, #1345 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1187, #1293 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1156, #1183, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1157, #1312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1311 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1118, #1119, #1148, #1168, #1330, #1331 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1303 `Na <- (Al<=0.2, ID<=2, K<=0, Si<=1.1) [RHS<=1.2]` | #1090, #1159, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1091, #1332 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1099 `Na <- (Ca<=1, ID<=2, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1245, #1356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1163, #1274, #1292, #1297 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1127 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1353 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1283 `Na <- (Al<=0, Ca<=4, ID<=4, K<=0.2) [RHS<=1.2]` | #1161, #1300, #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1173, #1213, #1243, #1260, #1261, #1275, #1343 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1333 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1224 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #1347, #1350, #1351 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1337 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #1241, #1322 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1340 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #1317, #1336, #1349, #1355 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1360, #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1477 `Na <- (Ca<=4, ID<=14, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1363, #1421, #1422, #1423, #1459, #1460, #1461, #1462, #1475 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1361 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1450 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.5) [RHS<=1.1]` | #1362, #1453 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1366 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #1403, #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1426, #1445, #1482, #1483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1385 `Na <- (Ca<=1, ID<=8, Si<=0) [RHS<=1.1]` | #1398, #1431, #1465, #1474, #1478, #1480 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1391 `Na <- (Al<=0.3, Mg<=1.3, Si<=0, Type<=0) [RHS<=1.1]` | #1393, #1435 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1397 `Na <- (Ca<=1, ID<=14, Mg<=1.3, Si<=0) [RHS<=1.1]` | #1430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1410, #1446, #1447, #1451 | sbilanciata × 4 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1440, #1484, #1485, #1486 | sbilanciata × 5 |
| RHS=Na, soglia 1.1 | #1442 `Na <- (Al<=0.5, ID<=14, K<=0.1, Si<=0.1) [RHS<=1.1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1500, #1518, #1520, #1540 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1497, #1502, #1507, #1514, #1515, #1522, #1531, #1533, #1537, #1538, #1541 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1 | #1525 `Na <- (ID<=15, K<=0.2, Mg<=1.5, Si<=0) [RHS<=1]` | #1494, #1529, #1536, #1539 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1495 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1534 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1503, #1513, #1521 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1542, #1547 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1558, #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1556 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1560, #1564, #1584, #1585, #1611 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1579, #1592, #1594, #1608 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Na, soglia 0.9 | #1565 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #1595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1618, #1619 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1621, #1631, #1646 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #1627 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #1652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711, #1717 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1718, #1726, #1744, #1746 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2009 `Mg <- (Al<=0.3, ID<=3, Na<=0.8, Si<=0.2, Type<=0) [RHS<=1.5]` | #1826, #1855, #1887, #1916, #2012, #2100, #2103 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2019 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Si<=0) [RHS<=1.5]` | #1827, #1854, #1888, #1909, #1911, #1912, #1919, #1945, #2098, #2104, #2121 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #1915, #2013, #2052, #2069, #2127 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1831, #1877, #1880, #1881, #1883, #1905, #1906, #1960, #1961, #1969, #1971, #1989, #1992, #2023, #2035, #2054, #2055, #2056, #2059 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #1832, #2030, #2082, #2088, #2095 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1988 `Mg <- (Al<=0.3, Ca<=2, Na<=0, Si<=1.5, Type<=2) [RHS<=1.5]` | #1833, #1834, #2027, #2028, #2029 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #1872, #1874, #1879, #1967, #2075 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1837, #1935, #1941, #1977, #1981, #2057, #2079, #2080, #2081, #2093, #2110, #2134 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1873 `Mg <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.2, Type<=1) [RHS<=1.5]` | #1840, #1841 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1843 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1859, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2022, #2089 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1849 `Mg <- (Al<=0.8, ID<=12, K<=0.1, Na<=0.9, Si<=0) [RHS<=1.5]` | #1853, #2048, #2051 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2005 `Mg <- (Al<=0.6, ID<=12, Na<=0, Si<=0.3) [RHS<=1.5]` | #1862, #1865, #1921, #2007, #2015, #2038, #2044, #2049, #2061 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #2115 `Mg <- (Al<=0.3, Ca<=2, Fe<=0, K<=0.7, Na<=0, Type<=0) [RHS<=1.5]` | #1871, #2105, #2106, #2108, #2141, #2144 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1875 `Mg <- (Al<=0.1, K<=0, Na<=1, Si<=0.1, Type<=0) [RHS<=1.5]` | #1970, #2135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #2102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1900, #1901, #1953, #1955, #1959, #1968, #1986, #1995, #2000, #2086, #2087, #2138 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1952, #1972, #1994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #2063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1920 `Mg <- (Al<=0.6, Ca<=2, ID<=13, Na<=0, Si<=1.5) [RHS<=1.5]` | #1922, #1923, #2097 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1926 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1932, #1943 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2017 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.5) [RHS<=1.5]` | #1930, #2008, #2062 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2025, #2071, #2101, #2116 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1940, #2113 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1957, #2031, #2077, #2078, #2085, #2090, #2091, #2096 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1947 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.5, Si<=0.8) [RHS<=1.5]` | #2083 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1963 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1976, #1983 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2065 `Mg <- (Al<=0.6, Ca<=2, Fe<=0, ID<=13, K<=0.7, Na<=0) [RHS<=1.5]` | #1982, #2037, #2111 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #2047, #2119, #2123 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #2014, #2070 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2021 `Mg <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Na<=0.5, Si<=0) [RHS<=1.5]` | #2139, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2064 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2066 `Mg <- (Al<=0.4, Ca<=2, Fe<=0, ID<=15, K<=0.7, Na<=0) [RHS<=1.5]` | #2067, #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2076 `Mg <- (Al<=0.6, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.5]` | #2114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2142 `Mg <- (Al<=0.2, Ca<=2, Fe<=0, K<=0.2, Na<=0, Si<=1.5) [RHS<=1.5]` | #2107 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2140 `Mg <- (Al<=0.1, Ca<=2, Fe<=0, K<=0.4, Na<=0, Si<=0.9) [RHS<=1.5]` | #2145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2148, #2177, #2178, #2252, #2261, #2279, #2284 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2149, #2150, #2208, #2263, #2265, #2270 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2152, #2154, #2190, #2193, #2213, #2227, #2247, #2257 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2202 `Mg <- (Al<=0, Na<=0.2, Si<=0.3, Type<=1) [RHS<=1.4]` | #2155, #2172, #2198, #2214, #2266, #2292 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.4 | #2230 `Mg <- (Al<=0.1, Ca<=1, ID<=15, Si<=0) [RHS<=1.4]` | #2156, #2232, #2251, #2268, #2272, #2276 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2170, #2191, #2201, #2226, #2285, #2286 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2166, #2273 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2188, #2229, #2280 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2186 `Mg <- (Al<=1, Ca<=0, ID<=15, Na<=0.2, Si<=1.1) [RHS<=1.4]` | #2187, #2238, #2250 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2199 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2274 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2481, #2494 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2300, #2301, #2302, #2358, #2434, #2435, #2440, #2444, #2465, #2513, #2514, #2516, #2538, #2540, #2541, #2626 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2303, #2306 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2304, #2333, #2405, #2560, #2562, #2564, #2567, #2600 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2305, #2331, #2409, #2436, #2568, #2572 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2308, #2309, #2312, #2357, #2406, #2447, #2449, #2453, #2458, #2459, #2470, #2472, #2473, #2517, #2518, #2519, #2520, #2547, #2548, #2549, #2588 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2624 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2317 `Mg <- (Al<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2337, #2355, #2359, #2421, #2424, #2448, #2452, #2475, #2523, #2544 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2479, #2480, #2487, #2493, #2557, #2612 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2608 `Mg <- (Al<=0.3, K<=0, Na<=0) [RHS<=1.3]` | #2335, #2341, #2342, #2344, #2345, #2356, #2366, #2411, #2417, #2418, #2420, #2422, #2439, #2456, #2478, #2501, #2505, #2510, #2524, #2525, #2526, #2533, #2629, #2630 | condizione ridondante × 24 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2336, #2339, #2545 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2338 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2353, #2354, #2410, #2419, #2437, #2438, #2445, #2462, #2563, #2598 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2499, #2539, #2543, #2558, #2559, #2582 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2367 `Mg <- (Al<=0, Ca<=2, Na<=0.6, Si<=0.1) [RHS<=1.3]` | #2415, #2461, #2477 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2370 `Mg <- (Al<=0, Ca<=1, Na<=0.1, Si<=1.1) [RHS<=1.3]` | #2392, #2403, #2565, #2592 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2484 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0) [RHS<=1.3]` | #2380, #2381, #2382, #2537, #2589 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2385 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.4, Si<=1) [RHS<=1.3]` | #2387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2485 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2412 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.2) [RHS<=1.3]` | #2467, #2583 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2414 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.5, Si<=0.9) [RHS<=1.3]` | #2508, #2515 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2431 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=0.4) [RHS<=1.3]` | #2561, #2571, #2573, #2627 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446, #2463, #2497, #2504, #2509, #2511, #2531, #2631 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2483 `Mg <- (Al<=0.2, Ca<=2, ID<=8, Na<=0) [RHS<=1.3]` | #2457, #2490, #2532, #2554, #2555, #2556, #2602, #2603 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2500 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2610, #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2535 `Mg <- (Al<=0.1, ID<=4, K<=0.2, Na<=0.2) [RHS<=1.3]` | #2551 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2536 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2566 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Fe<=0, Na<=0, Type<=0) [RHS<=1.3]` | #2604, #2605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2590 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1.3]` | #2591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2632, #2637, #2654, #2708, #2746 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.2 | #2679 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2681, #2692, #2700, #2701, #2702, #2703, #2706, #2707, #2710, #2713, #2714 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2684, #2685 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2642 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #2643, #2687, #2688, #2725, #2726, #2729, #2730 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2657 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #2644, #2659, #2662, #2677, #2720, #2727, #2734, #2735, #2736, #2739, #2744 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2645 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.1, Na<=0.7) [RHS<=1.2]` | #2660, #2661 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2738 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #2665, #2731, #2733 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2728, #2732 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2680 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #2715, #2716, #2717, #2741 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2722 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=1.2]` | #2686, #2689, #2690, #2691, #2723 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2796 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=0.7, Type<=5) [RHS<=1.1]` | #2748, #2754, #2797, #2823, #2831, #2833, #2857 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2870 `Mg <- (Ca<=0, Na<=0.2, Si<=0.5, Type<=0) [RHS<=1.1]` | #2749, #2750, #2766, #2767, #2771, #2800, #2801, #2814, #2820, #2844, #2845, #2846, #2851, #2864 | condizione ridondante × 14 |
| RHS=Mg, soglia 1.1 | #2751 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #2753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2882 `Mg <- (ID<=13, Na<=0.2, Si<=0) [RHS<=1.1]` | #2756, #2810 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2798 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2768 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2815 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2776 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, ID<=13, Na<=0.7, Si<=1.1) [RHS<=1.1]` | #2777, #2778, #2781, #2855, #2856 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2782 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, Na<=1.5, Si<=0) [RHS<=1.1]` | #2865, #2866 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2783 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #2786, #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2824, #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2852 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2883 `Mg <- (ID<=2, Na<=0.2, Si<=0.5) [RHS<=1.1]` | #2812 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2817 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #2818, #2827, #2828, #2830 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2826 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.9, Type<=4) [RHS<=1.1]` | #2835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2978, #2994, #3090, #3092 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2888, #2891, #2966, #2972, #3063 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #2919 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #2890, #2892, #2941, #2970, #2996, #3040 | condizione ridondante × 6 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2893, #2895, #2912, #2942, #2944, #2947, #2960, #2965, #2968, #3012, #3035, #3062, #3097, #3098, #3111 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2946, #3049, #3050 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2932 `Mg <- (Ca<=0, ID<=15, Na<=0.2, Si<=0.7) [RHS<=1]` | #2902, #2904, #2922, #2923, #2925, #2927, #2928, #2931, #2934, #2937, #2956, #2958, #2983, #2986, #2988, #2990, #2991, #3007, #3008, #3024, #3025, #3026, #3028, #3029, #3033, #3034, #3037, #3038, #3039, #3041, #3043, #3044, #3056, #3083, #3094, #3102 | condizione ridondante × 36 |
| RHS=Mg, soglia 1 | #2903 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #3004, #3009, #3010, #3048, #3061, #3072, #3073, #3112 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #2911 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2913 `Mg <- (Al<=0, Ba<=0, ID<=15, K<=0.1, Si<=0.2) [RHS<=1]` | #2967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2935 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=15, Na<=0.9, Si<=0.7) [RHS<=1]` | #3060, #3117 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #3055 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2997 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.1, Na<=0.8, Type<=3) [RHS<=1]` | #3001, #3070 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3071 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.9, Si<=0.7) [RHS<=1]` | #3005, #3069 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #3053 `Mg <- (Al<=0.2, Ca<=0, ID<=15, K<=0.3, Na<=0.6) [RHS<=1]` | #3105 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3246 `Mg <- (Ca<=1, ID<=15, Na<=0.3, Si<=0) [RHS<=0.9]` | #3119, #3121, #3124, #3141, #3158, #3159, #3162, #3163, #3165, #3166, #3190, #3191, #3215, #3216, #3218, #3225, #3226, #3229, #3231, #3253, #3257, #3260, #3299, #3308, #3341, #3381, #3400, #3401, #3454, #3455, #3457, #3458, #3475, #3481, #3485, #3503, #3504 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3196 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3125, #3129, #3131, #3170, #3179, #3210, #3230, #3241, #3263, #3264, #3266, #3293, #3294, #3297, #3303, #3304, #3309, #3310, #3312, #3334, #3335, #3360, #3393, #3396, #3406, #3407, #3466, #3483 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #3130 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #3180, #3429 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3184 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3188 `Mg <- (K<=0, Na<=0, Type<=0) [RHS<=0.9]` | #3144, #3181, #3182, #3185 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3408 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3149, #3343 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3153 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #3235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3154, #3155 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3240 `Mg <- (Al<=0.3, Ca<=2, ID<=15, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3311, #3314 | sbilanciata × 3 |
| RHS=Mg, soglia 0.9 | #3183 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3247 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=1.1) [RHS<=0.9]` | #3205, #3206, #3207, #3208, #3209, #3211, #3212, #3213, #3214, #3220, #3227, #3248, #3249, #3250, #3252, #3255, #3282, #3325, #3346, #3356, #3369, #3370, #3371, #3372, #3373, #3374, #3375, #3376, #3378, #3380, #3398, #3410, #3412, #3413, #3414, #3415, #3416, #3421, #3423, #3424, #3436, #3438, #3448, #3450, #3456, #3463, #3498, #3502 | condizione ridondante × 48 |
| RHS=Mg, soglia 0.9 | #3323 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #3221, #3222, #3242 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228, #3340 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3237 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3238, #3460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3251 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=13, Na<=0.9, Si<=1.1) [RHS<=0.9]` | #3254, #3418, #3419, #3420, #3422 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3268 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=0.4, Si<=0.5) [RHS<=0.9]` | #3443, #3445, #3452, #3491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3275 `Mg <- (Al<=0.3, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.9]` | #3389, #3433 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3328 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #3331, #3392, #3426 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3432 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3351, #3352, #3353, #3354, #3355, #3434, #3435 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3402 `Mg <- (Al<=0.2, Ca<=0, ID<=14, K<=0.3, Na<=0.6) [RHS<=0.9]` | #3479 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3403 `Mg <- (Al<=0, Ca<=1, ID<=15, K<=0.3, Na<=1) [RHS<=0.9]` | #3464, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3674, #3680, #3717, #3743 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3525, #3561, #3584, #3679, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530, #3575 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #3652 `Mg <- (Ca<=0, ID<=9, Na<=0.2, Si<=1.1) [RHS<=0.8]` | #3531, #3532, #3533, #3534, #3535, #3538, #3539, #3540, #3541, #3542, #3543, #3545, #3546, #3547, #3548, #3554, #3567, #3618, #3636, #3638, #3640, #3644, #3657, #3663 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3552 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3560 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #3579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3654 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #3562, #3598, #3633, #3637, #3639, #3642, #3645, #3661, #3751 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.8 | #3660 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=1.1) [RHS<=0.8]` | #3596, #3597, #3599, #3600, #3601, #3602, #3662, #3664, #3668 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3741 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3647, #3651, #3656, #3744 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3737 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #3707 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3725 `Mg <- (ID<=15, Na<=0.1, Si<=0) [RHS<=0.8]` | #3739 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3912 `Mg <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.7]` | #3764, #3770, #3771, #3772, #3774, #3775, #3778, #3783, #3788, #3806, #3820, #3824, #3836, #3838, #3840, #3851, #3856, #3866, #3910 | condizione ridondante × 19 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3858, #3872 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3855 `Mg <- (Ca<=0, ID<=14, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3787, #3819, #3823, #3827, #3828, #3837, #3839, #3847, #3861, #3909, #3918 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3795 `Mg <- (Al<=0.2, Ca<=0, ID<=14, K<=0.2, Na<=0.6) [RHS<=0.7]` | #3879 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811, #3900 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3904 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3860 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=0.8) [RHS<=0.7]` | #3818, #3862, #3867, #3868 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3895 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3849, #3869 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3888 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #3898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3897 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3901 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #4045 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.2) [RHS<=0.6]` | #3934, #3935, #3936, #3937, #3938, #3961, #3965, #3972, #3973, #3975, #3976, #4007, #4054 | condizione ridondante × 13 |
| RHS=Mg, soglia 0.6 | #3966 `Mg <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.6) [RHS<=0.6]` | #3968, #4029, #4030 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #4024 `Mg <- (Ca<=0, ID<=7, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #3985, #4043, #4053 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4143 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #4062, #4126, #4192 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #4237 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #4063, #4174, #4193, #4221 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4176 `Mg <- (Ca<=0, ID<=4, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #4074, #4075, #4081, #4082, #4083, #4092, #4106, #4107, #4129, #4131, #4134, #4147, #4151, #4162, #4167, #4179, #4183, #4185, #4187, #4216, #4243 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4235 `Mg <- (Ca<=0, ID<=2, Na<=0.2) [RHS<=0.5]` | #4110, #4114, #4119, #4120, #4130, #4133, #4135, #4150, #4158, #4166, #4173, #4177, #4181, #4184, #4186, #4190, #4215, #4223 | condizione ridondante × 18 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4200 `Mg <- (Al<=0.2, ID<=1, K<=0, Si<=1.5) [RHS<=0.5]` | #4113, #4121, #4122, #4203 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4217 `Mg <- (Al<=0.2, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.5]` | #4140 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4180 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4261 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #4248, #4250, #4302 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.4 | #4264 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4290 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4313, #4375 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4324 `Mg <- (Ca<=0, ID<=2, Na<=0.3, Si<=0.3) [RHS<=0.3]` | #4318, #4319, #4328, #4358 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4377 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4399 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4381 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4382, #4392 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #4416 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4471 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #4419, #4443, #4472 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4447 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4448, #4481 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4674, #4692, #4709, #4737, #4771, #4785, #4786, #4788, #4791 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4711, #4716, #4798 | condizione ridondante × 8 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4628, #4675, #4799 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4715 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4712, #4751 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4747, #4748, #4749, #4813 | condizione ridondante × 11 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4664 `Al <- (Ba<=1, ID<=13, Na<=0.2) [RHS<=1.5]` | #4617, #4688 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4618, #4695, #4752, #4755, #4816 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4683 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4623, #4682, #4730, #4814 | sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4624 `Al <- (Ba<=0, Ca<=1, ID<=8, Mg<=1.5) [RHS<=1.5]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4631 `Al <- (Ba<=0, Ca<=1, Na<=1.5, Si<=0.6, Type<=1) [RHS<=1.5]` | #4702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4636, #4637 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4699, #4727, #4759, #4774 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4641 `Al <- (K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4676 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4643 `Al <- (ID<=15, K<=1.1, Na<=0.7, Type<=0) [RHS<=1.5]` | #4672, #4684, #4770 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4644, #4687, #4787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4790, #4825 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4651, #4673, #4781 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4764 `Al <- (ID<=4, K<=1, Na<=1.5) [RHS<=1.5]` | #4657, #4690, #4721 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4661 `Al <- (Ca<=3, ID<=15, K<=0.5, Type<=0) [RHS<=1.5]` | #4735, #4739, #4778 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4784 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4667 `Al <- (Ba<=1, ID<=7, Na<=0.3) [RHS<=1.5]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4704, #4706, #4725, #4745, #4800, #4808, #4809, #4815 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4678 `Al <- (Ba<=0, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681, #4733, #4803 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4685 `Al <- (Ca<=4, ID<=15, Na<=0.7, Type<=0) [RHS<=1.5]` | #4696 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4740 `Al <- (Ca<=3, ID<=7, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4697, #4753, #4756 | sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4701, #4773, #4789 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4705 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4710 `Al <- (ID<=7, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4761 `Al <- (Ba<=0, K<=0.5, Si<=1.5, Type<=0) [RHS<=1.5]` | #4807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4830 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4874 `Al <- (Ba<=0, Ca<=1, Na<=0.9, Si<=0.2, Type<=3) [RHS<=1.4]` | #4834 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4920 `Al <- (Ca<=3, ID<=13, Na<=0.2, Type<=1) [RHS<=1.4]` | #4836 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4837 `Al <- (Ca<=2, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #4839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4840 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.3, Type<=4) [RHS<=1.4]` | #4860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4899 `Al <- (Mg<=0.2, Na<=0, Type<=4) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4919 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4852 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #4846, #4856, #4940, #4952, #4954 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4847, #4905 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4850 `Al <- (Ba<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4853 `Al <- (Ba<=0, K<=0.6, Na<=0.3, Si<=0.5) [RHS<=1.4]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4861, #4878, #4927 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4902, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4953 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4871 `Al <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4885, #4938 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4888 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4903 `Al <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4936 `Al <- (Ca<=3, ID<=13, Na<=0.1) [RHS<=1.4]` | #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4944 `Al <- (Ba<=0, Ca<=1, K<=0.3, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #4963, #4967, #4975, #4976, #4983, #4987, #4988, #4990, #5039, #5062, #5063, #5065, #5086 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5040 `Al <- (Ba<=0, Mg<=0, Na<=0.1) [RHS<=1.3]` | #4965 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4981 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.5) [RHS<=1.3]` | #4974, #4982, #4998, #5017, #5041, #5046, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5031 `Al <- (Ca<=1, Na<=0.3, Si<=1.5, Type<=2) [RHS<=1.3]` | #4978, #4993, #5016, #5033 | sbilanciata × 4 |
| RHS=Al, soglia 1.3 | #4979 `Al <- (Ca<=1, Mg<=0.6, Na<=0.2, Type<=2) [RHS<=1.3]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5061 `Al <- (Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.3]` | #4989 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5070 `Al <- (Ca<=1, Na<=0.1, Si<=0.4) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5007 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8, Type<=4) [RHS<=1.3]` | #5042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #5030, #5032 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5013 `Al <- (Ca<=2, K<=0.9, Na<=0, Type<=3) [RHS<=1.3]` | #5047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5014, #5019 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #5015, #5018, #5020 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5029 `Al <- (Ba<=1, ID<=2, Na<=0.3) [RHS<=1.3]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5095 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5144 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5107, #5200, #5202 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5110, #5111, #5226 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5124 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.2]` | #5125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5128, #5235 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5133 `Al <- (Ba<=0, Ca<=3, ID<=15, Na<=0.2) [RHS<=1.2]` | #5239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5134, #5238 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5165, #5166, #5169, #5171, #5192, #5193, #5210 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5161 `Al <- (Ba<=0, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1.2]` | #5234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5203, #5206, #5208 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5199 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5247 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #5182 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5318 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5398 `Al <- (ID<=9, Mg<=1, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5253, #5401, #5403 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5325 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1) [RHS<=1.1]` | #5254, #5342 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5257 `Al <- (Ca<=2, ID<=12, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5350, #5352, #5454 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5259, #5260, #5286, #5287, #5288, #5310, #5358, #5362, #5420, #5526 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5349 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5267 `Al <- (ID<=9, Na<=0.2, Si<=1.5, Type<=1) [RHS<=1.1]` | #5506 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5412, #5467, #5489 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5323 `Al <- (Ca<=2, ID<=7, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5270, #5397 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5272 `Al <- (Ca<=0, Mg<=0.2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #5282, #5338, #5436, #5492 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5496, #5524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5490 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5486, #5491, #5493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5283 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=4) [RHS<=1.1]` | #5387, #5389 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5487 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5303 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #5416 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5465, #5513 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5308 `Al <- (ID<=2, K<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5311 `Al <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5444, #5482, #5485 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5370, #5371, #5439 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5356, #5372, #5440, #5471 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5321 `Al <- (Ca<=1, ID<=11, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5329 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5330, #5373 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5332 `Al <- (Ba<=0, Ca<=1, K<=0.5, Na<=0.1, Type<=2) [RHS<=1.1]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5336 `Al <- (Ba<=0, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5359, #5365, #5423, #5450 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5488 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5346 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #5379, #5422, #5461 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5469 `Al <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.6, Type<=1) [RHS<=1.1]` | #5355, #5407, #5470 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5448, #5473, #5476, #5501 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5462 `Al <- (Ba<=0, K<=0.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5377 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5392 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5528 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #5391 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5399 `Al <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5460 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5408 `Al <- (Ba<=2, Ca<=2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5499 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5409, #5432, #5449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5411 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5468 `Al <- (ID<=7, K<=1.5, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5502 `Al <- (Mg<=1.5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #5417, #5478, #5481 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5442 `Al <- (Ba<=0, Ca<=2, ID<=11, K<=0.7, Na<=0.3) [RHS<=1.1]` | #5459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5443 `Al <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5452, #5453 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5510 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5530, #5800, #5808, #5842 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5818 `Al <- (Ca<=2, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #5531, #5685, #5841 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5731 `Al <- (Ca<=2, ID<=12, Mg<=1.5, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5651, #5660, #5789 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5535 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5536 `Al <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1]` | #5683 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5656, #5891 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5538 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5780, #5783 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5681 `Al <- (Ca<=2, ID<=12, K<=0.7, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5682, #5801, #5825 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5569, #5595, #5694, #5867 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5546 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #5614, #5620, #5621 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5551 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5555, #5557, #5711 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5587, #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5705 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826, #5827 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5628 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5584, #5585, #5858, #5888 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5591 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #5626, #5734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5593, #5679, #5759 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5680, #5760, #5761 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5624 `Al <- (Ca<=0, ID<=13, Si<=0.6) [RHS<=1]` | #5596, #5607, #5611, #5820, #5846 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5598, #5636 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5599, #5647, #5658, #5811, #5861, #5871, #5872 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5600 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #5862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5601 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5650, #5857 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5604 `Al <- (Ca<=2, ID<=12, Na<=0.1, Si<=1) [RHS<=1]` | #5613, #5869 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5727 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5610, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5695, #5769, #5865 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5616 `Al <- (ID<=15, K<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #5676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5617 `Al <- (ID<=15, K<=1.2, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #5677, #5796 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5673 `Al <- (Ba<=1, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5619, #5674, #5797, #5798 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5627, #5849 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5635 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #5654 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5718 `Al <- (ID<=10, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5637, #5786 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5748, #5749 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5652 `Al <- (Ca<=2, ID<=13, K<=0.4, Mg<=1.5, Na<=0.2) [RHS<=1]` | #5790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5653 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.8, Si<=0.6) [RHS<=1]` | #5723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5661 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #5663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5664, #5863 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5675 `Al <- (Ba<=1, ID<=7, Na<=1, Si<=0.3, Type<=1) [RHS<=1]` | #5722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5757 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5678, #5726, #5799 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5689 `Al <- (Ca<=1, ID<=15, K<=0.5, Na<=0.6, Si<=0.4) [RHS<=1]` | #5691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5696 `Al <- (Ca<=2, ID<=13, K<=0.4, Na<=0.2, Si<=0.7) [RHS<=1]` | #5770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5828, #5851 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5855 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5755, #5781, #5823 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5752 `Al <- (ID<=15, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5721, #5762 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5765 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #5787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5784 `Al <- (Ba<=1, ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5892, #5893 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6327 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5895, #5935, #6055 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6180, #6310, #6338 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6259 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6134 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6376 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #5902, #6005, #6132, #6139, #6237, #6273, #6282, #6352 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6070, #6096, #6300 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6125, #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6368, #6369 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5909 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.9]` | #5911, #6126, #6131, #6138 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5960, #5994, #6038, #6102, #6108, #6191, #6210, #6228, #6278, #6296, #6340, #6346 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6083 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5931, #5990, #6077, #6176, #6184 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5951, #6000 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6365 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5929 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6062 `Al <- (ID<=7, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5932 `Al <- (ID<=9, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #6234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5999, #6222, #6309 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5939 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6323 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #5942 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6025 `Al <- (Ca<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #5958, #6144, #6383 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6039, #6114, #6359, #6360 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5963, #6014, #6015, #6312, #6313 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6018, #6122, #6317 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5967 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #6019, #6020, #6239 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5971 `Al <- (Ca<=1, K<=0.1, Mg<=0, Si<=0.2, Type<=3) [RHS<=0.9]` | #5983, #5984, #5985 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6335 `Al <- (Ca<=1, ID<=15, Mg<=0, Si<=0.1) [RHS<=0.9]` | #5975 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #6041, #6212, #6389 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6225 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #5997, #6187, #6216 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6219 `Al <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #5998, #6106 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6118, #6123, #6269, #6342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6285, #6354 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6013 `Al <- (K<=1.3, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #6073, #6171 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6104 `Al <- (Ca<=1, ID<=10, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6021, #6236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6022 `Al <- (ID<=15, K<=1.2, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6090, #6274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6328 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #6051, #6156, #6158, #6215, #6331, #6332, #6333 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6054, #6059, #6175 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6056 `Al <- (ID<=6, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6150, #6166, #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6061 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #6151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6172, #6173 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6255 `Al <- (Ba<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6068, #6072, #6074, #6165, #6170, #6258, #6367, #6371 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6135 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.2) [RHS<=0.9]` | #6080 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6084 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6302, #6303, #6311 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6167 `Al <- (Ca<=1, ID<=12, Mg<=0.3, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #6105, #6188 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6119 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #6137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6245, #6284, #6388 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6133 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6250 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6140 `Al <- (ID<=4, K<=1.2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6257, #6261 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6266 `Al <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0.9]` | #6141, #6363, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203, #6208 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6162 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6189, #6217 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6164 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6181 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6185 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6201, #6318 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6218 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6267 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6283 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #6287 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6341 `Al <- (ID<=1, Na<=0.3, Type<=1) [RHS<=0.9]` | #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #6385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6372 `Al <- (ID<=12, Mg<=0.3, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6424, #6544, #6683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6394 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6418, #6536, #6598 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6526, #6581, #6612, #6613 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6405 `Al <- (Ca<=2, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.8]` | #6421, #6466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6464 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6407 `Al <- (Ca<=2, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6408 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #6467, #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6548 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6409, #6426, #6429, #6468 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6534, #6535, #6644 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6555 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6470, #6528, #6533, #6601, #6603, #6608, #6614 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6636, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6417, #6604 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6430 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6531, #6706 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6452 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6453, #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6471, #6520, #6521, #6522 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6478, #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6688 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6690, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6489, #6739 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6488 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.3) [RHS<=0.8]` | #6569, #6640 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6619 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #6499, #6568, #6637 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6500 `Al <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #6556, #6673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6508 `Al <- (K<=0.3, Mg<=1.5, Si<=0, Type<=0) [RHS<=0.8]` | #6515, #6695, #6697, #6702 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6682 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #6525, #6543, #6588 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6527 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6685 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6529, #6597 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6550, #6551, #6655, #6661, #6705 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6610, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6582 `Al <- (ID<=9, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #6605, #6607, #6643 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6586 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #6707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6647 `Al <- (K<=1.3, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6627, #6628, #6629 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6669 `Al <- (ID<=1, K<=1.3, Na<=0.3) [RHS<=0.8]` | #6733 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6728 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6774, #6900, #6965, #7076 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6750 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #6780, #6914 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6892 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6759, #6773, #6811, #6928, #6986, #6990 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6920 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6760, #6767, #6776, #6812, #6991 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7004 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6771 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6779 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6782, #6916, #7102 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6873 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #6789, #6790, #6792, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6793, #6816, #6871, #6883, #6885, #6933, #6934, #6945, #7022, #7097, #7099 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6814 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6817, #6831, #6872, #6884, #7100, #7101 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6796, #6820, #6832, #6876, #6877, #6888, #6889 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6797 `Al <- (Ba<=0, Ca<=1, ID<=13, K<=0.4, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6824, #6913, #7018, #7114 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6825 `Al <- (ID<=1, K<=1.3, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=0.7]` | #6929, #7119 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6826, #6911, #6943, #7092, #7122 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6835, #7085, #7131 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6910, #7001, #7091, #7133, #7135 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #7089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6844, #7082, #7083, #7086, #7090 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7080, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6961, #7132 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7084 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6855 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6931, #7019, #7120 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6909 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #6896, #6912, #6998, #7005, #7078, #7088 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6899 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6904, #6917, #7000, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6905 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6908, #6999 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7021 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #6979, #7025, #7037 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6985 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #7124, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7010 `Al <- (Ba<=0, ID<=2, K<=0.3, Na<=0.2) [RHS<=0.7]` | #7038 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7027, #7031 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7055 `Al <- (ID<=1, K<=1.3, Na<=0.2) [RHS<=0.7]` | #7130 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7214 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7154, #7161 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7185, #7193, #7354, #7452 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7173 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #7175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7388, #7423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7184, #7220, #7424, #7472, #7473, #7550, #7553, #7554 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7187, #7356, #7359 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7467, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7526 `Al <- (Ba<=1, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7202, #7462 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7237, #7239, #7294, #7301, #7371, #7377, #7381, #7382, #7402, #7406, #7431, #7440, #7492, #7494, #7495, #7497 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7240, #7372, #7410 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7436, #7441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404, #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7278 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7287 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7539 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7483 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7362, #7466 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7361, #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7629, #7807, #7823, #7844 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #7598 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #7780, #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7748 `Al <- (ID<=2, K<=1.3, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #7618, #7809, #7812 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #7908, #8034, #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #8106 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8254, #8530, #8531 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8255 `Si <- (Al<=0.7, Ca<=1, Mg<=1.3, Na<=0.3, Type<=3) [RHS<=1.5]` | #8257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8259, #8433, #8591, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262, #8298, #8299, #8363, #8364, #8371, #8553 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8456 `Si <- (Al<=0.1, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8266, #8277, #8289, #8311, #8313, #8332, #8360, #8399, #8401, #8412, #8501, #8502, #8569, #8608, #8644 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8268, #8269, #8271, #8314, #8349, #8350, #8351, #8352, #8372, #8373, #8438, #8440, #8441, #8450, #8481, #8489, #8490, #8564, #8578, #8598 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8632 `Si <- (Al<=0, Ca<=1, ID<=15, K<=0.3) [RHS<=1.5]` | #8274, #8276, #8280, #8304, #8305, #8307, #8483, #8497, #8621 | condizione ridondante × 9 |
| RHS=Si, soglia 1.5 | #8382 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0) [RHS<=1.5]` | #8278, #8292, #8306, #8312, #8325, #8342, #8362, #8400, #8410, #8411, #8457, #8463, #8464, #8467, #8470, #8499, #8511, #8517, #8555, #8556, #8557, #8562, #8594, #8612 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8282, #8414, #8452, #8454, #8478, #8479, #8494 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8284, #8444, #8460, #8461, #8491, #8492, #8538, #8567, #8568, #8601, #8623, #8634 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8443, #8580, #8602 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8389, #8473, #8638 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8409, #8635, #8637 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8577 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8295, #8319, #8327, #8328, #8337, #8374, #8377, #8423, #8424, #8427, #8503, #8518, #8519, #8525, #8527, #8639 | condizione ridondante × 8; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8641, #8642 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8300, #8303, #8370, #8383, #8426, #8428, #8469, #8529, #8596, #8610 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8361, #8405, #8462, #8515, #8659 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8343, #8345, #8550, #8551 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8582, #8588 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8356, #8475 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8359 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=1.5]` | #8357, #8358 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8368 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8390 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8369, #8386, #8404, #8528 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8552 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8436 `Si <- (Al<=0.2, Ca<=0, ID<=9, Na<=0.6) [RHS<=1.5]` | #8391, #8392, #8393, #8394, #8406, #8407, #8413, #8416, #8419, #8420, #8421, #8422, #8437, #8442, #8486, #8487, #8520, #8543, #8544, #8576, #8586, #8599 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8395, #8396, #8402 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8398, #8505, #8554 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8574 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1.5]` | #8449, #8575, #8583 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8537, #8573, #8622 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8507 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8535 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8626 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8542, #8625 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8566, #8624 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8649 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8579 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8581 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8658 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660, #8729, #8789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664, #8668 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8810 `Si <- (Ca<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8663, #8666, #8673, #8677, #8698, #8700, #8703, #8717, #8720, #8722, #8753, #8770, #8796, #8800, #8803, #8805, #8825, #8852, #8862, #8875, #8882, #8889 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8772 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8757 `Si <- (Al<=0.1, Ca<=0, K<=0.3, Mg<=0) [RHS<=1.4]` | #8676, #8678, #8679, #8680, #8699, #8702, #8711, #8718, #8721, #8724, #8798, #8801, #8804, #8806, #8824, #8833, #8853, #8863, #8880, #8883 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8815, #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8877 `Si <- (Al<=0.2, Ba<=2, Ca<=4, ID<=2, Mg<=0.2) [RHS<=1.4]` | #8683, #8793 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8688 `Si <- (Al<=0.2, Ba<=0, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8696 `Si <- (Ba<=0, Ca<=1, K<=0, Mg<=1, Na<=0.6, Type<=3) [RHS<=1.4]` | #8857, #8861 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8701, #8705, #8713, #8727, #8732, #8752 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8836, #8845 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8709, #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 7 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8712 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8892 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #8728, #8749, #8828 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8740, #8837 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8896 `Si <- (Al<=0.1, Ca<=0, ID<=15, Mg<=0) [RHS<=1.4]` | #8766, #8775, #8816, #8854, #8864, #8865, #8866, #8912, #8914, #8915, #8916 | condizione ridondante × 11 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8901 `Si <- (Al<=1, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8812, #8813, #8903, #8904 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8843, #8873 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8870 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=1.4]` | #8871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9282 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #8918, #8947, #8948, #8978, #8979, #8980, #8981, #8986, #8988, #8994, #9009, #9038, #9119, #9125, #9127, #9128, #9129, #9177, #9226, #9241, #9242, #9249, #9250, #9287 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9196 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #8921, #9194 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9262 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8924, #8929, #8975, #9027, #9078, #9134, #9284, #9286 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9033, #9040, #9041, #9044 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9231 `Si <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.3]` | #8932, #8934, #9014, #9048, #9049, #9050, #9053, #9056, #9058, #9062, #9081, #9082, #9087, #9090, #9145, #9151, #9160, #9161, #9214, #9253, #9254, #9255, #9256, #9278, #9293, #9295, #9296, #9299, #9307, #9312, #9318, #9319, #9321 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8933 `Si <- (Ca<=1, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.3]` | #9055, #9059, #9063, #9142, #9258 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8940, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9104, #9105, #9113, #9115, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8941 `Si <- (Al<=0.7, Ca<=0, Fe<=0, Na<=0) [RHS<=1.3]` | #9158, #9294 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8977, #8983, #8984, #8985, #9183, #9187, #9240, #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9088 `Si <- (Al<=0, Ca<=1, ID<=15, Na<=0.6) [RHS<=1.3]` | #8943, #8949, #8950, #8952, #8973, #9117, #9149, #9188 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8946 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Type<=0) [RHS<=1.3]` | #9034, #9042 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #9174, #9178, #9189, #9190, #9200 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8956 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #9030, #9195 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8974, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8959 `Si <- (Al<=0.1, Ca<=1, ID<=11, K<=0, Mg<=0.5) [RHS<=1.3]` | #8970, #8971, #8972, #9146 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8962 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966, #9097, #9118, #9133, #9228 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9279 `Si <- (Al<=1.5, Ca<=0, Mg<=0.5, Na<=0.3) [RHS<=1.3]` | #8993, #9005, #9280 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8998 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #9000, #9031, #9052, #9175, #9186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9238, #9290 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9010, #9039, #9180, #9239 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #9011, #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121, #9168 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9191 `Si <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=1.3]` | #9024, #9054, #9073 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9135, #9292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9212 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029, #9037 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9043, #9283 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9224, #9243, #9246 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225, #9227, #9271 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9076 `Si <- (Al<=0.2, K<=0.4, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9193, #9201, #9275, #9288 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9210 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9086 `Si <- (Al<=0.2, Ca<=0, ID<=5, Na<=0.6) [RHS<=1.3]` | #9091, #9101, #9102, #9144, #9150, #9152, #9164, #9211, #9213, #9229, #9297, #9306, #9311, #9317 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094, #9234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095, #9276 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9147, #9163 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9285 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9120 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9126, #9304 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9122, #9252 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #9205 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9141, #9270, #9272, #9273, #9274 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209, #9313 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9171, #9235 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #9281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9520 `Si <- (Al<=0.1, Ca<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9327, #9343, #9347, #9372, #9373, #9378, #9379, #9388, #9389, #9535, #9536, #9592, #9593, #9595, #9597, #9655, #9681, #9683, #9722, #9727 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426, #9624, #9626 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9329, #9428 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9500, #9700 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9521 `Si <- (Al<=0.1, Ca<=0, Na<=0.3, Type<=4) [RHS<=1.2]` | #9332, #9391, #9534, #9537, #9610, #9672, #9673, #9728, #9767, #9768 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9334, #9550, #9553, #9561, #9694, #9696, #9747 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9337, #9403, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9573 `Si <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9336, #9515, #9641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9505, #9508, #9513, #9516, #9590, #9614, #9636, #9763 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9341, #9346, #9360, #9387, #9652, #9671, #9682, #9725 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9342 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.2]` | #9348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621, #9628 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9560, #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9352, #9397, #9400, #9510 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9355, #9376, #9377, #9395, #9399, #9444, #9447, #9448, #9455, #9457, #9459, #9483, #9484, #9488, #9489, #9547, #9554, #9559, #9568, #9571, #9633, #9634, #9637, #9663, #9687, #9690, #9691, #9710, #9713, #9714, #9715, #9716, #9717, #9743, #9752, #9754, #9758, #9760, #9762, #9764, #9765 | condizione ridondante × 41 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383, #9424 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9364, #9646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9365, #9540, #9596, #9650, #9719, #9734 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9374, #9375, #9657, #9707, #9750 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9420, #9594, #9604, #9656, #9680, #9684 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9651 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #9385 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9390 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9600, #9601 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9580 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9543, #9660 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9468, #9607 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9524 `Si <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=1.2]` | #9414, #9517, #9525, #9544, #9609, #9648, #9649, #9674, #9702, #9724, #9729, #9731, #9732, #9733, #9735, #9751, #9766 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9416, #9469, #9475, #9606 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9662 `Si <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9440, #9443 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9613, #9675, #9737 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9452 `Si <- (Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9451, #9454 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9456, #9503, #9506 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9635, #9698 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9466 `Si <- (Al<=0.4, K<=0.3, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9472 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9473, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9712 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9685, #9686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9529 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9563 `Si <- (Al<=0.2, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.2]` | #9533, #9552 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9541, #9599 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9555 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #9638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9562 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9564 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565, #9582, #9585 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9575 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9608 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9583 `Si <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9579, #9584 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9778, #9780, #9781, #9790, #9814, #9837, #9839, #9840, #9845, #9846, #9849, #9851, #9856, #9857, #9873, #10000, #10006, #10047, #10054, #10064 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9956 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #9779, #9791, #9838, #9953, #10009, #10088 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9792, #9911, #9915, #9960, #9964, #10002, #10028, #10029 | condizione ridondante × 9 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9884, #10037, #10041 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9787, #9877, #9878, #9879, #10034, #10035 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9935 `Si <- (ID<=4, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9794, #9923, #9934, #9940, #10016 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9795, #9800, #9802, #9805, #9823, #9824, #9829, #9831, #9888, #9889, #9890, #9898, #9899, #9900, #9905, #9906, #9969, #9970, #9972, #10019, #10020, #10058, #10059, #10065, #10066, #10067, #10068, #10069, #10070, #10073, #10074, #10075, #10094, #10095, #10096, #10097, #10098, #10099, #10100, #10101, #10104, #10106 | condizione ridondante × 42 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9808, #9867, #9869, #9936 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9809, #9941, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9912 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9811, #9885, #10027 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9818 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9821, #9988, #9993 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #9822, #10090 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9973, #10093 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #10052, #10084, #10085, #10086 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #9842 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9872, #9944, #9997, #10003, #10007, #10056, #10062, #10063 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #10012, #10014, #10036, #10040 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9861 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.3) [RHS<=1.1]` | #9917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9948 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9870 `Si <- (Ca<=2, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9896, #9966, #9967, #10008 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #10015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874, #9893, #10082 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880, #9998, #10030 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9882, #9955, #9962, #10061 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9894 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9959, #10060 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9895 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9965, #10092 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9907 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9908 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981, #9987 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9982 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #10081 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9947 `Si <- (Al<=0.2, Ba<=2, ID<=2, Mg<=0.1, Na<=1.3) [RHS<=1.1]` | #9949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9951 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9980 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #10004, #10032 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10076 `Si <- (Ca<=1, ID<=15, K<=0.5, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10057, #10077 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10178, #10248, #10439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10197 `Si <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=1]` | #10110, #10112, #10113, #10116, #10118, #10120, #10121, #10122, #10159, #10182, #10187, #10193, #10194, #10195, #10198, #10249, #10250, #10251, #10257, #10260, #10262, #10263, #10264, #10265, #10305, #10318, #10341, #10342, #10346, #10347, #10362, #10403, #10409, #10411, #10422, #10426, #10427, #10441, #10443, #10444, #10466, #10467, #10468, #10469, #10496, #10499, #10501, #10502, #10504, #10505, #10507, #10509 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10117, #10399, #10404, #10415 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10256 `Si <- (Ca<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10114, #10243, #10298, #10299, #10307, #10310, #10311, #10313, #10315, #10337, #10340, #10414, #10418, #10420, #10423, #10425, #10447, #10449, #10451, #10453, #10471 | condizione ridondante × 21 |
| RHS=Si, soglia 1 | #10119 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10130 `Si <- (Ca<=0, ID<=4, K<=0.3, Na<=0.4) [RHS<=1]` | #10123, #10132, #10214, #10215, #10216, #10219, #10221, #10222, #10223, #10225, #10226, #10228, #10231, #10235, #10236, #10237, #10240, #10241, #10279, #10286, #10287, #10294, #10296, #10300, #10352, #10355, #10356, #10357, #10360, #10432, #10458, #10472, #10473, #10474, #10475, #10476, #10477, #10478, #10479, #10480, #10481, #10482, #10483, #10485, #10486, #10487, #10508, #10517, #10518, #10520, #10522, #10523, #10525, #10526, #10528, #10535, #10536, #10539 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10290, #10292, #10510, #10531 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10186 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10164, #10165, #10516, #10524 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10177, #10281, #10322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175, #10201, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10134, #10179, #10435, #10438, #10440 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10138 `Si <- (ID<=7, K<=1.5, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10268, #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10140, #10267, #10364, #10455 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10142, #10143, #10180, #10270, #10454 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10151, #10162, #10169, #10379, #10380, #10390 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383, #10563 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10437 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #10157, #10389 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10280 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10200 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #10331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10361, #10532 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10348, #10358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10208 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0, Na<=0.6) [RHS<=1]` | #10488 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10365 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #10213, #10335 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10293 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #10234, #10329 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10239, #10534, #10559 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10244 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10490 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10255, #10275, #10339, #10461, #10506 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10398 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10350, #10406 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10285 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10324, #10326, #10328 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10316 `Si <- (Al<=0.6, Ca<=0, K<=0.3, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10338, #10343, #10416, #10419, #10421, #10424, #10430, #10448, #10450, #10452, #10470 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462, #10484 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10387 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10545 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10457 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10395 `Si <- (Al<=0.7, K<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10515 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10513, #10527 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10546 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10560 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10571, #10572, #10573, #10577, #10612, #10613, #10614, #10625, #10626, #10665, #10700, #10741, #10743, #10745, #10746, #10747, #10748, #10749, #10752, #10754, #10761, #10791, #10795, #10799, #10800, #10801, #10802, #10807, #10830, #10835, #10863 | condizione ridondante × 31 |
| RHS=Si, soglia 0.9 | #10593 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10604, #10605, #10762, #10769, #10874 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10683, #10755, #10786, #10792 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10589, #10592, #10609, #10774, #10816, #10817 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10597, #10598, #10610, #10763 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10595 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10606, #10767, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10611, #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10599 `Si <- (ID<=15, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #10689, #10694, #10728 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10621 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #10732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10676 `Si <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.4) [RHS<=0.9]` | #10627, #10628, #10629, #10632, #10642, #10643, #10646, #10648, #10649, #10650, #10653, #10654, #10655, #10656, #10678, #10695, #10750, #10751, #10758, #10823, #10824, #10825, #10826, #10840, #10849, #10861 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.9 | #10716 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10631, #10658 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718, #10727 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10675 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #10652, #10719 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10766 `Si <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10659, #10740, #10778 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10768 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10698, #10699, #10829, #10837, #10838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10703 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10705, #10742, #10805, #10810, #10819 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10717 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #10735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726, #10777, #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10782 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10794, #10812 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10969 `Si <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10876, #10877, #10878, #10963, #10964, #10965, #10966, #10967, #10997, #10998, #11001, #11034, #11035, #11037, #11040, #11047, #11089, #11140, #11143, #11144, #11146 | condizione ridondante × 21 |
| RHS=Si, soglia 0.8 | #10883 `Si <- (Al<=0.1, Ca<=0, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.8]` | #10996, #11009, #11044, #11046, #11133, #11178 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #11158 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10945 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10894, #10898, #10899, #10902, #10926, #10927, #10930, #10932, #10942, #10952, #10953, #10956, #10981, #10991, #11039, #11061, #11097, #11098, #11118, #11121, #11134, #11135, #11136, #11137, #11138, #11139, #11156, #11170, #11174, #11196, #11203, #11204 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10915, #10921, #11103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10917 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11017 `Si <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10925, #11027, #11028 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #10946, #10954, #11013, #11059, #11065, #11164 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11016, #11057 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10948 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #10949, #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10989 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #10950, #11024, #11031 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #10955, #11123, #11168 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11180 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #10970 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10980 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #10993, #11029 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10988, #11211 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10990 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #11025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11000 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11063, #11125, #11165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11022 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11110, #11112, #11113, #11160, #11162, #11171, #11221 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #11058 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11122 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11060 `Si <- (Ba<=0, ID<=13, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.8]` | #11132 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11070 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #11085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11109 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #11126, #11129, #11159, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11119 `Si <- (Al<=0.2, Ba<=0, ID<=13, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11124 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11308 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #11227, #11246, #11247, #11257, #11261, #11292, #11293, #11295 | condizione ridondante × 8 |
| RHS=Si, soglia 0.7 | #11314 `Si <- (Ba<=0, ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.7]` | #11237, #11238, #11241, #11242 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11259, #11266, #11274, #11277, #11279, #11316 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11249 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #11258, #11262, #11273, #11315 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #11253 `Si <- (Al<=0.1, Mg<=0, Na<=0, Type<=0) [RHS<=0.7]` | #11252, #11254, #11271 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11286, #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #11297 `Si <- (Al<=0.2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11276, #11290, #11299 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11371 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.3) [RHS<=0.6]` | #11373, #11374, #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #11391 `Si <- (Al<=0.1, Ca<=0, Mg<=0, Na<=0) [RHS<=0.6]` | #11378 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11411 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #11515 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11442 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #11452, #11456, #11467, #11473, #11475, #11479, #11482, #11483 | condizione ridondante × 8 |
| RHS=Si, soglia 0.4 | #11516 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #11521, #11542, #11567 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11605 `K <- (Al<=0.8, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11640, #11654, #11672 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11678, #11679 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11655 `K <- (Al<=1.5, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11609, #11611, #11677, #11682 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11658 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11688 `K <- (Ca<=2, ID<=10, Na<=0.5) [RHS<=1.5]` | #11612, #11647, #11648, #11650, #11652 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11613 `K <- (Ca<=3, ID<=2, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #11684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11620 `K <- (Ba<=1, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11619 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11623 `K <- (Al<=1.1, Na<=0.1, Type<=0) [RHS<=1.5]` | #11638, #11649 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11635 `K <- (Al<=0.8, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11630, #11633, #11653 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11644 `K <- (Al<=0.8, Ba<=1, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11636 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632, #11637, #11641 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11646, #11673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11656 `K <- (Al<=0.2, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11667 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11689, #11716, #11995, #12186 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11691 `K <- (Al<=1.1, ID<=5, Na<=0.1) [RHS<=1.4]` | #11782, #12175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11692, #11710, #11918, #11925, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056, #12070, #12100, #12162, #12179, #12180, #12182 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11778, #11794, #11806, #11851, #11930, #11931, #11972, #12171 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #11900 `K <- (Al<=1, ID<=1) [RHS<=1.4]` | #11695, #12184 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11996, #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11739 `K <- (Ca<=2, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=1.4]` | #11697, #11887, #12049 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11698, #11742, #11745, #12023, #12027, #12028, #12044, #12045, #12046 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11699, #11754, #11828, #11840, #11845, #11846, #11969, #11971, #12008 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11704 `K <- (Al<=0.5, Ca<=3, Mg<=1.3, Na<=0.5, Type<=5) [RHS<=1.4]` | #11700, #12169 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11701 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11702, #11826, #12029, #12048 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #11703, #11831, #11842, #11927, #12011, #12038, #12059, #12103, #12107, #12108, #12109, #12112, #12113, #12146, #12165 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762, #11982 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11866 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11841, #11905, #11981 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11714 `K <- (Al<=0.6, Ba<=1, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11761 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11715 `K <- (Ca<=2, ID<=15, Mg<=1.4, Na<=1.5) [RHS<=1.4]` | #11827, #11960, #12172 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12177 `K <- (ID<=2, Na<=0.8, Si<=1.4) [RHS<=1.4]` | #11717, #11850 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11750, #11786, #11791, #11793, #11829, #11878, #11988, #12009, #12047, #12055, #12074, #12127 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #12087 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11723, #11810, #11836, #11867, #11882, #11911, #11967, #11989, #12124, #12126, #12183 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11724 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.4, Si<=1.5) [RHS<=1.4]` | #12030 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12134 `K <- (Ba<=1, Ca<=2, Si<=1.4, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889, #12016, #12017 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11730 `K <- (Ba<=1, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11728 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11729 `K <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=1.4]` | #11813, #11839, #11865 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11732 `K <- (Ba<=1, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11737, #11805, #11848 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11801, #11873, #12001 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11748, #11835, #11907, #12042, #12065, #12066, #12067, #12068, #12096, #12098, #12099, #12101, #12104, #12106, #12117, #12119, #12122, #12147, #12148, #12154, #12155, #12161 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12057 `K <- (Al<=0.8, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=1.4]` | #11743, #11747, #11830, #11834, #12053, #12063, #12064, #12076, #12078, #12114, #12115, #12116, #12149, #12150 | sbilanciata × 8; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11744 `K <- (Ca<=8, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12050, #12153 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11746 `K <- (Ca<=6, Mg<=0.1, Na<=1.5, Si<=0.7) [RHS<=1.4]` | #11946, #11953, #12052 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11749 `K <- (Ca<=2, Mg<=1.5, Na<=1.5, Si<=0.8) [RHS<=1.4]` | #12054 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11751 `K <- (Al<=0.7, Ca<=3, Mg<=0.9, Si<=1.5, Type<=1) [RHS<=1.4]` | #11752, #11753 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11756, #12088 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #12021 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11766, #12082, #12152 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11765 `K <- (Al<=0.5, Mg<=0.9, Si<=0.3) [RHS<=1.4]` | #12128 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12060, #12061, #12095, #12097, #12151 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11769, #11833, #11853, #11875, #11893, #11947, #11973 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11891, #12051 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12031 `K <- (Al<=0.8, Ba<=1, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11771 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11773 `K <- (Ba<=1, Ca<=2, Na<=1.1, Si<=1.5, Type<=1) [RHS<=1.4]` | #11772, #11774 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11780 `K <- (Al<=1.1, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #11777, #11779, #11783, #11784, #11807, #11868, #11906, #11929, #11932, #11933, #11934, #11935 | condizione ridondante × 5; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11781 `K <- (Al<=1.1, ID<=4, Mg<=1.4, Na<=1.5) [RHS<=1.4]` | #11796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #11785, #12069 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #12181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11880, #12083, #12170 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11869, #11871, #12000, #12123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11797 `K <- (Al<=0.6, Ba<=1, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11804 `K <- (Ba<=1, Ca<=2, ID<=10, Na<=0.5) [RHS<=1.4]` | #11803, #11997 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11915 `K <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.4]` | #11808, #11837, #11958, #11959, #12041, #12121, #12166 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11838, #11884, #11913, #11977, #11984 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812, #11965 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11814 `K <- (Al<=0.5, Ca<=2, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11885, #12167 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11816 `K <- (Al<=1.4, Ca<=2, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11815, #11824 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11817 `K <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=1.4) [RHS<=1.4]` | #12094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11821, #12091 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11822, #11941, #12018 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11823, #12024 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11955 `K <- (Al<=0.1, Ca<=2, Na<=0.2) [RHS<=1.4]` | #11825, #11923, #11951, #12158 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12075 `K <- (Al<=0.6, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #11832, #12077, #12080 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11847, #11852 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #12081 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11912 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11890, #11961, #11980, #11983, #12187 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #11863, #12020, #12026, #12043 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12037 `K <- (Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=1.4]` | #11864, #12118 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11870 `K <- (Al<=0.8, Ba<=1, ID<=2) [RHS<=1.4]` | #11903, #11993 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11879 `K <- (Ca<=2, ID<=7, Na<=1.5, Type<=0) [RHS<=1.4]` | #11978, #12036 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12084 `K <- (Ca<=3, ID<=15, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11881, #12085, #12086 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11902 `K <- (Ba<=1, ID<=7, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #11939 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12062 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11987 `K <- (Al<=0.5, Ca<=2, ID<=7, Type<=0) [RHS<=1.4]` | #11936, #11937 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11940 `K <- (Al<=0.1, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.4]` | #11944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12138 `K <- (Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11942, #11948 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11954 `K <- (Ba<=1, Ca<=2, Mg<=1.4, Na<=1.5, Type<=1) [RHS<=1.4]` | #12010 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #12089, #12141 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11974 `K <- (Al<=0.5, Ca<=2, Mg<=1.4, Type<=1) [RHS<=1.4]` | #11976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11998 `K <- (Al<=1.1, Ba<=1, Ca<=3, ID<=15, Na<=0.1) [RHS<=1.4]` | #12032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #12132 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12006 `K <- (Al<=1.4, Ba<=1, Ca<=2, ID<=12, Si<=1.4) [RHS<=1.4]` | #12005, #12007 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12033 `K <- (Ba<=1, Ca<=2, ID<=11, Na<=1.1, Si<=1.5) [RHS<=1.4]` | #12035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12058 `K <- (Al<=0.5, Mg<=1.3, Na<=0.2, Type<=5) [RHS<=1.4]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #12102, #12163 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12105 `K <- (Al<=0.5, Ca<=6, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12120 `K <- (Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=1.4]` | #12156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12125 `K <- (Al<=0.2, Ba<=1, Ca<=2, ID<=13) [RHS<=1.4]` | #12133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12129 `K <- (Al<=0.5, Ca<=3, ID<=15, Mg<=1.3) [RHS<=1.4]` | #12130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12219 `K <- (Ba<=0, ID<=4, Si<=1.4) [RHS<=1.2]` | #12207, #12238 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12209 `K <- (Al<=0.8, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12235, #12245 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12249, #12260, #12263 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12225 `K <- (Al<=1.1, Ba<=0, ID<=3, Mg<=1.5) [RHS<=1.2]` | #12239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12243, #12264, #12270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12277 `K <- (Ba<=1, ID<=3, Na<=0.4, Si<=1.4) [RHS<=1.2]` | #12247 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12329 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1.5, Si<=1.3) [RHS<=1.1]` | #12281 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12303, #12354, #12391, #12392, #12394 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12291 `K <- (Ca<=2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12317, #12421, #12447 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12299 `K <- (Ba<=0, Mg<=1.3, Na<=0.8, Si<=1.3, Type<=2) [RHS<=1.1]` | #12302, #12309 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12300 `K <- (Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1.1]` | #12301, #12393, #12410 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12306 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1.5, Type<=1) [RHS<=1.1]` | #12305, #12307, #12402, #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12311 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=1.1]` | #12312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12372 `K <- (Al<=0.1, Ca<=1, Na<=0.2) [RHS<=1.1]` | #12315 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12373 `K <- (Al<=0.2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #12326, #12452 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12328, #12426 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12331 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=1.5, Si<=1) [RHS<=1.1]` | #12334, #12335 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12432 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=1.4) [RHS<=1.1]` | #12333, #12434 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12337 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=4) [RHS<=1.1]` | #12377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12338 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=1.1]` | #12397 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12359 `K <- (Ba<=0, Ca<=8, Mg<=1.3, Na<=1.5, Si<=0.4) [RHS<=1.1]` | #12360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12361 `K <- (Ba<=0, Ca<=5, Mg<=1.3, Na<=1.5, Si<=1) [RHS<=1.1]` | #12369, #12395 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12363, #12385 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12384 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12367 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=1.1]` | #12375, #12415, #12416 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12376 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6) [RHS<=1.1]` | #12398 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12437 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12423 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #12429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12479, #12522, #12689, #12698 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12614 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1]` | #12457, #12466, #12484, #12701 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12459 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1.5, Si<=1.3, Type<=3) [RHS<=1]` | #12460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12462 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | #12478 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12464 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Type<=0) [RHS<=1]` | #12545, #12546, #12547, #12607, #12608, #12609, #12610, #12652, #12653, #12654, #12655 | condizione ridondante × 11 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12620, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12715 `K <- (Ba<=0, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1]` | #12467, #12534, #12622, #12684 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12469, #12470, #12513, #12516 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12471 `K <- (Al<=0.5, Ba<=1, Ca<=1, Na<=1.4, Type<=3) [RHS<=1]` | #12505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12475 `K <- (Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=1]` | #12523, #12561, #12641, #12643, #12664, #12665, #12713 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1 | #12673 `K <- (Ca<=1, Na<=0.9, Si<=1.5, Type<=1) [RHS<=1]` | #12476, #12555, #12671, #12675 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12480 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Si<=1.5) [RHS<=1]` | #12699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12485, #12615 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12596 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12491 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12506 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=1.5, Type<=0) [RHS<=1]` | #12639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12511 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.2, Type<=3) [RHS<=1]` | #12515, #12617 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12562 `K <- (Ba<=0, Ca<=2, ID<=8, Type<=0) [RHS<=1]` | #12514, #12524, #12559, #12560, #12577, #12578, #12640, #12642, #12644, #12666, #12676, #12677, #12679, #12680, #12714 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12519, #12667, #12678 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12647, #12681 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12526, #12624 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12543 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=0.6, Type<=3) [RHS<=1]` | #12656 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12551, #12552, #12553, #12554 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12563, #12616, #12712 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12564, #12572 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12588, #12589, #12593, #12598, #12599, #12604, #12605, #12606, #12635 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12587 `K <- (Al<=1.3, Ba<=0, Mg<=0.6, Na<=1.5, Si<=1) [RHS<=1]` | #12600, #12625 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12646, #12648, #12649, #12650, #12682, #12706 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12690 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.4) [RHS<=1]` | #12662 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12663 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12668 `K <- (Al<=0.3, Ca<=1, Si<=1.5, Type<=4) [RHS<=1]` | #12691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12683 `K <- (Al<=1.5, Ba<=0, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=3) [RHS<=1]` | #12687, #12688 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12707 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #12710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12737 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12854 `K <- (Al<=0.5, Ca<=1, ID<=15, Na<=0.9) [RHS<=0.9]` | #12727, #12885, #13001 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12749, #12759, #12905, #12940, #13002, #13015, #13021 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12774 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12729, #12731, #12922, #12923, #12941, #12942, #12965, #12967 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12805 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.1, Si<=1.4) [RHS<=0.9]` | #12730 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12741, #12816, #12817, #12818, #12821, #12889, #12890 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12998 `K <- (Ca<=1, ID<=14, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12739, #12762, #12794, #12826, #12887, #12888, #12912 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12743 `K <- (Al<=0.5, Ba<=1, Ca<=1, Na<=1, Type<=3) [RHS<=0.9]` | #12797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12908 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #12748, #12751, #12761, #12842, #12904, #12949, #12987, #12989, #13012, #13013 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12945 `K <- (Ca<=1, Na<=0.8, Si<=1.3, Type<=2) [RHS<=0.9]` | #12750, #12752, #12834, #12843, #12844, #12845, #12946, #12950 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13008 `K <- (Ba<=1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12776, #12963, #12968 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12925 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=14, Si<=1) [RHS<=0.9]` | #12754, #12926 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12836, #12944, #12996 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12903 `K <- (Ca<=1, Mg<=1.5, Na<=1, Type<=1) [RHS<=0.9]` | #12760, #12835, #12837, #12948, #12952, #12988, #12990, #12991, #13014, #13016 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12765 `K <- (Ba<=0, Mg<=1.3, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #12850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13009 `K <- (Ba<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #12766, #12819, #12897, #12933, #12974 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12769 `K <- (Al<=0.4, Ba<=0, Ca<=2, Mg<=1.5, Type<=0) [RHS<=0.9]` | #12931, #12971 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12773 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #12775, #12847, #12964 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12927, #12928, #12930, #12970 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12778 `K <- (Al<=1.2, Ba<=0, Ca<=1, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12827, #12830, #12831, #12832, #12853, #12884, #12910, #12957, #12999 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=K, soglia 0.9 | #12788 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.4, Si<=1.1) [RHS<=0.9]` | #12828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12791, #12966 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12846 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Type<=1) [RHS<=0.9]` | #12792, #12851, #12924, #12969 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12840, #12855 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13003 `K <- (Ca<=1, Si<=0.5, Type<=0) [RHS<=0.9]` | #12795, #12796, #12807, #12808, #12838, #12839, #12841, #12858, #12859, #12984 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12829 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1, Type<=4) [RHS<=0.9]` | #12799, #12811, #13017 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12993 `K <- (Ba<=1, Ca<=1, Na<=0.8, Si<=1) [RHS<=0.9]` | #12801, #12813 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12992 `K <- (Ba<=1, Ca<=1, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12803 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12810 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12820 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.9, Type<=4) [RHS<=0.9]` | #12822, #12935 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12849 `K <- (Al<=1.2, Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #12955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12865 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1.2, Si<=1.5) [RHS<=0.9]` | #12866, #12872 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12867, #12868, #12873, #12892, #12893 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12886 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=1, Type<=0) [RHS<=0.9]` | #12921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12916 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1, Type<=3) [RHS<=0.9]` | #12917, #12918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12980 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #12956, #12959, #12981 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12958 `K <- (Al<=0.5, Ca<=1, Si<=0.5, Type<=5) [RHS<=0.9]` | #12961, #12982 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13022 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13046, #13150 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13047, #13048, #13049, #13149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13050, #13052 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13031 `K <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=0.8]` | #13071, #13376, #13432, #13498, #13558 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13040, #13404, #13405, #13430, #13431, #13575 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13043, #13160, #13161, #13243, #13247, #13290, #13436, #13455, #13483, #13488, #13489, #13548, #13560 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13060, #13061, #13062, #13099, #13102, #13103, #13104, #13227, #13345, #13346, #13389, #13390, #13391, #13398, #13399, #13511, #13512, #13513, #13514, #13515, #13526, #13527, #13528, #13563, #13564, #13565, #13566, #13569, #13578 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13226 `K <- (Ca<=1, ID<=13, Na<=0.9, Type<=0) [RHS<=0.8]` | #13063, #13182, #13532 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13151 `K <- (Al<=1.1, Ba<=0, ID<=7, Mg<=1.3) [RHS<=0.8]` | #13064 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13387, #13466, #13471, #13579 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13451 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=13, Si<=1.1) [RHS<=0.8]` | #13087, #13450 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13181, #13223, #13240, #13261, #13263, #13318, #13472, #13486, #13561, #13568 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13534 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13100, #13228, #13270, #13535, #13553 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13397 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13101, #13229, #13533, #13550, #13567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13106 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=1.5) [RHS<=0.8]` | #13544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13107 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=1.5) [RHS<=0.8]` | #13153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13476, #13507 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13412, #13425, #13428 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13413 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13159 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #13117, #13140, #13141, #13164, #13177, #13178, #13180, #13245, #13246, #13251, #13351, #13427, #13435, #13438, #13440, #13487, #13490, #13492 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13517 `K <- (Ba<=1, Ca<=1, Na<=0.5, Si<=1.4) [RHS<=0.8]` | #13139, #13519 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13144 `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.3) [RHS<=0.8]` | #13145, #13147, #13495 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13146 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.5) [RHS<=0.8]` | #13545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13148 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #13452, #13453 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13155, #13340 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13244, #13437, #13484 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13163 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13174, #13236, #13408 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13169, #13282, #13291, #13292 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13170 `K <- (Al<=0.1, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13285, #13582 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13233 `K <- (Al<=0.2, Ca<=1, Na<=1.1, Si<=1.4, Type<=4) [RHS<=0.8]` | #13235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13234, #13268, #13281, #13283, #13293, #13475 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13249 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13250 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1, Si<=1.4) [RHS<=0.8]` | #13257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13260 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13286 `K <- (Al<=0.4, Ca<=1, ID<=13, Si<=1.1) [RHS<=0.8]` | #13269, #13429, #13552 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13289 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=13, Type<=0) [RHS<=0.8]` | #13433, #13434, #13485 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13297, #13304, #13417 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13336 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=1.3, Na<=1.4) [RHS<=0.8]` | #13337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13586, #13685, #13900, #13901, #14006, #14007, #14144, #14149, #14198, #14199, #14268 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13587 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13588, #13684, #13902, #13903, #13968, #14086, #14110, #14119, #14126, #14151, #14281 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13816 `K <- (Ba<=0, ID<=2, Si<=1.4, Type<=0) [RHS<=0.7]` | #13589, #13649, #13788, #14049, #14075, #14090, #14123, #14317 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13819 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.5) [RHS<=0.7]` | #13590, #13597, #13599, #13693, #13715, #13833, #13990, #14328 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13591 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=13, Si<=0.4) [RHS<=0.7]` | #13896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13592, #13594, #13595, #13636, #13897, #13898, #13921, #13923, #14218, #14221, #14258 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13593, #13882, #13928, #13929, #14011 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13598 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=15, Si<=1.3) [RHS<=0.7]` | #13600, #13924, #14008 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704, #14253 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #13611, #13613, #13615, #13648, #13652, #13653, #13669, #13725, #13825, #13859, #13862, #13917, #13995, #13997, #14080, #14081, #14082, #14084, #14085, #14121, #14122, #14125, #14148, #14200, #14201, #14231, #14260, #14261, #14272, #14319, #14321 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #13919 `K <- (Al<=0.1, Ba<=0, Na<=1.2, Si<=0.2) [RHS<=0.7]` | #13614, #13726, #13802, #13895, #13906, #13908, #14001, #14037, #14046, #14083, #14238 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13724, #13729, #14071, #14252 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13617, #13695, #13730, #13771, #13996 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13728 `K <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.1, Si<=1.4) [RHS<=0.7]` | #13618 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13626 `K <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1.3, Si<=0.3) [RHS<=0.7]` | #13633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13641 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #13692, #13718, #13763, #13851, #14302, #14303 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13651, #13806 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13747, #13854, #13980, #14098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14017 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13658, #13762, #13766, #13958, #13959, #14117 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13659, #13660, #13764, #13765, #13767, #13848, #13954, #13955, #13961, #14052, #14102, #14292, #14293 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13786, #13792, #13797, #13801, #13905, #13949, #13950, #13981, #13984, #13986, #14003, #14004, #14040, #14158, #14229, #14234, #14237 | condizione ridondante × 18 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13733, #13887, #13893 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13855, #13975 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13681 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.4) [RHS<=0.7]` | #13682, #13755, #14279 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13782, #14153 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13691 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13876 `K <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13694, #13696, #13731, #13823, #13826, #14059, #14145, #14226, #14304 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13932, #14275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13933, #14022 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13727 `K <- (Al<=0.2, Ba<=1, Ca<=1, Na<=1.2, Si<=1.1) [RHS<=0.7]` | #13770, #13772 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13754 `K <- (Al<=1.4, Ba<=0, ID<=1) [RHS<=0.7]` | #13739, #13740, #13973, #13976, #14185, #14257 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13781, #13817, #14076, #14089, #14124 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13748, #13953, #13979, #14187 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13749, #13753, #13978, #14188, #14192, #14193 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13752 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=1.1, Type<=4) [RHS<=0.7]` | #14209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13783 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=1.5, Na<=0.9) [RHS<=0.7]` | #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13830, #13877 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #14164 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13925, #13930, #14009, #14283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #14269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13939 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=1.5) [RHS<=0.7]` | #14112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13951 `K <- (Ba<=0, ID<=4, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=0.7]` | #13945, #14005, #14230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14023 `K <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13960, #14118, #14276 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #14019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14055 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14054 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Si<=0.6) [RHS<=0.7]` | #14146 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14069 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #14113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14087, #14088 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14208 `K <- (Al<=0.2, Ba<=0, Ca<=2, Mg<=1.5, Na<=1.1) [RHS<=0.7]` | #14210 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14259 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=6, Si<=1.5) [RHS<=0.7]` | #14297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14263 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, Si<=1, Type<=2) [RHS<=0.7]` | #14264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15381, #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14332 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #15111 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14425, #15244, #15272 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14341, #14501, #14623, #14625, #14672, #14678, #14726, #14796, #14860, #14884, #14976, #14987, #15041, #15156, #15331, #15343, #15373 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14346, #14347, #14509, #14510, #14511, #14512, #14515, #14516, #14517, #14600, #14743, #14755, #14758, #14759, #14760, #14767, #14769, #14992, #14993, #14994, #15056, #15209, #15210, #15211, #15212, #15213, #15300, #15301, #15302, #15303, #15304, #15310, #15325, #15326 | condizione ridondante × 33; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14352, #14356, #14645, #14679, #14832, #15001 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #14354, #14355, #14453, #14655, #14659, #15124, #15311, #15341 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14646, #14695, #15122, #15123 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14412, #14460, #14711, #15082, #15287 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #15180, #15206, #15386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14426, #14427, #14429, #14638, #14675, #14761, #14763, #14764, #14765, #14766, #14995, #15245, #15246, #15249, #15291, #15293, #15294 | condizione ridondante × 10; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14436, #14575, #14576, #14671, #14682, #15280 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14434, #14676 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14437, #14703, #15023 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447, #14888, #15081, #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14613 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #14449, #14680, #14834, #14876, #14877, #15139, #15370 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14468, #14469, #14478, #14594, #14601, #14602, #15008, #15028, #15160 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14472, #14740, #15024 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14497 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #14505, #14596, #14597, #14847, #14848 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14513, #14810, #15305, #15306, #15307 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14727, #14873, #14906, #15006, #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14508, #14514, #14768, #14808, #15007, #15221, #15296, #15297, #15308 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14556 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14574 `K <- (Al<=0.5, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14577 `K <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14608, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14590 `K <- (Ba<=0, Ca<=2, ID<=3, Na<=0.8) [RHS<=0.6]` | #14591, #15105, #15161, #15167, #15365, #15378, #15385 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813, #15030, #15108 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15267 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #14609, #14918, #15175 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14660 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15104 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #14624, #14629, #14643, #14777, #15057, #15255, #15260, #15276 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14633 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14701, #15076, #15339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14640, #14642, #14996, #14997, #14998, #15292 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14667 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14641 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15372 `K <- (Ba<=1, ID<=3, Na<=0.2, Si<=1.4) [RHS<=0.6]` | #14704 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14707, #14812, #14842 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14757 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14991, #15295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14762 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15298 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #15309 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #15259, #15278 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15248, #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15274 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15227 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #15232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15489, #15647, #15663 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15394, #15396, #15442, #15522, #15528, #15591, #15599, #15600, #15637, #15654, #15656 | condizione ridondante × 11 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15490, #15491, #15510, #15638, #15657 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15393, #15503, #15530 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15581 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0) [RHS<=0.5]` | #15403, #15467, #15578 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15488, #15520, #15537, #15538, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15416 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15448, #15462, #15570 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15428, #15429, #15545 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15443 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #15441, #15497, #15621 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15465 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15526 `K <- (Al<=0.1, Ca<=1, ID<=8, Na<=0.2, Si<=1.5) [RHS<=0.5]` | #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15675, #15722, #15723, #15770, #15824 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15848 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #15681, #15789, #15791 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15685 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15686 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #15760 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15739 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.7) [RHS<=0.4]` | #15697, #15836, #15837, #15839, #15853 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15947 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #15897 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #15932 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #16051 `K <- (Al<=0.3, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #16058, #16060, #16096, #16113, #16119, #16122, #16252 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #16074 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0) [RHS<=0.2]` | #16059, #16097, #16116, #16134, #16177, #16200, #16208, #16216, #16230, #16246, #16254 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16123 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #16075 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #16319 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16483 `Ca <- (Ba<=15) [RHS<=11]` | #16479, #16481, #16482, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16490 `Ca <- (Type<=4) [RHS<=10]` | #16488, #16489 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16492, #16493, #16494, #16502, #16503, #16504, #16505, #16507 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16497, #16498, #16499, #16501 | sbilanciata × 4 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16510, #16514, #16515, #16516, #16519, #16520, #16521, #16524, #16527, #16528, #16530, #16531, #16532, #16533 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16513, #16525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16540 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #16594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16544, #16548, #16554, #16573, #16584, #16586, #16600, #16601, #16608, #16614, #16628 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16579, #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #16577 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16551, #16557, #16574 | sbilanciata × 4 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16572, #16578, #16603, #16612 | condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16558 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Na<=0.7) [RHS<=7]` | #16559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16561, #16602 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16564 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #16596, #16598 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16565, #16587, #16617, #16625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16674, #16754, #16808 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16686 `Ca <- (K<=0, Si<=1.1, Type<=4) [RHS<=6]` | #16636, #16669, #16765 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16684, #16766, #16793 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16640, #16767, #16800 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16678 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16716, #16720, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16672, #16677, #16693, #16709, #16711, #16712, #16729, #16731, #16784, #16786 | condizione ridondante × 10 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16653, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16780, #16782, #16788 | condizione ridondante × 14 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16655 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #16680, #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16656, #16723, #16739 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16657, #16661, #16741 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664, #16777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16719, #16736, #16742, #16763 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16662 `Ca <- (Al<=0.8, K<=1.3, Na<=0.5, Si<=1.5) [RHS<=6]` | #16737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16663, #16764 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16750 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16794 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16675 `Ca <- (Ba<=0, K<=1.5, Na<=1, Si<=0.8) [RHS<=6]` | #16735, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16676, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16776 `Ca <- (K<=1.2, Na<=0.6, Si<=1) [RHS<=6]` | #16694, #16714, #16761, #16770 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16817 `Ca <- (Al<=0.4, ID<=4, Na<=1.5) [RHS<=5]` | #16960, #17115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16825, #16863, #17045, #17147 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16827, #17006, #17020, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #17148 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #16830, #16853, #16917, #16932, #16992, #17019, #17076, #17079, #17137 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16871, #16872, #16883, #16884, #16907, #16908, #16910, #16911, #16926, #16955, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17075, #17094, #17098, #17107, #17175, #17197, #17198, #17199 | condizione ridondante × 30 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16840 `Ca <- (Mg<=0, Na<=0.3) [RHS<=5]` | #17067, #17158 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16901, #16905, #17092, #17143, #17160, #17165, #17168 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16870, #16886, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997, #17125 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16847 `Ca <- (Al<=0.2, Ba<=0, Si<=0) [RHS<=5]` | #16866, #17003, #17085, #17174 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16848, #16973 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16856, #16874, #16974, #17131, #17178 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16850, #16975 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #16851, #16852, #16877, #16976, #16977, #16981, #17132 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #16985, #17118, #17127, #17189, #17193 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17155 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=5]` | #16869, #16925, #17109 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17089, #17187 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17129, #17172 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16970 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #16967, #16971, #17052 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17071, #17171, #17173 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #17156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17135 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #16914, #17026 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17136 `Ca <- (Al<=0.3, Ba<=0, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17018 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16921 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.2, Type<=1) [RHS<=5]` | #16923, #17031, #17141 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17101 `Ca <- (ID<=10, K<=1.5, Mg<=0.7) [RHS<=5]` | #16927, #16958, #17099, #17103 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16929, #16993, #17033, #17142 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16994, #17078 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17037, #17038 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16933 `Ca <- (K<=0.4, Na<=1.5, Si<=0) [RHS<=5]` | #17004, #17007, #17065 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17023, #17032 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16936, #16995, #17080 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16940 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #16938, #16941, #17036 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16946 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17144 `Ca <- (Al<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17146, #17163, #17169, #17176 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055, #17117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17086 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #16988, #17011, #17191 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #17044, #17134 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17030 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17120 `Ca <- (K<=0.2, Mg<=1.5, Type<=3) [RHS<=5]` | #17035, #17039 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17040 `Ca <- (Al<=0.3, K<=0, Na<=1.5, Si<=1.5) [RHS<=5]` | #17043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #17051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17201 `Ca <- (Al<=0.1, ID<=11, Na<=0.1) [RHS<=4]` | #17242 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17206 `Ca <- (Al<=1.2, Ba<=2, Mg<=1.5, Na<=0) [RHS<=4]` | #17220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17285, #17334, #17363, #17370, #17429, #17533, #17610 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476, #17592, #17596 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17365, #17431, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17213 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #17514, #17597 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17621 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17332, #17512, #17557, #17560, #17614, #17618, #17650 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17217 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17254, #17417, #17422, #17471, #17548 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17439 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.9) [RHS<=4]` | #17223 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17585 `Ca <- (ID<=15, K<=0.4, Na<=1, Si<=0.3) [RHS<=4]` | #17226, #17237, #17269, #17270, #17272, #17584, #17590, #17657 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17228 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17626 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=1) [RHS<=4]` | #17230, #17259, #17317, #17394, #17520 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236, #17262, #17263, #17265, #17266, #17267, #17268, #17583 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17238, #17369, #17371, #17478, #17480, #17486, #17534 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17240 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17239, #17397, #17398, #17399, #17400 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17403, #17408, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17246, #17278, #17321, #17326, #17335, #17338, #17342, #17360, #17443, #17444, #17445, #17447, #17451, #17461, #17464, #17467, #17468, #17469, #17510, #17530, #17531, #17543, #17544, #17555, #17556, #17561, #17637, #17638, #17666, #17669, #17672 | condizione ridondante × 20; sbilanciata × 11 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17250, #17456, #17466, #17532 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17362, #17450, #17459, #17501, #17529, #17564, #17671 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17563, #17654 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17562 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17255, #17416, #17653 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17472 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17565 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17448, #17457, #17460, #17558, #17617, #17619, #17649, #17667 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17356, #17475, #17591, #17648, #17651 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17352 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #17286, #17299, #17484, #17485 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17302, #17392, #17492 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17354, #17355, #17493 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17487 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17427, #17602, #17620 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17611 `Ca <- (Al<=1.2, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17325, #17330, #17337, #17358, #17446, #17545, #17598, #17615, #17636, #17668 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17357, #17449, #17458, #17527, #17528, #17652 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17341, #17361, #17380, #17382, #17462, #17553, #17605, #17641, #17642, #17646, #17655, #17670 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613, #17674 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17499 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17379, #17385, #17546 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17603, #17644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17395 `Ca <- (Al<=0.1, ID<=9, Na<=1.3, Si<=1, Type<=0) [RHS<=4]` | #17396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17401 `Ca <- (Al<=0.6, ID<=12, Na<=1.5, Si<=0.3, Type<=0) [RHS<=4]` | #17402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17541, #17542, #17665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17664 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #17411, #17663 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17414 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=4]` | #17415, #17622, #17623, #17639 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17421 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=4]` | #17425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17470 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17996, #18634 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17681 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.5, Type<=0) [RHS<=3]` | #19069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17965 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #17683, #18581, #18930 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17975 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17684, #18293, #18298, #18304, #18307, #18308, #18473, #18508, #18585, #18696, #18700, #18708, #18711, #18712, #18718 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18492 `Ca <- (ID<=13, K<=0.9, Mg<=1, Na<=1.3) [RHS<=3]` | #17685, #17686, #17986, #17990, #17992, #18286, #18292, #18299, #18300, #18301, #18302, #18303, #18493, #18495, #18496, #18503, #18504, #18512, #18588, #18591, #18592, #18705, #18706, #18707, #18715, #18716, #18760, #18762, #18763, #18764 | condizione ridondante × 21; sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18753 `Ca <- (ID<=1, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17687, #17963, #18480, #18490 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18773 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #18213, #18241, #18316, #18329, #18336, #18938, #18939, #18942, #18948, #19042, #19116 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18269, #18353, #18415, #18730, #18943, #18996, #19086 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #19136 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17697, #17703, #17721, #18216, #18276, #18344, #18410, #18546, #18780 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17698, #17955, #18271, #18272, #18739, #18740, #18750, #18775, #18777, #18778, #18944, #18945, #18994, #19053, #19054 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #17699 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #18210, #18793 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17700 `Ca <- (Al<=1.4, Ba<=2, Mg<=0.3, Na<=0) [RHS<=3]` | #18270, #18738, #18776, #19052 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17701, #18209, #18790 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #18349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17705, #18755 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17706, #17769, #17770, #17771, #17776, #17777, #18309 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17707, #17773, #17774, #17775, #17994, #18957 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18863 `Ca <- (Al<=1.2, ID<=13, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #17712, #17713, #17959, #18650, #18859, #18861, #19104 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17913, #18138, #18150, #18166, #18180, #18222, #18249, #18252, #18255, #18595, #18808, #18973, #18982, #18993, #19074, #19091 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #18976, #18980, #18990, #18991 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #17794, #18173, #18983, #18989 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18229 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #17723, #17993, #18659 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #17725 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #18162, #18727 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17729, #18157, #18159, #18283, #18890, #19097 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18665 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.7) [RHS<=3]` | #17730, #17740, #17741 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #17731, #17732, #17838, #17839 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17840 `Ca <- (Al<=0.4, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=3]` | #17733, #18285 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #17852, #17854, #17855, #17856, #18155, #18284, #18311, #18670, #18728, #18871, #18881, #19098 | condizione ridondante × 16 |
| RHS=Ca, soglia 3 | #18482 `Ca <- (ID<=14, K<=0.5, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17857, #17858, #17859, #18265, #18664, #18667, #18672, #18721, #18722, #18872, #18886, #19007, #19022, #19030, #19031, #19099, #19107 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #17849, #17850, #17851, #17853, #19100 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #17738, #18374, #18671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18006, #18371, #18372, #18385, #18386, #18387, #18388, #18389 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364, #18382 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17753 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #18373, #18383, #18384 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18889 `Ca <- (ID<=3, K<=1.5, Na<=0.7, Si<=0.3) [RHS<=3]` | #17756, #19102 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19033 `Ca <- (Ba<=1, ID<=7, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=3]` | #17757 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17901, #18243 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17768, #17880, #17908, #17909, #18598 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17893, #17895, #18360 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #18586, #18709 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18239 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18242 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17782, #18012, #18029, #18078, #19123 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18515 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #17783 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17784, #17789, #19124 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18521 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #17787 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18977 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1, Type<=1) [RHS<=3]` | #17788, #18514, #18687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17791 `Ca <- (Ba<=0, ID<=4, Si<=0.2) [RHS<=3]` | #18262, #18479 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #18263, #18488 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17795 `Ca <- (Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7, Type<=2) [RHS<=3]` | #17958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #17796, #17834, #17939, #18032, #18045, #18089, #18430, #18431, #18621, #18623, #18625, #18627, #18678, #18683, #18693 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18803 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #17797, #17798, #17806, #17811, #17923, #17930, #17938, #18040, #18044, #18048, #18064, #18085, #18183, #18187, #18437, #18527, #18551, #18552, #18554, #18804, #18805, #18893, #18895, #18919, #19039 | condizione ridondante × 22; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17929, #18031, #18113, #18114, #18819 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17802, #17824, #17952, #18062, #18549, #18557, #18566 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18192 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #17803, #18194, #18900, #18961 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17804, #17810, #17940, #18030, #18109, #18126, #18409, #18436, #18828, #18928 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #18517, #18814 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17807, #17833, #18147, #18151, #18172, #18181, #18441, #18682, #19034 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #18555, #18831 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18836 `Ca <- (K<=1, Mg<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #17813, #17815, #18139, #18146, #18178, #18179, #18253, #18833 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18248, #18404, #18440, #18463, #18464, #18519, #18830, #19035 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17816, #18137, #18250 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18556, #18820, #18924 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18130 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5, Type<=4) [RHS<=3]` | #17821, #18052 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17822, #18057, #18124, #18125, #18920 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18412 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #17823 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18142 `Ca <- (K<=0.6, Mg<=1.5, Na<=1, Si<=1.3, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #18103, #18104, #18127, #18135, #18136, #18185, #18907 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #17827, #17828, #18039, #18043, #18102, #18802 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18424, #18425, #18432 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #19021 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #18165, #18892 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17842, #17844, #17860 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18884 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19015 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=0.7) [RHS<=3]` | #17846, #17847, #18396, #19019 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18219 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #17861, #17903, #18236, #18619 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889, #18654 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17866 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.9, Type<=0) [RHS<=3]` | #17898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18608 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17874 `Ca <- (Al<=0.4, K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17879, #17888, #18611 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17884 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18223 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17910 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #17891, #18609, #18610, #18615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17897 `Ca <- (Al<=0.6, K<=0.2, Na<=0.8, Si<=1.5, Type<=0) [RHS<=3]` | #18107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18975 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #17900, #18933 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #18257, #18688, #18981, #19081 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17947 `Ca <- (Ba<=0, K<=0.9, Mg<=1.5, Na<=1, Si<=1.4) [RHS<=3]` | #17919, #17924, #17945, #17946, #17956, #18083, #18087, #18091, #18092, #18093, #18429, #18541 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18842 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18105, #18106, #18131, #18152, #18169, #18809, #19119, #19127 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #17922, #18038, #18129, #18175, #18733, #19126 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17925, #17951, #18116, #18140, #18444 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #17928, #18111, #18524, #18525, #18526, #18528, #18529, #18530, #18536, #18539, #18540, #18542, #18544, #18548, #18817, #18918 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17932, #17942, #17943, #18547, #18559, #18560 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17935, #17936, #18143 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18053, #18054, #18055, #18063, #18094, #18153, #18840 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17941, #18046, #18118, #18182, #18435, #18553, #18689, #18829, #18917, #19132 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18128 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=4) [RHS<=3]` | #17944, #18047 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18068 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18406 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17957, #18408, #18417, #18567, #18816, #18818 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18854, #18885 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18467 `Ca <- (ID<=5, Mg<=1.5, Na<=0.4, Si<=1.4) [RHS<=3]` | #17964, #17969, #18468, #18498 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17985 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17966, #18632, #19070 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18471 `Ca <- (ID<=7, Mg<=1.5, Na<=0.3, Si<=1.3) [RHS<=3]` | #17971, #17973, #18305, #18470, #18584 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #17982, #18500 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17974, #18291, #18703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17984 `Ca <- (Al<=1.2, ID<=15, Mg<=0.3, Na<=1) [RHS<=3]` | #17980, #17981, #18506, #18511, #18713 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17983 `Ca <- (Al<=1.2, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=3]` | #18587 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18491, #18502, #18589, #18701, #18702, #18704 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #17988, #18509, #18510, #18590, #18717 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17995, #19032, #19112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18376 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #18377, #18378, #18381 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #18380 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18456, #18866 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18011, #18203, #18908, #18964, #18966, #19047 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18331 `Ca <- (Al<=0.3, K<=1.1, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18014, #18774 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18071 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=1) [RHS<=3]` | #18018, #18097, #18101, #18896, #18898 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18019 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18041, #18686, #18897 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18767 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.7, Type<=2) [RHS<=3]` | #18021, #18195, #18901 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18027 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18022, #18626, #18694, #18902, #18913 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18196, #18768, #18905 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18024, #18191, #18199, #18204, #18206, #18322, #18354, #18765, #18771, #18772, #18799, #18800, #18906, #18958, #18963, #18965, #18967, #18968, #19045, #19048, #19062 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #18026, #18049, #18090, #18108, #18457, #18684, #18910, #19037 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18244 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #18028, #19122 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18033, #18947, #18949, #19094 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18914, #19129 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18035 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #18681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18751 `Ca <- (K<=0.2, Mg<=1.5, Na<=1, Type<=2) [RHS<=3]` | #18050, #18051, #18065, #18133, #18769, #18788, #18841 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18846 `Ca <- (K<=0.8, Mg<=0.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #18058 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18690 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.5, Si<=0.5, Type<=3) [RHS<=3]` | #18059, #19130 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18563, #18565 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19131 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=3]` | #18074, #19128 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18075, #18685, #19115 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18076 `Ca <- (Al<=1.4, K<=1.2, Mg<=0, Na<=0.7, Si<=1.5) [RHS<=3]` | #18531, #18801, #19066 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18077 `Ca <- (Al<=0.8, Mg<=1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #18184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18992 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.4, Type<=3) [RHS<=3]` | #18079, #18121, #18122, #18558, #18845 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081, #18952 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18543 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.5, Na<=1.5, Si<=1.1) [RHS<=3]` | #18084, #18086, #18098 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18088 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=1.5, Na<=1.5, Si<=1.1) [RHS<=3]` | #18620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #18095, #18894, #18899, #18911 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #19120 `Ca <- (Al<=0.5, K<=0.5, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=3]` | #18096, #18622 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #18112, #18433, #18460, #18921, #18926 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18160 `Ca <- (ID<=15, K<=0.2, Na<=0.8, Si<=1, Type<=1) [RHS<=3]` | #18281 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18161 `Ca <- (ID<=15, K<=1.5, Na<=0.2, Si<=0.5, Type<=1) [RHS<=3]` | #18163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #18458, #18624, #19121 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18176, #18275, #18351, #18352, #18462, #18744, #19055, #19056, #19057, #19125 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18956 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18328 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=1) [RHS<=3]` | #18190, #18200, #18201, #18207, #18792, #19046, #19064 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18784 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18198 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18197, #18791 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18732 `Ca <- (K<=1.5, Mg<=0, Na<=1.3, Type<=0) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18205, #18315, #19043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18795 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18211, #18212, #18794, #18796 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18214, #18333, #19063 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18215, #18326, #18797, #19044, #19065 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18217 `Ca <- (Al<=0.6, Ba<=1, Mg<=0.3, Na<=1.3, Type<=2) [RHS<=3]` | #18798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #18231, #18422 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18234 `Ca <- (Al<=0, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #18238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18235 `Ca <- (Al<=0.1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=3]` | #18362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18267 `Ca <- (Ba<=0, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18277, #18278, #18340, #18342 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18279, #18747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18862 `Ca <- (Al<=0.8, ID<=15, Mg<=1, Na<=0.7, Type<=0) [RHS<=3]` | #18280 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19068 `Ca <- (Al<=0.9, ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=3]` | #18282, #19067 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18288 `Ca <- (ID<=15, K<=1.5, Mg<=1, Na<=0.2, Si<=1.4) [RHS<=3]` | #18289, #18710 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18297 `Ca <- (ID<=4, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=3]` | #18306, #18929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18310, #18472 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18880 `Ca <- (ID<=12, K<=1.5, Na<=0.8, Si<=0.2) [RHS<=3]` | #18313, #19101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #18779, #19041 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18337 `Ca <- (Al<=0.7, K<=1.5, Mg<=1.5, Na<=0) [RHS<=3]` | #18950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18345, #18745, #18748, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18935 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18532, #18533 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18368 `Ca <- (Al<=0.5, ID<=10, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #18369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18370 `Ca <- (Al<=0.4, ID<=15, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18379 `Ca <- (Al<=0.4, ID<=8, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #19013 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18562 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18915 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #18439, #18925 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #19082 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18855, #18887, #19012 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18888 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18891 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19024 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023, #19026 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #18668 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18516 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #19078, #19093 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18537, #19050 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18643, #18695 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #18617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18613 `Ca <- (K<=0.1, Na<=0.5, Si<=0, Type<=3) [RHS<=3]` | #18835, #18978, #18985, #18998, #19090 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18641, #18642, #18647, #18870 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18638 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #18874, #18878 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #18651, #18652, #18691, #18959, #18960 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #19006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18669 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #19028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18676, #18692, #19114 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #19117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #19004 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18770 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18903, #18904, #18962 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #19110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18860 `Ca <- (Al<=1.1, ID<=15, Mg<=0.3, Na<=1.3, Type<=0) [RHS<=3]` | #18864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18883 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=3]` | #19018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19118 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=3]` | #18922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19072 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=3]` | #19083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19073 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.3, Si<=0.3) [RHS<=3]` | #19079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19087 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.5) [RHS<=3]` | #19088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #20500, #20891, #21055, #21057, #21412 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #20168, #21268, #21398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19419 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.5, Si<=1) [RHS<=2]` | #19146, #19430 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19147 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19709, #19710, #20606, #20953, #20957, #21174 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19151 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19403 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #19154, #19738 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19437 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20818 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=2]` | #19159, #20469, #20791, #21043, #21095 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19161 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19162 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #20793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19163, #19236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19727, #19730, #19732, #21021 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19167 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.3) [RHS<=2]` | #19165, #19168, #19170, #19237, #19241, #19242, #19244, #19246, #19664, #19678, #19681 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19240, #19256, #19680, #19690, #20798, #21003, #21013, #21020 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19171 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19172 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19638, #20815, #21167 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19663, #20816 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19177, #19715, #20471 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #20472, #21370 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19251, #19632, #19634, #20459, #20799, #20800, #21014, #21015, #21016 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19183, #20523, #20528, #20570, #21430 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #20671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524, #20560 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #21131 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19187 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.3) [RHS<=2]` | #20345, #20507, #21134, #21316, #21321, #21325 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #19493, #19514, #20294, #20342, #20561, #20590, #20928 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #20330, #21348, #21444 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19192 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #19544, #20764 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20571 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.1, Si<=1.5) [RHS<=2]` | #19193, #19492, #19515, #19996, #20341, #20352, #20513, #20582, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19200, #19705, #20423 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19201, #19706 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19202, #20447 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19204, #19206, #19704, #19714, #20425 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19216 `Ca <- (ID<=13, K<=1.2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=2]` | #19207, #19215, #19217, #19290, #19317, #20780, #20913, #21165 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20642 `Ca <- (ID<=10, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19208 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19214 `Ca <- (ID<=15, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #19221 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20633 `Ca <- (ID<=1, K<=0.8, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19211, #19284, #19614, #19623, #19655, #19740, #19741, #19742, #20422, #20448, #20547, #20814, #20912, #20993, #21073, #21391, #21418, #21422, #21558, #21560, #21562 | condizione ridondante × 18; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #20640, #20650, #20652, #20807, #20811, #21006, #21028, #21078 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19223, #19692, #20179, #21004, #21035, #21094, #21303, #21308 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19219 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #19218, #19226, #19305, #21160 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19222 `Ca <- (ID<=10, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #19300, #19609 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20456 `Ca <- (Ba<=0, ID<=15, Mg<=0.6, Na<=0.8, Si<=1.4) [RHS<=2]` | #19232, #19259, #19260, #19676, #19677, #19679, #19682, #19689, #19701, #19702, #19703, #20457, #21292, #21293, #21294, #21296, #21299, #21300 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19233, #19276, #19277, #19407, #19408, #20960, #21509 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234, #19669, #19672, #19674, #20468, #21289, #21394 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19235 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19245, #19683, #19687, #21297 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19247 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19670, #19685 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #19686, #19693, #19697, #19698, #20453 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19249, #20810, #21031, #21169 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19255, #19258, #19696, #19700, #21285, #21306 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19257, #19684, #19699, #20454, #20463, #20465, #21295 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20111 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20394, #20443 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271, #19565, #20904, #20906 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272, #19581, #20911 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19273, #19274, #19400, #19401, #19429, #19448, #19568, #19569, #19657, #20824, #20942, #20943, #21408, #21411 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280, #20496, #20786, #21282, #21512 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20391 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #19282, #20821, #20905 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21423 `Ca <- (Ba<=0, ID<=2, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19285, #21559, #21563 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19299 `Ca <- (ID<=13, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19287, #19297, #19302, #19310, #19607 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19613 `Ca <- (Ba<=0, ID<=14, Mg<=0.6, Na<=1.5, Si<=1.4, Type<=0) [RHS<=2]` | #19288, #19289, #19291, #19292, #19293, #19294, #19307, #19308, #19309, #19603, #19604, #19605, #19606, #19610, #19612, #20390 | sbilanciata × 15; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19298 `Ca <- (ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #19296, #19608 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19313 `Ca <- (Al<=0.5, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19301, #19303, #19315, #19319 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19304, #19611, #20429, #21301 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19311 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19312 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21162 `Ca <- (Al<=0.2, ID<=15, Mg<=0.8, Na<=1, Type<=0) [RHS<=2]` | #19314 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21168 `Ca <- (Al<=0.5, ID<=10, Mg<=0.8, Na<=0.7, Type<=0) [RHS<=2]` | #19318 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585, #20499 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19823 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19340, #20009, #20089, #20857 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20375 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.5, Si<=0) [RHS<=2]` | #19341, #19343, #19504, #19584, #19767, #19775, #19877, #19883, #19928, #19931, #19994, #20288, #20831, #20861, #20865, #20875, #20876, #20962, #20969, #20971, #20973, #20984, #21147, #21149, #21258, #21367, #21491, #21552, #21554 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19383, #19387, #20079, #20745, #20860, #20966, #21187, #21536 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19350, #19354, #19796, #19835, #19858, #19924, #19991, #19992, #20716, #21538 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20389 `Ca <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19346, #19349, #19834, #19836, #19862, #19906, #20715, #21555 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20723 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Na<=1.5, Si<=1.4) [RHS<=2]` | #19347, #19351, #19352, #20100, #20708, #20724, #20866, #20871, #20872, #20873, #21243, #21244, #21257 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348, #20963 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20381 `Ca <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=2]` | #19355, #19356, #19357, #19870, #19936, #20320, #20386, #20766, #20978, #21358, #21537, #21556 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19360, #19523, #19829, #19997, #20005, #20186, #20194, #20239, #20553, #20623, #20661, #20665, #20667, #20668, #20678, #20753, #20777, #20852, #21224, #21524, #21557 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19363, #19374, #19375, #20059 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19507 `Ca <- (Ba<=0, K<=0.5, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #19364, #19526, #20026, #20044, #20060, #20738 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19365, #19367, #19459, #19469, #19499, #19500, #19506, #19521, #19522, #20019, #20022, #20023, #20045, #20068, #20069, #20103, #20583, #20681, #20709, #21182, #21194, #21195, #21197, #21198, #21199, #21200, #21203, #21204, #21249 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21196 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.5, Si<=0.5, Type<=2) [RHS<=2]` | #19366 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19557 `Ca <- (Ba<=0, K<=1.5, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #19368, #19369, #19370, #19513, #20704, #20743, #20756 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19371, #20020 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19372, #19491, #20094, #20099, #20591, #20595, #20673, #20677, #21233, #21241 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19373, #20067, #20713, #20742, #21180, #21231 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19378, #19537, #19538, #19556, #19559, #19561, #20084, #20587, #20588, #20592, #21334, #21335 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20196 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.5, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #19379 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19380, #19819, #19820, #20204, #20222, #20223, #20226, #20286, #20689, #20705, #20752 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20224 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19382 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19821 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19384, #19863, #20077 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #20219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19771 `Ca <- (Al<=0.3, K<=0.8, Mg<=1, Na<=1.4, Si<=0.2) [RHS<=2]` | #19386, #20025, #20212, #21191, #21221 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #20091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20092 `Ca <- (Al<=0.7, Ba<=0, K<=0.4, Mg<=0.3, Na<=1.3, Si<=1.4) [RHS<=2]` | #19389, #20586, #21347 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20148 `Ca <- (K<=0.5, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #19390, #20140, #20147, #20149, #20151, #20155, #20156, #20159, #20162, #20243, #20244, #20254, #20263, #20264, #20266, #20278, #20279, #20310, #20311, #20316, #20317, #20318, #20589, #21127, #21225, #21226, #21242 | condizione ridondante × 18; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #19391, #20075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20711 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #19393 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19394, #19525, #19548, #20078, #20085, #20087, #20706, #20707, #20741, #20744, #20757, #21223, #21235 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19527 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19490, #19528, #19529, #19553, #19563, #19847, #19849, #19850, #20295, #20296, #20297, #20298, #20312, #20720, #20722, #20749 | sbilanciata × 11; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19396, #19472, #20163, #20313, #20597, #21066, #21126, #21139, #21255, #21256 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #19397, #21515 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19399, #19413, #19423, #19440, #20941, #20947 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19409, #19410, #19412, #19424, #20950 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19411 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #20944 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174, #20542, #20949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20940 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19438 `Ca <- (Al<=0.8, ID<=3, K<=0.1, Na<=1.5, Si<=0.9) [RHS<=2]` | #20175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19650 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19441, #21390, #21416 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #19651, #19673, #20177, #20637, #20789, #20819, #21265 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19447, #20434 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20120 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #19486, #19941, #19979, #20160 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19450, #20153 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21427 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21355, #21357, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19452, #19475, #19478, #19921, #19960, #19961, #19980, #20118, #20130, #20146, #20150 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19920, #19967, #20121, #20123, #20188 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20143 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #19454, #20122, #20124, #20125, #20145, #20187, #20189, #20190, #20191, #20265, #20314, #20315, #20574, #21253 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #19812, #20184, #20581 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #20733 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #19457, #20108, #20575, #20763, #21201, #21202, #21339, #21340, #21345 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19476 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=2]` | #19461, #19477, #19479, #19977, #20152, #20154, #21251, #21252, #21254 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19462, #19534, #19889, #20334, #20350, #20526, #20701, #20727, #20765, #21222 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19463 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #19510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19551, #19900, #20579, #20755, #21238 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19480, #19554, #19890, #20259, #20726, #21236 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #19481, #20336, #20337, #20593, #21342 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #20047, #20197, #20273, #20737, #20739 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19483 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19516 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0.2, Si<=1.4) [RHS<=2]` | #19495, #19533 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19885, #20209 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19501, #19792, #20230, #21220 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19505 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.4, Si<=1.5) [RHS<=2]` | #19895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19793, #19875, #20299, #20580 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #19517, #20921, #21337, #21338, #21341, #21436, #21440, #21441 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #20035, #20106, #20107, #20585 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19520, #19854, #20207, #20208, #20210, #20558, #20703 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #20070, #20104 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19840 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.3) [RHS<=2]` | #19530, #19841, #19843, #20015, #20056, #20057, #20206 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #20021, #20034, #20105 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19536 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.5, Si<=1.4) [RHS<=2]` | #21113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19773, #19828, #19865, #19866, #19882 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19896, #19898, #19901, #20093, #20270, #20304, #20736, #20740 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #20086, #20271, #20274, #20275, #21234 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19545 `Ca <- (Ba<=1, K<=1.5, Mg<=1.5, Na<=0, Si<=0.8) [RHS<=2]` | #19790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19546 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #20081, #20596 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20385 `Ca <- (Al<=0.8, K<=0, Mg<=1.4, Si<=0.1) [RHS<=2]` | #19549 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19552, #19982, #20576 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #20700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19560 `Ca <- (Ba<=0, K<=0.3, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=2]` | #19905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19562, #20410, #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19588, #21135 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19590, #19768, #19807, #19878, #19884, #19930, #19940, #20128, #20289, #20362, #20840, #20907, #21361, #21489, #21525, #21553 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #20502 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19592 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19602, #21419 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19616, #20369, #20838, #20888 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19617, #20497, #20501, #20634, #20879, #20933, #21281, #21413, #21513 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #20882, #20887, #21005, #21459, #21460, #21466, #21468, #21469 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #20994, #21007, #21081 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20785, #20995 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #20998 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20483, #20790, #21507 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21171 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20796, #21011 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #21039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #20804, #20808, #21029 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #20809, #21030, #21032 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #21040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #20802, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19653, #21420, #21522, #21561 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20474 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.1, Si<=1.4) [RHS<=2]` | #19661, #20991 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20985 `Ca <- (Al<=1.3, ID<=11, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19665, #20997, #20999, #21017, #21074, #21085, #21087, #21179 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19666, #19667, #20781, #21000, #21178, #21286, #21287, #21290, #21309 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668, #19691, #21288 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19688, #20421, #20430, #20461, #21034, #21298 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20424 `Ca <- (ID<=10, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19694, #19695, #20628, #20629, #21304, #21305, #21307 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21379 `Ca <- (Al<=0.2, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19711, #21384 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19716, #19719, #21404 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19717, #19734, #19735 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19722 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19743 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #20494, #20939, #21397 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19745, #20360, #20404, #20405, #20489, #20493, #20541, #20842, #21053, #21270, #21510, #21516 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21517 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19752, #19753, #19755, #19999, #20332, #20333, #20659, #20660, #20662, #20666, #20675, #20676, #21097, #21181 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21478 `Ca <- (Al<=0, Mg<=1.3, Na<=0.6, Si<=1.2) [RHS<=2]` | #19756, #21497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19757, #20695 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20000 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20260, #20702 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #20003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19763, #20503, #20517 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19769 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.4, Na<=1.3, Si<=0.2) [RHS<=2]` | #20200, #21189 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19803 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #19770, #20221, #20236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19772 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19788, #20233, #20234, #21192 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19873 `Ca <- (Al<=0.7, K<=1, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19783, #19874, #20066, #20976 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19779 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19864, #21533, #21549 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19780 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.3, Si<=0.2) [RHS<=2]` | #20012, #20729 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19782, #20377, #21528 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19784, #20024, #20203, #20211, #21206, #21535 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #21207 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19971 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #19794, #20029, #20076, #21211, #21250 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19797 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #20691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20656, #20692, #20758 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #20694, #20697 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19801 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19802, #20657, #20698 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19808 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19809, #20218, #20658 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19810, #19838, #20216, #20303, #21208 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19811 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=0.6, Si<=1.4) [RHS<=2]` | #19891, #20685, #21119 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19813, #19832, #20272 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19923 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=3) [RHS<=2]` | #19814, #20198, #20258 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #19818 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19822 `Ca <- (Al<=1.1, K<=1, Mg<=1.4, Na<=1.2, Si<=0.1) [RHS<=2]` | #20290, #20730, #20734 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #21527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19833, #19964, #20053, #20255 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19837 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=2]` | #20055 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19839 `Ca <- (Al<=0.4, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.5) [RHS<=2]` | #20718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19848 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #20058, #20721, #21246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19852 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.6, Si<=1.3) [RHS<=2]` | #19851, #19853, #19904, #19966, #20306, #21186 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20220, #21188, #21216 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #19861, #20011, #20301, #20859, #20868 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20073 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #19986, #21502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19879 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.6, Na<=0, Si<=1.1) [RHS<=2]` | #19910, #19993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19880 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=2]` | #19981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19881 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.2, Si<=1.4) [RHS<=2]` | #20080, #21237 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20228, #20229 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19893 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19894 `Ca <- (Al<=0.9, K<=1, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=2]` | #19897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20305 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19903 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=2]` | #19927, #20760 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19907, #20826 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21485 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.5) [RHS<=2]` | #19909 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20359 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #19912, #19968, #19969, #19970, #20321 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19922 `Ca <- (Al<=0.5, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955, #20054 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19948 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19946, #20252, #21227 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #20246, #20247, #21185 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19950 `Ca <- (Al<=0.5, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19952, #20248, #20249, #21124 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19959 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Si<=1.2, Type<=0) [RHS<=2]` | #19951, #20251 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19956, #20327, #20917, #21136, #21313 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20256 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19962 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19975 `Ca <- (Al<=0.6, Mg<=1.3, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19974, #20573 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21272 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=2]` | #19989 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20688 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20008 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #20856, #20867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20964 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20010, #20201, #20202, #20205, #20283, #20285, #20287, #20291, #20292, #20293, #20300, #20977, #21534 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20028 `Ca <- (Al<=0.6, Ba<=0, K<=1.5, Mg<=0.5, Na<=1.3, Si<=1.4) [RHS<=2]` | #20033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20975 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #20031 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21210 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #20036, #20584, #21209, #21240 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20049 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.3, Si<=1.4) [RHS<=2]` | #20095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20050 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=2]` | #20072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #20051, #20096, #20101, #20102, #21432 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20725 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #20052, #21184 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20062 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.2, Si<=1.5) [RHS<=2]` | #20088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20064 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=1.5, Na<=0.9, Si<=0.4) [RHS<=2]` | #20874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20082 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.7, Na<=1.5, Si<=1) [RHS<=2]` | #20083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20110, #20114, #20116, #20395, #20396, #20602, #20779, #21505 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20323, #20324, #20621, #20625, #20626, #20851, #21356, #21366, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20134, #20137, #20193 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20282 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20138 `Ca <- (K<=0.8, Mg<=0.4, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20309, #20594 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20139 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #21129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20141 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20319, #21116 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21130 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=2]` | #20161, #21110 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20164, #20165, #20167, #20169, #21274 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20172, #20530, #20543, #21421, #21520 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20173 `Ca <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #20609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20215 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20217 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=4) [RHS<=2]` | #20578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=2]` | #20225, #20235 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21107 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20237 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20728 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3, Si<=1.4) [RHS<=2]` | #20238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20240 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20245, #20277 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20253 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20257 `Ca <- (Al<=0.2, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #20308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21101 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #20262 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20267 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=5) [RHS<=2]` | #21230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20269 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20280 `Ca <- (Al<=0.6, K<=0.1, Mg<=1.5, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #20281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21530 `Ca <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #20302, #21540 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #20326, #21455 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20328, #21099, #21120, #21121, #21140 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21443 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #20329, #20331, #21350, #21438 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #20338, #21122, #21138 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21070, #21123, #21137 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20340, #20514, #21318, #21448 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21132, #21449 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20347, #20670, #21319, #21456, #21486 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20617 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0) [RHS<=2]` | #20356, #20357, #21490 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20370 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #20384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #21529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20378, #20965 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #21457, #21475 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20408, #21115, #21433, #21434, #21435 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20413 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21442, #21445, #21447 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20418 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.3) [RHS<=2]` | #20420, #20426, #20433 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #20427, #21027 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #20436, #20437, #20607 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20438 `Ca <- (Al<=1.1, ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=2]` | #20608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20817 `Ca <- (Al<=1.1, Ba<=0, ID<=13, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20462, #20475, #21041, #21096 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21050 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #20485, #20495, #20537 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20487 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #20534, #20538 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21349, #21452 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20508 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0) [RHS<=2]` | #21322, #21493 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20510, #20924, #20926, #21102, #21103, #21106, #21125 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21104, #21105 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20754 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #20532 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #21146, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #20762 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #21496 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #21499 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20638, #20805 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20641, #21088 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649, #20806, #21091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20674, #21217, #21218, #21219 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20684 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #21213 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #20759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #21346 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #21190 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20992 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20788, #20795, #21009, #21010, #21075, #21076, #21084 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #20797, #21012, #21025, #21082, #21093 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20803 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21044 `Ca <- (Al<=1, ID<=15, K<=1.1, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20812, #21024, #21045, #21089, #21090, #21302 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21092 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20813, #21033 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20848, #20849, #20850 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20862, #20864, #20870, #20979, #20983 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20897 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #20898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20925, #21332, #21336 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20945 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #20946, #20955, #20956 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20951 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #21462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21018 `Ca <- (Al<=0.2, ID<=10, K<=0.4, Mg<=1.5, Na<=1) [RHS<=2]` | #21022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21128 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21324 `Ca <- (Al<=0, Mg<=1, Na<=1.5, Type<=0) [RHS<=2]` | #21111, #21365 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21312 `Ca <- (Al<=0, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #21117 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21170 `Ca <- (Al<=0.5, ID<=12, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=2]` | #21163, #21164 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21193 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.9, Na<=1.5, Si<=0.3, Type<=3) [RHS<=2]` | #21205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21266 `Ca <- (ID<=2, K<=0.3, Na<=1.4, Si<=0.2) [RHS<=2]` | #21396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #21343, #21344, #21437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21548 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21364 `Ca <- (Al<=0.1, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=2]` | #21544 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21386 `Ca <- (Al<=0.1, ID<=13, Mg<=0.8, Si<=1.5) [RHS<=2]` | #21388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23633, #23760 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #22130, #22146 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21741, #22131 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21580, #21764, #21768, #22213, #22274 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21584, #21708, #21746, #22133, #22242 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #22187, #22986 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21721, #22223 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21592, #21593 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21628, #21629, #22160, #22255, #22317, #22331, #23678 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21939, #22132, #22254 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #21591, #21616, #22991, #23059 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #21602, #21623 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22072, #22074, #22184, #22996 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21611, #21744, #21799, #22104, #22987, #23042, #23065, #23068, #23075, #23129, #23178, #23185, #23281, #23462, #23582, #23585, #23800 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #21749, #21752, #22190, #22985, #23077 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #23015, #23049, #23086 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #22194, #23050, #23060, #23061 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21618 `Ca <- (Al<=0.6, ID<=11, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #21769, #22174, #22180, #22215, #23599 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21624, #21625, #21626, #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22243, #23012, #23052, #23055 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22969, #22975, #22990, #23031, #23092 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21627 `Ca <- (Al<=0.2, ID<=8, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #21720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21631, #21670, #21916, #21945, #22267, #23271, #23433, #23697, #23706 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21639, #21668, #21791, #21944, #21946, #22308, #22330, #22364, #23038, #23374, #23375, #23711, #23719, #23721, #23722, #23728 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21652, #21683, #21686, #21712, #23493, #23495 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666, #23494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #21654, #21660, #21675, #21685, #22246, #22273, #22276, #22279, #22292, #22309 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #21655 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21657, #22269, #22271 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21656 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.5) [RHS<=1]` | #21673, #22304, #22333, #22336 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21661 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.5) [RHS<=1]` | #23496 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #21664, #21715, #21766, #22142, #22277, #22278, #22280 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21665 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22281, #22300 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #22324, #22325 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23723 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #21679, #21966, #21968, #22112, #22341, #23026, #23089, #23382, #23694, #23730, #23876 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #21762, #21765, #22210, #22312, #23014, #23084, #23691, #23877, #23878 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #21681 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #22301, #22326 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21689, #21692, #22110, #22284, #22366, #22367, #22368, #23273, #23286, #23356, #23428, #23443, #23463, #23465, #23688, #23693, #23879, #23880, #23881 | condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #21704, #21809, #22244, #23418, #23425, #23513, #23514, #23660, #23671 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21814, #21815, #21822, #21830, #21831, #21834, #21835, #21844, #22063, #22093, #22957, #23161, #23162, #23163 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #21701, #21827, #22089 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #21738, #22983, #23024, #23025, #23082, #23176, #23177 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23051, #23181 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21703, #23359 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21706, #23447, #23574, #23713 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #22726, #22778, #22932, #22961, #22962, #22963, #22966, #23148, #23149, #23268, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23067 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186, #23057 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719, #22250 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21722, #21724, #21725, #21726, #21728, #21781, #23646, #23647, #23677 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21729 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=1]` | #21730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21736, #22773, #22999 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21737, #21759, #22205, #23011, #23183, #23435 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #22163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22208 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #21740, #22212 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21742, #21771, #22178, #22196, #22222 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21753, #21755, #21756, #22183, #22195, #22197, #22200, #23005, #23078, #23081 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23093 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=1]` | #21745 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21747 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #22175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750, #22188, #22994, #23598 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23027 `Ca <- (ID<=6, K<=1.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754, #23079 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21760 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21763 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=1]` | #21761, #21770, #22207, #22211 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22228, #23154, #23669 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #21779, #22153, #22229 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21774 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23441 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #21777, #22235, #23432, #23434 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23006 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #21778, #22198 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21780, #22226, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #21786, #22716, #23625, #23627, #23746 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21794, #21965, #23064, #23134, #23581, #23803 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800, #21801 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #21802, #22115, #22293, #22972 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21803 `Ca <- (ID<=10, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #21820, #21848, #22077 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21805 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22064, #22078, #22081, #23685 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21806 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22079, #23686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #22080, #22216, #23152, #23687 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21810 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21813, #21818, #22082, #22083, #22091 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #21819 `Ca <- (ID<=9, K<=1.3, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165, #22219, #22221, #23020, #23611, #23614 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21823 `Ca <- (ID<=15, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #23675 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21824 `Ca <- (ID<=7, K<=0.4, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #22087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21829, #22084, #22088, #22958, #23164 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21839 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=0.3, Si<=0.5, Type<=0) [RHS<=1]` | #21843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21845 `Ca <- (Al<=0.7, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22068, #22955 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22980 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #21846, #22075, #23063 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #21847, #22751, #22981 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21850 `Ca <- (Al<=0.7, ID<=9, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #23597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #21872, #22030, #22470, #22499, #22677, #22705, #23236 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22950 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #21870, #21875, #21898, #22392, #22394, #22396, #22397, #22410, #22430, #22432, #22440, #22465, #22502, #22513, #22521, #22523, #22525, #22539, #22572, #22588, #22604, #22951, #23316, #23348, #23402, #23477, #23480, #23636, #23777, #23810, #23838, #23859, #23866 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22425, #22600, #22602, #22722 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21877, #21878, #21902, #22551, #22552, #23321, #23322, #23323, #23618, #23619 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21895, #23209, #23631, #23754 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21881, #21883, #21894, #21900, #22441, #22442, #22443, #22444, #22457, #22458, #22459, #22528, #22545, #22714, #22780, #22822, #22823, #22824, #22833, #22944, #22945, #23256, #23343, #23396, #23766, #23822 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #21882, #23344 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22610, #23214, #23319, #23540 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21886 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #21897, #22605, #22635, #23199, #23339, #23536 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21889 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21891 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #21892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22456 `Ca <- (Al<=0.3, K<=1, Mg<=0.7, Na<=1.4, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22474, #22706, #22850, #22889, #23861 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21918, #21921, #21959, #21960, #22256, #23278, #23279 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21920 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22143, #23036 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21956, #23114, #23132, #23133, #23142, #23388, #23578, #23802, #23805 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23385 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #21967, #23731 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #21969, #21970, #21971, #21972, #22004, #22487, #22489, #22505, #22536, #22853, #22854, #23315, #23813, #23871 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #23213, #23539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23553 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.6, Type<=2) [RHS<=1]` | #21974, #22711 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21975, #22645, #22679 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22642, #22678 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #21979, #22002, #22625, #22650, #22691 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21983 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.5, Na<=0.7, Si<=0.8, Type<=1) [RHS<=1]` | #21996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #22689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #21986, #22611, #22664 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21997 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.7, Na<=1.5, Si<=1.1, Type<=1) [RHS<=1]` | #22001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23523 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.5, Si<=1.5, Type<=4) [RHS<=1]` | #21998 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999, #23632 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #22000 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #22003, #22421, #22423, #22617, #22618, #22789, #22791 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22540 `Ca <- (Al<=0.2, K<=1, Mg<=0.7, Na<=1, Si<=0.2) [RHS<=1]` | #22006, #22779, #22886, #22904, #23198, #23541 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #22720, #23549 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22550, #22581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22013, #22015, #22752, #22856, #23554 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22734, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23478 `Ca <- (K<=0, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22023, #23147 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #22700 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22026 `Ca <- (Ba<=0, K<=0.3, Mg<=1.4, Na<=0, Si<=0.6) [RHS<=1]` | #22412, #22632, #22662, #23630 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22029 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #23241, #23751 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22066 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23487 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23187, #23285 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #23170, #23280, #23282, #23283, #23445, #23446, #23458 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22113 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22369, #22370, #23696, #23882 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22116 `Ca <- (ID<=5, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22295, #22320 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22360, #22362, #22363, #23371, #23372, #23373, #23692, #23873 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22123 `Ca <- (ID<=5, K<=1.3, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23695 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22125, #23875 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22128 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #22294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22144, #22237, #22239 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148, #22251, #22252, #22253 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22152 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Mg<=1.4, Na<=1.1, Si<=0.2) [RHS<=1]` | #23594, #23649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22155 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #22154, #22157, #22158 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22166 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #23655 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22168 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23664 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22217 `Ca <- (Al<=1, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #22169, #22170, #23657, #23662 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #22176, #22227, #23596, #23606 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22214 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #22177, #22209 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #22182 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23004 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22191 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23007 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #22199, #23607 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22220 `Ca <- (Al<=1.5, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23650, #23673 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23155, #23670 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23615 `Ca <- (Ba<=0, ID<=15, K<=0.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #22225, #23595, #23672 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23030 `Ca <- (ID<=10, K<=0.4, Mg<=0.4, Na<=0.2, Si<=0.4) [RHS<=1]` | #22238 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247, #23609 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #22248, #22310, #22365 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #22272, #22337 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22302, #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22303 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23001, #23505, #23608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22348 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22349 `Ca <- (Al<=0.1, ID<=11, K<=1.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #22350, #23366 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22354 `Ca <- (Al<=0.1, ID<=13, K<=1.3, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #22355, #22357, #23367, #23368, #23370 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22361 `Ca <- (Al<=1, ID<=15, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #23376, #23874 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461, #23194 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22374 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=1]` | #22544, #22546, #22547, #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22375, #23816 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383, #22599, #22696 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #22596 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22382, #22391, #22770, #22894, #23825 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #23733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22385 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #22389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22386 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22388 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.6, Na<=0, Si<=0.6) [RHS<=1]` | #23744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22409, #22437, #22438, #22512, #22887, #23562, #23565 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416, #22575 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22498, #22647, #22790, #23240 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22420 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #22484, #22503, #22532, #22615, #23238 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22426, #22463, #22508 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22424 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22429, #22514, #22619, #22627, #22646, #22695 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22428, #22715, #22937, #23346, #23819 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22827 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22449, #22636, #22826, #22829 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22591, #22828, #23219 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22880, #23233, #23547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23772 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #22454 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22464 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22665 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22466 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.7, Na<=1.3, Si<=0.1) [RHS<=1]` | #22486, #22510, #22699, #23857 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613, #22614 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22478 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #23860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #23234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22480, #22717, #23245 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22481 `Ca <- (Al<=0.4, K<=1, Mg<=0.7, Na<=1.3, Si<=0.1) [RHS<=1]` | #22840, #22890, #22891, #23232, #23548 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22509, #22535, #22851, #23862, #23869, #23870 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #22661 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22537, #23251, #23563 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #22534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22533 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=1]` | #23254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22565, #23227, #23543 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22566 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #22587, #22710 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22567 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #22589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22598 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22655, #23347 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #22693, #22694 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #22607, #22654, #23324, #23325, #23326, #23843 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22608 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22609 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.7) [RHS<=1]` | #23327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22648 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #22616, #22624, #22698 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22621 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22842, #22865 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22653, #22656, #22673, #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #22630, #22631, #23330, #23331, #23332 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #22626, #23318, #23320, #23345, #23537 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22628 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22704, #22713 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23207 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=1]` | #22629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22634, #23333 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22652 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=0.2, Si<=0.8) [RHS<=1]` | #22675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22663 `Ca <- (Al<=0.5, Ba<=0, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=1]` | #22670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #23335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22671 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22672 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #22674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22685 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22686 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23206 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.8) [RHS<=1]` | #22688, #23337 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23192 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22707, #22708, #23212, #23252, #23559 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23334 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23400 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=1, Type<=2) [RHS<=1]` | #22719 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22721 `Ca <- (Al<=0.5, Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=0.6) [RHS<=1]` | #23349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22727 `Ca <- (K<=0, Mg<=1.1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22903, #23467 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22742, #22766, #22772, #22873, #22877, #22899, #22900, #22901, #22902 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22882, #22895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22730 `Ca <- (K<=0, Mg<=1.2, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22743, #22795, #22897 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22732, #22737, #23471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22738, #22876, #22896 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22739 `Ca <- (K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22754, #22764 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22761, #22870, #22874 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22784 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22841, #22846, #23545 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22785 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22843 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22786, #23517 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22787 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22820, #22847, #23535, #23550 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22808, #22838, #23404, #23835, #23837, #23840 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23398 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22798, #23529, #23836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22801, #23473, #23524, #23567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23475 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22802, #22805, #23525 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22803 `Ca <- (Al<=0, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #23526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23405 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #22804, #22806, #23527, #23528, #23841 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #22807, #23411, #23530, #23542, #23844, #23845, #23855 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #22809, #23397, #23474, #23823, #23832 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22885 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.1, Na<=1.5, Si<=0.7, Type<=0) [RHS<=1]` | #22811, #22831, #23552 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22814 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22815, #23532 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22819 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.9, Na<=0.7, Si<=0.2, Type<=0) [RHS<=1]` | #22821, #22857, #23534, #23555 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22864, #23520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23408 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #22852, #23834, #23848 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22863 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22871 `Ca <- (Al<=0.5, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8, Type<=0) [RHS<=1]` | #22872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23865 `Ca <- (Al<=0.5, K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22884 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22916 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.5, Type<=0) [RHS<=1]` | #23466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22923 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #22928, #23204, #23250, #23781, #23782 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22976 `Ca <- (ID<=9, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=1]` | #22997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #23003, #23613 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23002 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #23016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #23085, #23616 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #23080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #23053, #23679, #23684, #23690 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23088 `Ca <- (Ba<=1, ID<=6, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23136 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #23111 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23190 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #23759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23197 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.1, Si<=1.5) [RHS<=1]` | #23221, #23244, #23551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23211 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #23216, #23217, #23243 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #23218, #23246, #23394, #23412, #23818 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #23560 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23229, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #23755 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23270 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1]` | #23417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #23329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #23720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23389 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23401, #23820, #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23399 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #23847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23407 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #23856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23852, #23854 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23516 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23497 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=0.7, Si<=1.5) [RHS<=1]` | #23498, #23499, #23508 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23506 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #23507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23642 `Ca <- (Al<=0.9, Ba<=0, ID<=15, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23653 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #23654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23666 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23659, #23661, #23665 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23740 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #23748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23741 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #23742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24133, #24149, #24428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24415 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24139, #24347, #24357, #24434 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24216 `Ca <- (Al<=0.1, ID<=2, K<=0.4, Mg<=0.1, Si<=1) [RHS<=0]` | #24141 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24147 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #24342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24150, #24345, #24431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24176 `Ca <- (Al<=0.3, ID<=14, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0]` | #24177, #24179, #24353, #24377, #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24505, #24506, #24507, #24508, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24559, #24658, #24723, #24867, #24917 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24541, #24730 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24516, #24565, #24643, #24739 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24624, #24659, #24722, #24821, #24845, #24866, #24895, #24938, #24941 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24530, #24531, #24533, #24534, #24627, #24678, #24690, #24691, #24731, #24740, #24789, #24790, #24819, #24837, #24843, #24848, #24868, #24870, #24886, #24887, #24893, #24897, #24898, #24908, #24910, #24911, #24934 | condizione ridondante × 21; sbilanciata × 9 |
| RHS=Ba, soglia 2 | #24527 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #24528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24635 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #24529, #24706, #24885, #24958 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24787 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24808, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24850 `Ba <- (K<=0.1, Mg<=1.5, Type<=2) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24891 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24660, #24689 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24737, #24851, #24883 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637, #24932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24636, #24680, #24732, #24857, #24888, #24909, #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24641 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24833, #24907 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24679, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24595, #24605, #24688, #24693, #24694, #24696, #24825, #24906, #24913 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628, #24652, #24783, #24827 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24612, #24662, #24701, #24792 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24568 `Ba <- (Al<=0.5, K<=0.8, Na<=1.5, Si<=0.6, Type<=3) [RHS<=2]` | #24571, #24578 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24683 `Ba <- (Al<=0.6, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24569, #24614, #24853 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24570 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24572, #24581, #24661, #24791, #24794 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24869 `Ba <- (Al<=0.1, Ca<=4, K<=0.1) [RHS<=2]` | #24573, #24712, #24899 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | #24574, #24587, #24669, #24717, #24775, #24780 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24646 `Ba <- (Al<=1, K<=0.8, Mg<=1.5, Si<=0.6) [RHS<=2]` | #24575, #24576, #24702, #24778, #24826, #24874 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24715, #24735, #24770, #24772 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24742 `Ba <- (Al<=0.3, K<=1.3, Na<=0.8, Si<=0.5) [RHS<=2]` | #24583, #24617, #24649, #24671 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24584 `Ba <- (Al<=0.4, K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24588, #24629, #24631, #24766, #24776, #24829, #24834, #24864, #24875 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24590, #24664, #24849 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24854 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #24591, #24600, #24665, #24668, #24709, #24757, #24759 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24593, #24666, #24755 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24620, #24650, #24667, #24676, #24761 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24863 `Ba <- (Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=2]` | #24596, #24597 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24599 `Ba <- (Al<=0.5, K<=1.3, Na<=0.9, Si<=0.2, Type<=5) [RHS<=2]` | #24673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24602, #24774, #24786 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24607 `Ba <- (Ca<=2, K<=0.7, Si<=0.7, Type<=4) [RHS<=2]` | #24768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24608, #24656, #24773, #24799, #24945 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777, #24919 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24644, #24782, #24803, #24920 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24616, #24674, #24705, #24741, #24746, #24748, #24847, #24861 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24619 `Ba <- (Al<=0.2, Ca<=2, Na<=1, Si<=0.2) [RHS<=2]` | #24743, #24747 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24698 `Ba <- (Al<=1, K<=0.7, Si<=1.2, Type<=1) [RHS<=2]` | #24630, #24711, #24765 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24633, #24713, #24736, #24811, #24812, #24923, #24943 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24638 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24639, #24645, #24801, #24832, #24921 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24902, #24905, #24918 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24647, #24675, #24703, #24828, #24876, #24879, #24882, #24959 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24677, #24714, #24716, #24767, #24769, #24784, #24862 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24904, #24928 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24707 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #24762, #24859 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24738, #24749, #24750, #24844 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24892 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #24734, #24763, #24842, #24884, #24926 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24785, #24818, #24840 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871, #24929, #24935 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24889, #24890 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24942 `Ba <- (Ca<=0, Na<=1.5, Si<=1.5) [RHS<=2]` | #24946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24947 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25017, #25094, #25578, #25611, #25743, #25777, #25920 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #24964, #25713, #25802 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25923 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #24965, #25537, #25539, #25556, #25745, #25922 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226, #25227, #25228, #25829, #25831 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25023, #25076, #25077, #25082, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048, #25269 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #24969, #25119, #25626, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25470 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1) [RHS<=1]` | #24970, #25007, #25059, #25060, #25102, #25233, #25468, #25492, #25565, #25689, #25690, #25775, #25879 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25099, #25100, #25107, #25234, #25239, #25471, #25473, #25481, #25483, #25877, #25878, #25881 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25118 `Ba <- (Al<=0.7, ID<=15, Mg<=0.9, Na<=0.1) [RHS<=1]` | #24972, #25069, #25111, #25245, #25479, #25487, #25699, #25887 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25116, #25248, #25250, #25491 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25489 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25716, #25801 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977, #25158 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25157, #25294, #25715, #25739, #25840 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25275, #25288, #25289, #25314, #25331, #25374, #25375, #25376, #25576, #25577, #25606, #25607, #25683, #25734, #25836, #25911, #25913 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25735, #25915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25442 `Ba <- (Al<=0, ID<=15) [RHS<=1]` | #24988, #25018, #25194, #25298, #25328, #25445, #25446, #25549, #25553, #25572, #25588, #25591, #25631, #25721, #25761, #25762, #25763, #25781, #25819, #25821, #25834, #25845, #25906 | condizione ridondante × 23 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25262, #25291, #25544, #25554 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24996, #25264, #25292, #25423, #25538, #25617, #25694 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #24993, #25254, #25543, #25567, #25569, #25614, #25692, #25807, #25880 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25855, #25883 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #24999, #25000, #25001, #25002, #25033, #25036, #25120, #25123, #25198, #25214, #25219, #25221, #25224, #25317, #25318, #25319, #25338, #25340, #25350, #25352, #25355, #25359, #25361, #25363, #25380, #25382, #25384, #25386, #25388, #25391, #25395, #25408, #25412, #25414, #25431, #25436, #25449, #25519, #25520, #25522, #25526, #25535, #25563, #25594, #25637, #25639, #25642, #25647, #25649, #25651, #25653, #25656, #25659, #25666, #25669, #25765, #25767, #25771, #25783, #25790, #25791, #25844, #25856 | condizione ridondante × 61; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25797, #25860, #25861, #25862, #25865 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25858 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.5) [RHS<=1]` | #25004, #25149, #25369, #25513, #25863, #25884 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25005, #25368, #25864 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25008, #25009, #25134, #25422, #25530, #25542, #25545, #25566, #25616, #25618, #25678, #25688, #25693, #25697, #25698, #25885 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #25695 `Ba <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25135, #25420, #25687, #25691 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25016, #25049, #25078, #25081, #25174, #25179, #25354, #25582, #25589 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25021 `Ba <- (Al<=1.3, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #25080, #25283, #25602, #25625, #25724, #25730 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026, #25428, #25805 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25027, #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427, #25685 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25795 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #25028, #25050, #25161, #25301, #25527, #25897 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25030 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=1]` | #25444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25635, #25814 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25167, #25182, #25417, #25786, #25900, #25902 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25073, #25178, #25188, #25190, #25584 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25274 `Ba <- (K<=0.4, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25072, #25142, #25143, #25144, #25279, #25280, #25282, #25284, #25287, #25290, #25302, #25304, #25306, #25309, #25930, #25931, #25932, #25933, #25935, #25937, #25941, #25943 | condizione ridondante × 24 |
| RHS=Ba, soglia 1 | #25461 `Ba <- (Al<=0.3, K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25824, #25833 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25448 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25042, #25043 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25044 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #25939, #25940 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25454 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25523, #25574 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25092, #25175, #25308, #25524, #25792, #25793 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25623 `Ba <- (Ca<=0, Mg<=1.5, Na<=0.6) [RHS<=1]` | #25057, #25196, #25212, #25218, #25220, #25223, #25332, #25339, #25341, #25351, #25353, #25356, #25360, #25362, #25364, #25381, #25383, #25385, #25387, #25390, #25394, #25403, #25411, #25413, #25429, #25434, #25441, #25451, #25518, #25562, #25564, #25638, #25640, #25643, #25648, #25650, #25652, #25654, #25658, #25663, #25668, #25731, #25732, #25766, #25770, #25773, #25778, #25779, #25780, #25789, #25822, #25892 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25475 `Ba <- (Al<=0.7, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25061, #25062, #25260, #25263 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25063, #25141 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25502, #25850, #25871 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25235, #25371, #25373, #25868, #25872, #25875 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25490 `Ba <- (Al<=0.5, ID<=11, Na<=0.2, Si<=1.4) [RHS<=1]` | #25068, #25117, #25244, #25249, #25493, #25700, #25776 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25133, #25152, #25261, #25505, #25531, #25686, #25869, #25870 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25231, #25830, #25928 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25183, #25810 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25088 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25464 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #25089, #25090, #25169, #25172, #25192, #25326, #25433, #25585, #25904 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25091, #25160, #25162, #25357, #25675 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25837, #25849 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25101, #25151, #25257, #25469, #25494, #25496, #25498, #25610, #25742 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25103 `Ba <- (Al<=0.8, ID<=8, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25106, #25240, #25241, #25613, #25679 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25110, #25482, #25615 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25112, #25115, #25472, #25886, #25888 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25189, #25462, #25525, #25581, #25586, #25661 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25259, #25424, #25570, #25808 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25297 `Ba <- (Ca<=0, ID<=5, Si<=1.5) [RHS<=1]` | #25153, #25265, #25266, #25267, #25798, #25841 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25154 `Ba <- (Ca<=2, ID<=10, K<=0.4, Si<=1.5) [RHS<=1]` | #25876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #25155, #25246, #25501 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25514 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #25156, #25629 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25159, #25303, #25934 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25163, #25366, #25452, #25459, #25528, #25826 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25180 `Ba <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=1.3, Si<=0.1) [RHS<=1]` | #25168, #25418, #25903 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25621 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #25173, #25729 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25181, #25329, #25580, #25898, #25901 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #25195, #25197, #25199, #25200, #25203, #25204, #25205, #25206, #25208, #25209, #25210, #25211, #25213, #25215, #25222, #25333, #25334, #25336, #25337, #25342, #25343, #25344, #25345, #25346, #25347, #25348, #25349, #25389, #25392, #25393, #25396, #25397, #25398, #25399, #25400, #25401, #25405, #25406, #25407, #25409, #25410, #25415, #25430, #25435, #25437, #25439, #25450, #25521, #25597, #25641, #25644, #25645, #25646, #25655, #25657, #25660, #25662, #25664, #25665, #25667, #25670, #25671, #25672, #25673, #25674, #25757, #25768, #25769, #25772, #25785, #25794, #25813, #25848, #25893, #25894 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25225, #25300, #25587 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25232, #25818 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25242 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.5, Si<=1.5) [RHS<=1]` | #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372, #25529 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25251 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252, #25800 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25285, #25466, #25604, #25609, #25927, #25929 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25936 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #25286, #25305 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25320 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25419 `Ba <- (Al<=0.5, Ca<=1, Na<=0.6, Si<=0.4, Type<=5) [RHS<=1]` | #25358, #25365 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25367, #25458, #25510, #25854, #25857, #25874 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25571 `Ba <- (Al<=0.4, K<=1.3, Na<=0.6, Si<=0.2) [RHS<=1]` | #25432 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532, #25853 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25500 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25717 `Ba <- (ID<=8, K<=0.1, Mg<=1.5) [RHS<=1]` | #25749, #25796 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25799 `Ba <- (Ca<=4, ID<=8, K<=0) [RHS<=1]` | #25867 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25966, #25969, #25990, #25991, #25995, #25996, #26004, #26010, #26020, #26021, #26022, #26023, #26035, #26036, #26037, #26038, #26039, #26063, #26064, #26065, #26067, #26070, #26071, #26108, #26109, #26110, #26111, #26115, #26117, #26118, #26126, #26130, #26146, #26147, #26162, #26163, #26164, #26165, #26166, #26168, #26169, #26170, #26184, #26185, #26186, #26187, #26188, #26189, #26218, #26221, #26222, #26223, #26224, #26226, #26227, #26259, #26260, #26261, #26265, #26266, #26269 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948, #25952, #26028, #26029, #26034, #26054, #26057, #26060, #26102, #26103, #26105, #26158, #26232, #26242, #26250 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26249 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #25950, #25951, #25967, #26055, #26058, #26178 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #26243 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0]` | #25953, #26026, #26027, #26030, #26032, #26040, #26059, #26099, #26100, #26106, #26157, #26231, #26251 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #25974, #25988, #26003, #26131, #26132, #26208, #26216, #26234, #26236, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26174 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #26052, #26053, #26074, #26154, #26207, #26228, #26229, #26230 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #26061, #26159, #26264 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26072 `Ba <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #26196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #26121, #26246, #26254 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 1 | #26279 `Fe <- (Ba<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26469, #26470, #26576, #26577 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26287, #26433, #26605 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26297 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #26491 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26574 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #26298, #26510, #26537 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26360, #26379, #26405 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26562 `Fe <- (Ca<=2, Si<=0.1, Type<=1) [RHS<=0]` | #26300, #26317, #26328 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26302, #26303, #26309, #26310, #26371, #26406, #26419, #26425, #26615 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26304 `Fe <- (ID<=9, Mg<=1.5, Na<=1.2, Type<=0) [RHS<=0]` | #26305, #26613 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26338, #26367, #26462, #26512, #26515, #26552 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26326 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #26314, #26331, #26449 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26327 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #26315, #26332 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26322, #26389, #26566 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26363, #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26329, #26414, #26446, #26447, #26523, #26528, #26558, #26561 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26415, #26593 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26598 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #26334, #26570 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26466 `Fe <- (Al<=0.2, Ca<=1, Na<=1.2) [RHS<=0]` | #26335, #26418 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26473, #26483, #26567 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26339, #26381, #26392, #26573 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26471 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26341 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #26423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26342, #26424 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26373, #26386, #26436, #26539, #26560, #26564, #26565, #26590, #26591 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26344, #26374, #26407, #26529, #26535, #26595 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26365, #26368, #26451 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26513 `Fe <- (ID<=9, Mg<=0.5, Na<=1.2) [RHS<=0]` | #26346, #26460 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26347, #26370, #26553, #26581 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26459 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #26348, #26502, #26551 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26353, #26356, #26376, #26404, #26474, #26505, #26506, #26507, #26531, #26568 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26592 `Fe <- (Al<=0.5, Mg<=1.5, Na<=1.3, Si<=0.4) [RHS<=0]` | #26377, #26420, #26589 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26388 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Si<=1.5) [RHS<=0]` | #26390, #26416, #26525, #26532 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26582 `Fe <- (Al<=0.5, ID<=9, K<=0.7, Si<=0.7) [RHS<=0]` | #26428, #26580 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26429 `Fe <- (Al<=0.4, ID<=9, Na<=1.5, Si<=0.5) [RHS<=0]` | #26431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26432, #26603 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26519 `Fe <- (Al<=0.2, Ca<=0, ID<=13) [RHS<=0]` | #26434 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26487 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26450 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #26463 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548, #26549, #26575, #26612 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26516 `Fe <- (ID<=8, Mg<=0.5, Na<=1.5) [RHS<=0]` | #26461 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26490 `Fe <- (Al<=0.5, ID<=15, Si<=0.1) [RHS<=0]` | #26499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26542, #26544 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26498 `Fe <- (ID<=7, Mg<=0.5, Si<=1.5) [RHS<=0]` | #26500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26509 `Fe <- (Al<=0, Mg<=1.5) [RHS<=0]` | #26599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26555 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #26518, #26546, #26547, #26557, #26614 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26571, #26597 | condizione ridondante × 2 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26620, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26640, #26642 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #26638 `Type <- (Ca<=2, Na<=0, Si<=0.3) [RHS<=5]` | #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26639 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26643, #26645 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 4 | #26654 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #26648, #26650, #26653, #26657, #26659, #26660, #26662, #26664, #26666 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 3 | #26671 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #26667 | condizione ridondante × 1 |
| RHS=Type, soglia 3 | #26668 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #26670, #26672 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26701, #26712, #26713, #26725, #26766, #26769 | condizione ridondante × 8 |
| RHS=Type, soglia 2 | #26744 `Type <- (Al<=0, Mg<=0.9, Si<=0) [RHS<=2]` | #26679, #26686, #26687, #26688, #26694, #26703, #26716, #26719, #26721, #26722, #26751, #26762, #26763 | condizione ridondante × 13 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26715 `Type <- (Ca<=1, Mg<=0, Na<=0) [RHS<=2]` | #26683, #26684, #26685, #26690, #26691, #26693, #26695, #26697, #26700, #26706, #26711, #26723, #26724, #26727, #26728, #26730, #26731, #26732, #26735, #26736, #26738, #26739, #26741, #26747, #26752, #26760, #26770, #26772, #26773 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26717 `Type <- (Al<=0, K<=0.5, Mg<=0.5, Si<=0.1) [RHS<=2]` | #26689, #26720, #26737, #26756 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26698 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #26692, #26705, #26758, #26759 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26702, #26743 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26718 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #26754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26764 `Type <- (ID<=14, Mg<=1.3) [RHS<=2]` | #26726, #26765 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26921 `Type <- (ID<=3, K<=1, Mg<=1.5) [RHS<=1]` | #26774, #26775, #26845, #26898, #26899, #26939, #26943, #27018 | sbilanciata × 8 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26853, #26924, #26965, #26981, #27007, #27072, #27085, #27099 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26966, #26982, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26779, #26883, #26913, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26780, #26957, #26968, #26971, #26983, #27006, #27075 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26870, #26960, #26986, #27017, #27057, #27110 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26801, #26848, #26852, #26875, #26951, #26953, #26969, #26979, #27024, #27032, #27035, #27053, #27078, #27095 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26904, #27060, #27082, #27084 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #27083 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26786 `Type <- (Al<=0, ID<=7, Na<=1.5) [RHS<=1]` | #26860 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26973, #26984, #26999, #27059, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26949 `Type <- (ID<=15, Mg<=1.1, Si<=1.4) [RHS<=1]` | #26789, #26790, #26832, #26837, #26855, #26858, #26880, #26881, #26929, #26933, #26935, #26942, #26948, #27012, #27026 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #27020, #27106 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27105 `Type <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.6) [RHS<=1]` | #26793, #26871, #27027, #27061 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26796, #26932, #27021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26850 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #26797, #26804, #26885, #26912, #27050 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26937, #26938, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27056, #27076, #27101, #27111 | condizione ridondante × 17 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26800, #27000 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26834 `Type <- (ID<=15, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26807, #26823, #26854, #26934 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26992, #26993 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26809, #26927 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26931 `Type <- (Al<=1.5, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26810, #26822, #26856 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26857, #26930, #26936 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #26818, #26997, #27029, #27079, #27087, #27108 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26970 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #26829, #26835, #26863, #26865, #26878 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26838, #26961, #26963, #26995, #27033 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901, #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26944 `Type <- (ID<=7, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26840, #26900, #26975, #27005, #27040, #27081, #27092, #27102 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #26896, #26958, #27031, #27037, #27039, #27043 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26844, #26909, #26920, #26947, #26954, #27015, #27016 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26847, #26989 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26859 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #27038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26872, #26991 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26887 `Type <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26873, #27046 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26916 `Type <- (Fe<=0, ID<=15, K<=0, Mg<=1.4) [RHS<=1]` | #26886 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26891, #26892 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897, #26990 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27067, #27069, #27070 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26928, #26987 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27093 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #27003 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27025 `Type <- (Ca<=1, Fe<=0, ID<=14, Mg<=1.3) [RHS<=1]` | #27023, #27066 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27113, #27152, #27253, #27278, #27316, #27321, #27325, #27336, #27346, #27392, #27402, #27410, #27423, #27436 | condizione ridondante × 7; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27415 `Type <- (ID<=2, Na<=0.2, Si<=1.4) [RHS<=0]` | #27114, #27119, #27279, #27281, #27320, #27326, #27441 | sbilanciata × 7 |
| RHS=Type, soglia 0 | #27115 `Type <- (Al<=0, ID<=10, Na<=0) [RHS<=0]` | #27122, #27128, #27130, #27135, #27145, #27163, #27166, #27167, #27173, #27176, #27177, #27178, #27179, #27180, #27184, #27185, #27194, #27195, #27196, #27198, #27204, #27214, #27215, #27216, #27217, #27225, #27226, #27231, #27232, #27233, #27236, #27238, #27240, #27241, #27243, #27245, #27246, #27247, #27248, #27252, #27258, #27259, #27264, #27265, #27266, #27282, #27286, #27288, #27289, #27292, #27293, #27294, #27295, #27296, #27298, #27302, #27303, #27304, #27305, #27308, #27319, #27327, #27328, #27329, #27330, #27331, #27332, #27333, #27334, #27341, #27342, #27343, #27344, #27345, #27348, #27352, #27356, #27357, #27358, #27359, #27360, #27364, #27375, #27377, #27378, #27379, #27380, #27382, #27383, #27384, #27385, #27386, #27390, #27394, #27397, #27401, #27407, #27408, #27417, #27418, #27422, #27432, #27433, #27435, #27440 | condizione ridondante × 102; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27412 `Type <- (ID<=3, Na<=0.2, Si<=1) [RHS<=0]` | #27116, #27134, #27142, #27160, #27274, #27317, #27438 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27117, #27318, #27413, #27416, #27439 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27404 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #27118, #27164, #27172, #27174, #27175, #27182, #27190, #27191, #27192, #27223, #27224, #27237, #27300, #27301, #27393, #27395, #27403, #27421 | condizione ridondante × 18 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27187 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #27121, #27287, #27307, #27389 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27140 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #27127 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27273 `Type <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27131, #27139, #27156, #27271 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27157, #27268 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27158 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.5) [RHS<=0]` | #27133, #27256 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27147, #27311, #27391 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27148, #27159, #27165, #27430 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27261 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #27149 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27150 `Type <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=0]` | #27151, #27171, #27193, #27203, #27205, #27206, #27207, #27208, #27213, #27218, #27219, #27220, #27221, #27222, #27234, #27235, #27249, #27250, #27251, #27283, #27284, #27285, #27290, #27291, #27297, #27299, #27312, #27355, #27365, #27373, #27374, #27376, #27381, #27419, #27420 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27153, #27154, #27155, #27199, #27201, #27228, #27239, #27244, #27254, #27255, #27306, #27322, #27335, #27347, #27350, #27399, #27409, #27425, #27426, #27427, #27429 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27309, #27387, #27388 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27197 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229, #27230 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27272 `Type <- (Al<=0.3, ID<=5, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27267, #27270 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27269 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27338, #27349 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26618 | `Type <- (Mg<=1.5) [RHS<=6]` | 1676 |
| 26621 | `Type <- (Ca<=15) [RHS<=6]` | 2730 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 62.56%; il minimo è 62.56%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 15454 regole riduce il termine quadratico di circa **3.2 volte** ((27445/15454)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10207 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_2/soglia_15/rfd_potate_glass_64_2_soglia_15.csv`
