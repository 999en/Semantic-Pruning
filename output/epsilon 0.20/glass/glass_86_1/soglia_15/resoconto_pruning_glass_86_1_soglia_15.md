# Potatura semantica delle RFD — glass_86_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_86_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 13940 |
| RFD rimosse | 13505 |
| Riduzione | 49.2% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 13940 |
| Cluster con più di una RFD | 3928 |
| Cluster da una sola RFD | 10012 |
| RFD con donor set vuoto (non fuse) | 8036 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.88x |

## Lettura del risultato

La riduzione è 49.2% (13505 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3928 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 48 regole; rappresentante scelta: #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17330 | `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | 4 | 1238 | 3.8245 | 0.0629 | sbilanciata (somma distanze 3.8245 contro 3.2721) |
| 17333 | `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | 4 | 1320 | 3.2721 | 0.0000 | **rappresentante** |
| 17672 | `Ca <- (Al<=1.2, K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | 5 | 1135 | 3.2829 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17672 ha 5 attributi LHS contro 4 di #17333, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 48 regole; rappresentante scelta: #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17330 | `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | 4 | 1238 | 3.8245 | 0.0629 | sbilanciata (somma distanze 3.8245 contro 3.2721) |
| 17333 | `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | 4 | 1320 | 3.2721 | 0.0000 | **rappresentante** |
| 17362 | `Ca <- (Al<=0.9, K<=0.5, Mg<=1.5, Si<=1.1) [RHS<=4]` | 4 | 1159 | 5.6440 | 0.1445 | sbilanciata (somma distanze 5.6440 contro 3.2721) |
| 17654 | `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=4]` | 4 | 1296 | 5.9247 | 0.1429 | sbilanciata (somma distanze 5.9247 contro 3.2721) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17333 ha la somma di distanze minima (3.2721). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17654 (5.9247). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #349 `Na <- (Al<=1, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #12, #14 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #20, #240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #379 `Na <- (Al<=0, K<=0.2, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=1.5]` | #23, #381 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #29 `Na <- (Al<=0.1, Ca<=0, K<=0.5, Mg<=0.9, Type<=1) [RHS<=1.5]` | #63, #80, #195 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #32 `Na <- (Al<=0, Ca<=1, K<=0.5, Mg<=1.3, Type<=0) [RHS<=1.5]` | #34, #38 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #33 `Na <- (Al<=0, Ca<=4, K<=0.4, Mg<=1.3, Type<=0) [RHS<=1.5]` | #380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #36, #88, #94 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #39, #40, #42, #43, #44, #136, #138, #140 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #131, #137, #358, #370 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #46, #274 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #338 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #53 `Na <- (ID<=1, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #105, #352 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #54 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #65 `Na <- (Al<=0.3, Ca<=0, Mg<=0.8, Si<=0.7, Type<=3) [RHS<=1.5]` | #56, #57, #67, #75, #109, #123, #124, #130, #305, #309, #367, #368 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61, #68, #115, #318 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #66 `Na <- (Al<=0.3, Ca<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1.5]` | #106, #302, #304, #307, #365 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #71, #114 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #100 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1.5]` | #102, #157, #265, #267 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #242, #243, #291 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #373 `Na <- (ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.5]` | #104 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #133 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #134, #135 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #172 `Na <- (Al<=0.4, Ca<=1, ID<=4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #139, #272 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #147, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #270 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #277 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #159 `Na <- (Al<=0.3, Ca<=2, ID<=10, Mg<=1.3, Si<=0.6) [RHS<=1.5]` | #162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #177, #245 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #347 `Na <- (Al<=0.2, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1.5]` | #169 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #173 `Na <- (Al<=0.8, Ca<=1, ID<=6, Mg<=0.3, Si<=1) [RHS<=1.5]` | #256, #273, #286 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #276 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #185, #290, #292 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #204, #348 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #250 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.5]` | #247, #249 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #248 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.5]` | #268 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #264 `Na <- (Al<=0.9, Ca<=1, ID<=13, K<=0.7, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #269 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.5]` | #278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #284 `Na <- (Al<=1.1, Ca<=1, ID<=5, K<=0.5, Mg<=0.3, Si<=1) [RHS<=1.5]` | #285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #327 `Na <- (Ca<=1, ID<=3, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #371 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #337 `Na <- (Al<=0.3, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553, #661, #674 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #393, #422, #471, #473, #526, #636, #642, #653, #665, #684 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #627 `Na <- (Al<=0, ID<=9, Mg<=1.4, Si<=1.5) [RHS<=1.4]` | #396, #418, #549, #556, #629, #681, #682, #683 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #409 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.4]` | #407, #410, #414, #440 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #614 `Na <- (Al<=0.5, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.4]` | #408, #415, #561 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #425, #630, #656, #657 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #510 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=1.5) [RHS<=1.4]` | #429, #445, #463, #550 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #437, #470, #490, #544 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #475 `Na <- (Al<=0.2, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #439 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #443 `Na <- (Ca<=1, Fe<=0, ID<=15, K<=0, Mg<=1.5) [RHS<=1.4]` | #520 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #454, #455 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #448, #449 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #447 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0, Si<=1) [RHS<=1.4]` | #563, #612 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #460 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #542 `Na <- (Al<=0.8, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #461, #554 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #628 `Na <- (Al<=0, ID<=10, Mg<=0.6, Si<=1.5) [RHS<=1.4]` | #468, #654 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #477, #487, #488, #495 | sbilanciata × 4 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #680 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #481, #494 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #541 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.4]` | #483, #610 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #545 `Na <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=1.4]` | #485, #543, #569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #492 `Na <- (Al<=0.4, Ca<=1, ID<=13, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #698 `Na <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.4]` | #527, #535 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #531 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #582 `Na <- (Al<=0.4, Ca<=0, K<=0.4, Mg<=0.8, Si<=0.7) [RHS<=1.4]` | #533, #539 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #548, #625, #626 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #613 `Na <- (Ca<=2, ID<=11, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.4]` | #562 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #576 `Na <- (Al<=0.5, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #585 `Na <- (Al<=0.8, Ca<=2, K<=0, Mg<=0.8, Si<=0.4) [RHS<=1.4]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #635 `Na <- (Al<=0.1, ID<=10, Mg<=0.6, Si<=1) [RHS<=1.4]` | #617 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #666 `Na <- (Al<=0, Ca<=5, K<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #694, #702 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #718, #720, #750 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #721, #722 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #947 `Na <- (Al<=0.8, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #774, #851, #941, #943 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #800 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #726 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #797 `Na <- (ID<=14, Mg<=1.3, Si<=0) [RHS<=1.3]` | #732, #996 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #745 `Na <- (Ca<=1, ID<=7, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.3]` | #801, #832 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #748 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #753 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #762, #806, #879, #897 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #779 `Na <- (Al<=0.1, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=1) [RHS<=1.3]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #839 `Na <- (Al<=0.7, ID<=15, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=1.3]` | #785, #837, #870 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #786 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1030 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #791 `Na <- (Ca<=0, K<=0, Mg<=1.5, Si<=0.7, Type<=2) [RHS<=1.3]` | #884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #961, #968, #1018 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #802, #955, #1006, #1007 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #899 `Na <- (Al<=0.4, Ca<=0, K<=0.3, Mg<=0.8, Si<=0.7) [RHS<=1.3]` | #803, #805, #807, #816 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #877 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #804, #886, #890 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #812, #823 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #819 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #814 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867, #868 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #826, #946 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #827 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #989 `Na <- (Al<=0.1, K<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #830 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #835, #939, #1004 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #980 `Na <- (Ca<=2, ID<=10, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.3]` | #852 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #925 `Na <- (Al<=0.1, K<=0, Mg<=1, Si<=0.7) [RHS<=1.3]` | #863, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #878, #887, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #902 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1, Si<=0.7) [RHS<=1.3]` | #883, #1013 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #967 `Na <- (Al<=0.4, Ca<=4, K<=0.1, Si<=0.1, Type<=2) [RHS<=1.3]` | #903, #904, #969, #970, #1002, #1016, #1019 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020, #1025 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #936, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #957 `Na <- (Al<=0.1, Ca<=4, K<=0, Si<=0.8, Type<=1) [RHS<=1.3]` | #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1011, #1028 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1032 `Na <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=1.3]` | #1008, #1033 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #1022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1046 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1082, #1174, #1214, #1249, #1266, #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1050 `Na <- (Al<=0, Ca<=4, ID<=15, K<=0.3, Mg<=1.3) [RHS<=1.2]` | #1052, #1066, #1067, #1154, #1155, #1189, #1190 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1053, #1163, #1192, #1297, #1340, #1349 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1064, #1169 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1225 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #1065, #1248 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1244, #1257, #1344 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1183, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1157, #1312 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1091, #1306, #1332 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1118, #1119, #1148, #1168, #1330, #1331 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #1099 `Na <- (Ca<=1, ID<=2, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1356 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1223 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1161, #1171, #1283, #1300, #1305 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1162 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1127, #1128 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1353 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1224 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #1160, #1271, #1274, #1342, #1347, #1350, #1351 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1173, #1213, #1229, #1243, #1260, #1261, #1343 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1220 `Na <- (Al<=0, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=1.2]` | #1317, #1333, #1336, #1355 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1232 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #1255, #1258, #1262 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322, #1337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1360 `Na <- (Al<=0.5, ID<=15, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1357, #1414 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1475 `Na <- (Ca<=3, ID<=15, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1363, #1421, #1422, #1423, #1459, #1460, #1461, #1462, #1477 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1386, #1402, #1464, #1472 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1446 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1369, #1409, #1447 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1445 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1382 `Na <- (Al<=0, Ba<=1, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #1456, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1391 `Na <- (Al<=0.3, Mg<=1.3, Si<=0, Type<=0) [RHS<=1.1]` | #1393, #1435 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1482 `Na <- (ID<=15, Mg<=0.2, Si<=0) [RHS<=1.1]` | #1397, #1426, #1430, #1478, #1480, #1483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1410 `Na <- (ID<=11, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1484 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1440, #1485, #1486 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1491 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=0.2, Si<=0.1) [RHS<=1]` | #1531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1525 `Na <- (ID<=15, K<=0.2, Mg<=1.5, Si<=0) [RHS<=1]` | #1494, #1529, #1530, #1536, #1539, #1547 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1509 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #1497, #1515 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1513 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #1499, #1503, #1521, #1534 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1522, #1538 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1537 `Na <- (Al<=0.6, ID<=14, K<=0, Si<=0.1) [RHS<=1]` | #1533 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1566, #1611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1556 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1560, #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1608 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #1612 `Na <- (Al<=0.4, K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=0.9]` | #1564 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1592 `Na <- (Al<=0.1, ID<=14, K<=0.1, Si<=0.1) [RHS<=0.9]` | #1569 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1594 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1621, #1631, #1646 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656, #1660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1680, #1685 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1826, #1855, #1887, #1916, #1940, #2009, #2012, #2100, #2103, #2113 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1830 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, Na<=0.7, Si<=0.9, Type<=0) [RHS<=1.5]` | #2072 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1832 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.5, Si<=1.1, Type<=3) [RHS<=1.5]` | #2082, #2095 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835, #1973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1837, #1977, #1981, #2057, #2079, #2080, #2081, #2093, #2134 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #2026, #2033, #2036, #2074, #2099 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1938 `Mg <- (Ca<=1, ID<=3, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1843, #1859, #1914 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1863, #1952, #1972, #1994, #2003, #2010, #2041, #2043, #2060, #2128, #2129, #2130, #2131 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #2025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893, #2071 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1900, #1901, #1953, #1955, #1959, #1968, #2000, #2086, #2087, #2138 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915, #2016, #2069 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1918, #1926, #1929, #2063 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1924 `Mg <- (Al<=0.4, Ca<=1, ID<=10, Na<=0.3, Si<=0.1) [RHS<=1.5]` | #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1942, #1944 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1935 `Mg <- (Al<=0.8, Ca<=0, ID<=14, Na<=0.6, Si<=0.6) [RHS<=1.5]` | #1941, #1983, #1991 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2101, #2102, #2116 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1957, #2078 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1951 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.4, Si<=0.3) [RHS<=1.5]` | #1993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1963 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #2030, #2088 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2070 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2090 `Mg <- (Al<=0.7, Ba<=0, Ca<=0, K<=0.2, Na<=0.7, Si<=0.9) [RHS<=1.5]` | #2022, #2096 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2077 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.1, Na<=0.7, Si<=0.8) [RHS<=1.5]` | #2031 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2042, #2109 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #2125 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2085 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.1, Na<=0.6, Si<=0.8) [RHS<=1.5]` | #2089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2252 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2148, #2284 | sbilanciata × 2 |
| RHS=Mg, soglia 1.4 | #2276 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0) [RHS<=1.4]` | #2150, #2207, #2208, #2263, #2265 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.4 | #2260 `Mg <- (Al<=0, ID<=5, Si<=0.5) [RHS<=1.4]` | #2152, #2154, #2155, #2160, #2161, #2165, #2170, #2172, #2174, #2180, #2190, #2191, #2199, #2201, #2202, #2213, #2214, #2220, #2226, #2227, #2234, #2243, #2246, #2247, #2255, #2257, #2275, #2281, #2282, #2285, #2286, #2287, #2289 | condizione ridondante × 33 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2166, #2167, #2168, #2244, #2279 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2188, #2229, #2261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2217 `Mg <- (Al<=0, ID<=5, Na<=1.5, Si<=1.1) [RHS<=1.4]` | #2179, #2181, #2193, #2219, #2224, #2225, #2242, #2245, #2254, #2283 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.4 | #2187 `Mg <- (Al<=0.8, Ca<=0, ID<=15, Na<=0.3, Si<=1.1) [RHS<=1.4]` | #2250 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2248, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2192, #2216 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2195 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1.4]` | #2204, #2206, #2293 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2400, #2481, #2486, #2494, #2507, #2534, #2622 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2300, #2301, #2302, #2305, #2358, #2409, #2434, #2435, #2436, #2440, #2465, #2513, #2514, #2516, #2538, #2540, #2541, #2568, #2572, #2626 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2303, #2306 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2310, #2333, #2353, #2354, #2370, #2392, #2403, #2405, #2410, #2419, #2431, #2437, #2438, #2445, #2461, #2462, #2477, #2560, #2561, #2562, #2565, #2571, #2592, #2627 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2480, #2493 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2336, #2339, #2446, #2545, #2597 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2412, #2467, #2582, #2583 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2539, #2543 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2375 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2398 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2385, #2389 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2386 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.1, Si<=1) [RHS<=1.3]` | #2550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2387 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2391 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2590, #2591 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2535, #2551, #2552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2485 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2402 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2488, #2489, #2495 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2474 `Mg <- (Al<=1.2, Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1.3]` | #2558, #2559 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2487 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.9) [RHS<=1.3]` | #2479, #2557, #2612 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2610, #2611 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2508 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #2515 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2598 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.2) [RHS<=1.3]` | #2564, #2567, #2573, #2600 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2680, #2684, #2685 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2637, #2679, #2692, #2700, #2701, #2702, #2706, #2708, #2713, #2714, #2719 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2642 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #2666, #2667, #2668, #2683, #2711, #2725, #2728, #2729, #2731, #2732, #2733, #2742 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.2 | #2643 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #2726, #2730 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2645, #2737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2660 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.6, Si<=0.9) [RHS<=1.2]` | #2661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2738 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #2665 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2723 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.9, Si<=1.5) [RHS<=1.2]` | #2686, #2689, #2690, #2691 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2687 `Mg <- (Al<=0.6, Ba<=0, Ca<=0, K<=0.2, Na<=0.4, Si<=0.9, Type<=4) [RHS<=1.2]` | #2688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2741 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #2715, #2716, #2717 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2749, #2750, #2751, #2753, #2767, #2771, #2820, #2844, #2845, #2846, #2851, #2864 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2783, #2784, #2786 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2811 `Mg <- (Al<=0.3, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.1]` | #2768, #2850 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2805, #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2776 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, ID<=13, Na<=0.7, Si<=1.1) [RHS<=1.1]` | #2777, #2778, #2781, #2855, #2856 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2824, #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2852 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2817 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #2827, #2828, #2830 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2826 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.9, Type<=4) [RHS<=1.1]` | #2835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2880 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #2871 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3099 `Mg <- (Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #2890, #2892, #2922, #2925, #2928, #2931, #2934, #2937, #2970, #2971, #3024, #3025, #3026, #3040 | condizione ridondante × 14 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2997, #3001, #3049, #3050 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2919 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #2902, #2904, #2941, #2946, #2956, #2958, #2990, #2991, #3007, #3008, #3033, #3034, #3039, #3043, #3044, #3070 | condizione ridondante × 16 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3019, #3054 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #2982 `Mg <- (Al<=0, ID<=4, Na<=0.1, Si<=1.1) [RHS<=1]` | #2913, #2967 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2935 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=15, Na<=0.9, Si<=0.7) [RHS<=1]` | #3060, #3117 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2974 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #2976 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #2980, #3015 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3071 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.9, Si<=0.7) [RHS<=1]` | #3005 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3069 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #3006 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3016 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3059 `Mg <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1]` | #3023 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3193 `Mg <- (Al<=0, ID<=9, Si<=0.2, Type<=0) [RHS<=0.9]` | #3125, #3129, #3131, #3170, #3179, #3241, #3264, #3293, #3294, #3297, #3303, #3309, #3312, #3318, #3321, #3334, #3335, #3393, #3396, #3464, #3466, #3483, #3486 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3150, #3404 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3155 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3168, #3234, #3322 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3205 `Mg <- (Al<=0.8, Ca<=0, ID<=15, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3206, #3207, #3208, #3209, #3211, #3212, #3213, #3214, #3227, #3248, #3249, #3250, #3252, #3255, #3327, #3351, #3352, #3353, #3354, #3369, #3371, #3372, #3373, #3374, #3375, #3376, #3378, #3389, #3421, #3423, #3424, #3425, #3502 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Mg, soglia 0.9 | #3210 `Mg <- (Al<=0, Ca<=1, ID<=15, Na<=1, Si<=1.1) [RHS<=0.9]` | #3230, #3403, #3406, #3407, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3228, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3236, #3237, #3238, #3460 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3235, #3319 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3240, #3313, #3314 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3251 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=13, Na<=0.9, Si<=1.1) [RHS<=0.9]` | #3254, #3418, #3419, #3420, #3422 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3269 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3282, #3398, #3433, #3448, #3450, #3498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3274 `Mg <- (Al<=1, Ca<=0, K<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #3275, #3280, #3355, #3356, #3432, #3434, #3435, #3436, #3438, #3500 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3323 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #3324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3409 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3390 `Mg <- (Al<=0.2, Ca<=1, K<=0.1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #3399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3647, #3651, #3656, #3674, #3680, #3737, #3741, #3743 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3530 `Mg <- (Ca<=5, Fe<=0, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3659 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #3531, #3532, #3533, #3534, #3535, #3538, #3539, #3540, #3541, #3542, #3543, #3545, #3546, #3547, #3548, #3554, #3562, #3598, #3632, #3633, #3637, #3638, #3639, #3640, #3642, #3645, #3661, #3663, #3666, #3669, #3671 | condizione ridondante × 31 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3558, #3616, #3646, #3722, #3747 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3660 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=1.1) [RHS<=0.8]` | #3596, #3597, #3599, #3600, #3601, #3602, #3662, #3664, #3668 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3850 `Mg <- (Ca<=0, ID<=15, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #3759, #3770, #3771, #3772, #3774, #3775, #3778, #3780, #3783, #3787, #3819, #3820, #3823, #3824, #3827, #3828, #3836, #3837, #3838, #3839, #3840, #3847, #3861, #3866, #3909, #3910 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761, #3849, #3869, #3895, #3898, #3906 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.7 | #3816 `Mg <- (Al<=0, ID<=5, Si<=0.2) [RHS<=0.7]` | #3798, #3891, #3896, #3903, #3907 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.7 | #3812 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #3830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3813 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #3848 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3858, #3872, #3904 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3860 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=0.8) [RHS<=0.7]` | #3818, #3862, #3867, #3868 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3900 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3901, #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #4017 `Mg <- (Ca<=0, ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #3934, #3935, #3936, #3937, #3938, #3965, #3975, #3976, #3985, #4007, #4043, #4048, #4050, #4051 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061, #4220 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193, #4221 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4173 `Mg <- (Ca<=0, ID<=3, Na<=0.8, Si<=0.3) [RHS<=0.5]` | #4074, #4075, #4081, #4082, #4083, #4092, #4106, #4107, #4110, #4114, #4129, #4130, #4131, #4133, #4134, #4135, #4146, #4147, #4150, #4151, #4158, #4162, #4166, #4167, #4176, #4178, #4179, #4181, #4183, #4184, #4185, #4186, #4187, #4188, #4189, #4190, #4210, #4215, #4216, #4223, #4244 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.5 | #4219 `Mg <- (Al<=0, Ca<=1, ID<=3, Na<=0.2) [RHS<=0.5]` | #4108, #4165, #4233 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4261 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #4248, #4250, #4302 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.4 | #4292 `Mg <- (Al<=0.7, ID<=1, Si<=0.1) [RHS<=0.4]` | #4264, #4298 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4299 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4324 `Mg <- (Ca<=0, ID<=2, Na<=0.3, Si<=0.3) [RHS<=0.3]` | #4312, #4318, #4319, #4328, #4329, #4358, #4359, #4412 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4313, #4339, #4380, #4388, #4399, #4403 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4389 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #4338, #4375, #4381, #4400 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4346 `Mg <- (Fe<=0, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4386 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #4354, #4387, #4415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4382, #4392 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #4484 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #4416, #4417, #4418, #4419, #4443, #4449, #4471, #4472, #4490 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4491 `Mg <- (Al<=0, ID<=5, Na<=0.2, Si<=0.2) [RHS<=0.2]` | #4435, #4493 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #4557 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.2) [RHS<=0.1]` | #4558, #4564 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #4560 `Mg <- (Al<=0.4, ID<=1, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #4569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #4565 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4598, #4716 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4621, #4622, #4697, #4710, #4711, #4740, #4753, #4756, #4766, #4797, #4798 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4628, #4675, #4799 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4719, #4729, #4732, #4734, #4736, #4747, #4748, #4813 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4694 `Al <- (Ba<=0, Na<=0.7, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4678 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4611, #4632, #4635, #4670, #4704, #4779, #4794, #4809 | condizione ridondante × 8 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4613, #4636, #4637 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4618, #4695, #4752, #4755, #4816 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4619, #4725 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4683 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4623, #4682 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4723 `Al <- (Ba<=0, ID<=8, K<=0.5, Na<=1.5) [RHS<=1.5]` | #4624, #4691, #4819 | sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4782 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4658, #4722 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702, #4703, #4705 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4633 `Al <- (Ba<=0, Ca<=0, Na<=1.1, Si<=1, Type<=3) [RHS<=1.5]` | #4671, #4745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4641, #4676, #4699, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661, #4735, #4739, #4778 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4645, #4650, #4659, #4686, #4724, #4790, #4823, #4825 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4677 `Al <- (Ba<=0, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4761, #4807 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4681, #4802, #4803 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4730 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4731 `Al <- (Ca<=5, Mg<=0.7, Na<=1.5, Type<=0) [RHS<=1.5]` | #4749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4831 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #4833 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4832, #4876, #4916, #4930 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4874 `Al <- (Ba<=0, Ca<=1, Na<=0.9, Si<=0.2, Type<=3) [RHS<=1.4]` | #4834 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4934 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4840, #4860 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4841 `Al <- (Ba<=0, Ca<=1, K<=0.6, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #4877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4842 `Al <- (K<=0.9, Na<=0, Si<=1.1, Type<=4) [RHS<=1.4]` | #4843, #4917, #4946, #4947 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4921 `Al <- (K<=0, Na<=0, Si<=0.9) [RHS<=1.4]` | #4844 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4845, #4847, #4859, #4905 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4899 `Al <- (Mg<=0.2, Na<=0, Type<=4) [RHS<=1.4]` | #4849, #4881, #4919 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4927 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4913 `Al <- (Ba<=0, Ca<=4, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4853, #4923, #4933 | sbilanciata × 3 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4941 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4955 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4880 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4895, #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4912 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.8) [RHS<=1.4]` | #4943 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4956, #4957, #4958, #4962, #4968, #5009, #5068 | condizione ridondante × 7 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #4959, #4970, #4985, #4992, #5005, #5027, #5037, #5053, #5066, #5073, #5077 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4963 `Al <- (Ba<=1, Mg<=0.2, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4988 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #5007, #5042 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4975 `Al <- (Ba<=1, K<=0.9, Na<=0, Si<=1.1, Type<=4) [RHS<=1.3]` | #5078, #5088, #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #5045 `Al <- (Ba<=1, K<=0.9, Na<=0, Type<=3) [RHS<=1.3]` | #4976, #4987, #5013 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5033 `Al <- (Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.3]` | #4978, #4993, #5016, #5031, #5089 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4980, #5015, #5018, #5020 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4983 `Al <- (Ba<=0, K<=0.9, Na<=0, Si<=1.5) [RHS<=1.3]` | #5055, #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4990 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5070 `Al <- (Ca<=1, Na<=0.1, Si<=0.4) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5026 `Al <- (Ca<=0, Na<=0.3, Type<=1) [RHS<=1.3]` | #4999, #5034, #5052, #5056, #5067, #5075, #5081 | condizione ridondante × 7 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #5038, #5062 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5003 `Al <- (Ba<=0, Ca<=0, Fe<=0, Si<=0.3, Type<=4) [RHS<=1.3]` | #5004, #5044, #5076 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5090 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5065 `Al <- (Ba<=0, K<=1.5, Mg<=0.6, Na<=0) [RHS<=1.3]` | #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5155 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #5094, #5131 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5113, #5114, #5121, #5123, #5142, #5146, #5176, #5181, #5187, #5232, #5244, #5250 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5120, #5144 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5124, #5125, #5143 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5202 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5104 `Al <- (Ca<=0, Mg<=1.5, Na<=1.2, Si<=0.3) [RHS<=1.2]` | #5110, #5122, #5126, #5184, #5224, #5226 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5107 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5108, #5200 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5111 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5219, #5248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5217 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5127, #5174, #5199 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5134, #5157, #5190, #5238, #5241 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189, #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5191 `Al <- (Ba<=0, ID<=15, K<=1.5, Na<=0.2) [RHS<=1.2]` | #5133, #5239 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5153 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5139 `Al <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #5201 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5154, #5162, #5185 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5193 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5195, #5209 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5159, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5234 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #5161, #5233 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5188 `Al <- (Ba<=0, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5163, #5164, #5203, #5206, #5208, #5237 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5180 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.2]` | #5182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5254, #5266, #5325, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5354, #5457 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5374, #5413, #5454, #5510 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5261, #5283, #5387, #5389, #5405 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5269 `Al <- (Ba<=0, Ca<=0, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5263, #5276, #5280, #5294, #5295, #5312, #5333, #5385, #5388, #5390, #5393, #5396, #5406, #5424, #5435, #5494, #5503, #5527 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 1.1 | #5434 `Al <- (ID<=15, K<=0.7, Si<=0.6, Type<=0) [RHS<=1.1]` | #5265, #5371, #5373, #5407, #5439, #5470 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5271 `Al <- (Ca<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=1.1]` | #5282, #5290, #5338, #5380, #5395, #5492, #5523 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5272 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5443, #5444, #5482, #5483, #5485, #5490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5522 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5346, #5377, #5379, #5422, #5462 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5487 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5298 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5426 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5411 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5310, #5509 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5355, #5370, #5469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5331, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5332, #5334, #5524 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5347, #5429 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5353 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5357 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.5, Type<=2) [RHS<=1.1]` | #5363, #5419, #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5392 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5386 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.1]` | #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5481 `Al <- (Ca<=5, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1.1]` | #5409, #5417, #5432, #5449, #5478, #5499, #5502 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5410, #5442, #5456, #5459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5452, #5453, #5475 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5493 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=1) [RHS<=1.1]` | #5486, #5491 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5530, #5800, #5808, #5842 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5531, #5556, #5600, #5685, #5750, #5812, #5818, #5841, #5862 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5651, #5652, #5695, #5696, #5731, #5769, #5770, #5789, #5790, #5865 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5535 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5536, #5650, #5683, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5613 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.7) [RHS<=1]` | #5537, #5604, #5656, #5784, #5891 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5801 `Al <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5680, #5681, #5682, #5690, #5760, #5798, #5825 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5644, #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5645, #5860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5545 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=0.3) [RHS<=1]` | #5570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5546 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #5578, #5614, #5620, #5621, #5836 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5548, #5552, #5593, #5608, #5679, #5730, #5754, #5759 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5684 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5587 `Al <- (Ca<=1, K<=0.5, Mg<=0, Na<=0.2) [RHS<=1]` | #5559, #5850 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5705 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5563, #5564, #5572, #5579, #5590, #5630, #5706, #5741, #5774, #5831, #5832, #5833, #5878, #5880 | condizione ridondante × 15 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5580 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=1]` | #5748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5595, #5693, #5694, #5752, #5762 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5675, #5678, #5722, #5726, #5757, #5799, #5811, #5824, #5861 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5648, #5658, #5816, #5872 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5727 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5615 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5826, #5827 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5796 `Al <- (Ca<=2, ID<=15, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #5617, #5619, #5673, #5677, #5689, #5797 | sbilanciata × 6 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5625 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5636 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.6) [RHS<=1]` | #5721 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5637, #5640, #5655, #5657, #5662, #5780, #5783, #5786 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5661 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5666, #5667, #5668, #5735, #5737, #5738, #5747, #5775, #5805 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5859 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #5670, #5671, #5672, #5739, #5740, #5807, #5838, #5881 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5828, #5851, #5853 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5849 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5765 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #5766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5767 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768, #5788 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5785 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5813 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #5871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5869 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5892 `Al <- (ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #5893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #6310 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6259 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6070 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5903, #5988, #6096, #6300 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6125 `Al <- (ID<=6, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #5906, #5909, #6126 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6140 `Al <- (ID<=4, K<=1.2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5908, #6088, #6257 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5960, #5994, #6038, #6102, #6210, #6346 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987, #6021, #6104, #6216 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6231 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5916, #5989 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5931, #5990, #6184 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #6100, #6194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5920 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #5956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #5922, #6366, #6381 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5923 `Al <- (ID<=15, Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #6199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6233 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5929, #6232 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6062 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6234 `Al <- (Ca<=1, ID<=9, K<=0.5, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #5933, #6235 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6180, #6185, #6203, #6208, #6224 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6130 `Al <- (ID<=7, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #5939, #6161, #6226, #6370 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940, #5952 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5947 `Al <- (Ca<=0, Mg<=1.5, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #5949, #5950, #5969, #6290, #6356, #6357, #6358 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5951 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6292, #6294 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6295 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6114, #6359, #6360 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5964 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5986, #6048, #6112, #6244 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6017, #6018, #6122, #6317 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #5967 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #6069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5971, #6349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6335 `Al <- (Ca<=1, ID<=15, Mg<=0, Si<=0.1) [RHS<=0.9]` | #5975, #6314 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5977 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #5980, #5982, #6113 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5983 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5984, #5985 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6240, #6277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6212 `Al <- (Ca<=1, ID<=12, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5995, #5999, #6222 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #5996, #6223 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #5997, #6225, #6236 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #6190, #6276, #6345 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6285, #6287, #6354 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6013 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6014 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #6015, #6312, #6313 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6019, #6020, #6201, #6239, #6318 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6219 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6031 `Al <- (K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #6039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6037, #6193 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6045 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #6041, #6309 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6059 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6056, #6057, #6064, #6175 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6083, #6172, #6173 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6165, #6367, #6369 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6072 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6074, #6080, #6170, #6255, #6258, #6371 | sbilanciata × 6 |
| RHS=Al, soglia 0.9 | #6073 `Al <- (Ca<=2, ID<=13, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6089, #6171 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6251, #6252 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6081, #6254 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6082 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6256, #6260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6091 `Al <- (Ba<=1, ID<=10, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6108 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #6191, #6228, #6278, #6296, #6340 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6245, #6284, #6286, #6388 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6133 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6181 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6150, #6166 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6162 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6182, #6189, #6217 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6167, #6188, #6218, #6372, #6373, #6387 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6241 `Al <- (K<=1.5, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6200, #6343 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6267 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6364, #6375 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6393, #6395, #6396 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6394 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6455, #6629 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6401, #6403, #6473, #6503, #6504, #6549, #6616, #6639, #6657, #6677, #6678, #6731 | condizione ridondante × 12 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6410, #6420, #6427, #6465, #6469, #6609 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6464, #6611 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6601, #6642 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6468, #6533 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6429, #6470, #6644 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6413 `Al <- (Ba<=0, K<=0, Na<=0, Si<=1.3) [RHS<=0.8]` | #6506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6451, #6694 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6415, #6450, #6567 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6418, #6598, #6607, #6643 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6479, #6525, #6543, #6544, #6588, #6630, #6682, #6683, #6728 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6709 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6439 `Al <- (Ca<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6443, #6462, #6716, #6744, #6746 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6542 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.9) [RHS<=0.8]` | #6446, #6574, #6627, #6653, #6662 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6447 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6491, #6566, #6620, #6623, #6698 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6521 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0.8]` | #6452, #6453, #6471, #6519, #6520, #6522 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6572, #6652 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6460 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.8]` | #6571, #6628, #6651 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6474 `Al <- (Ca<=2, K<=0, Mg<=1.5, Na<=0) [RHS<=0.8]` | #6524, #6565, #6622 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6477, #6502, #6617, #6672, #6693, #6737 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6669, #6688, #6733, #6743 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6680, #6690, #6735 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6673 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6569, #6640, #6686 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6492 `Al <- (K<=1.3, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6511, #6710 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6508 `Al <- (K<=0.3, Mg<=1.5, Si<=0, Type<=0) [RHS<=0.8]` | #6515, #6695, #6697, #6702 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6614 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6528, #6530, #6535, #6555 | sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6537 `Al <- (Ca<=1, ID<=15, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6580 `Al <- (ID<=9, K<=0, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #6539, #6681 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6541 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6551, #6705 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6553 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.1, Si<=1.5) [RHS<=0.8]` | #6656, #6664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6691 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6554, #6610, #6615 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6679 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.8]` | #6576, #6582 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6660 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6605 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #6659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6624 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6782, #6916, #7102 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6750 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #6780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6753 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6773, #6811 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6812 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6992 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6761, #6770, #6813 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6766, #6777, #6915, #7036 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #7004 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6771 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6921 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6772, #6775 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6900, #6913, #6929, #6965, #7114, #7119 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6922 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.7]` | #6788, #6975, #7049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6873, #7061 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6831, #6872, #6884 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6796, #6797, #6820, #6832, #6876, #6877, #6878, #6888, #6889 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6833 `Al <- (Ca<=2, ID<=15, Na<=0, Si<=0.7) [RHS<=0.7]` | #6803, #6847, #6852, #6940, #7104, #7127 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6850 `Al <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6805, #6810, #6906, #6987, #7107 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6815, #6879, #6970, #6971, #7042 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6968, #6974, #7013, #7031, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6814, #7100, #7101 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6883 `Al <- (Ba<=0, Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6885 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6865, #6866, #6890, #6891, #6949, #6950, #6976, #6977, #6978, #7008, #7020, #7032, #7072, #7128 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7018 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #6825, #7076 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7019, #7092, #7122 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7130 `Al <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6837, #6932, #7089 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7132 `Al <- (Ba<=1, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6838, #6844, #7082, #7086, #7090 | sbilanciata × 5 |
| RHS=Al, soglia 0.7 | #7080 `Al <- (ID<=1, K<=1.3, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6843, #7095, #7129 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6845 `Al <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6870, #6985, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6849 `Al <- (K<=0, Mg<=0, Na<=0.1, Si<=0.7, Type<=0) [RHS<=0.7]` | #6894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7084 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7077 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6854, #6963 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6868 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.3) [RHS<=0.7]` | #6869, #7124 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7046 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0, Na<=0.2) [RHS<=0.7]` | #6875, #6951 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6880, #7098 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6892 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6920, #6986 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7005 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6896, #6912, #7001 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6930, #6994 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6982 `Al <- (ID<=3, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #6898 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6899, #6928, #6993 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6904 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6908, #6999 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6910 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6924 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6934 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #7022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6941 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6979, #7025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6980 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7023, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7034 `Al <- (Ca<=1, ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #7096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7144, #7145, #7147, #7153, #7161, #7236, #7248, #7252, #7309, #7376, #7412 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7180 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #7146, #7150, #7184, #7235, #7254, #7255, #7259, #7260, #7349, #7389, #7401, #7413, #7424, #7472, #7515, #7533 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #7148 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7214 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7160, #7245 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7208, #7224, #7362, #7519 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7210, #7263, #7270, #7368 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7174 `Al <- (ID<=2, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #7355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7220 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #7179, #7383, #7473, #7506, #7550, #7554 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7185, #7187, #7354, #7356, #7359, #7452, #7479, #7481, #7528 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261, #7274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7327, #7360, #7461 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7382, #7406, #7539 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7404 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7240, #7243, #7410 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7241, #7292, #7298, #7403, #7426, #7434 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7436, #7441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7249 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=1.4, Si<=0.4) [RHS<=0.6]` | #7388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7278 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7287 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7374, #7409, #7537 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7499 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7293, #7370, #7422, #7427, #7540 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7294 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7430 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7297 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #7303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7301, #7440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7302, #7330, #7432, #7503 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7304 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.6]` | #7408, #7416, #7417, #7421, #7443, #7543 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7307 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #7373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7313 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #7380, #7407, #7415, #7482, #7511, #7542 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7364 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7361, #7465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7369, #7541 | sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #7527 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7375, #7553 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7496 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7378, #7379 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7423 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #7532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7435, #7520 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7453 `Al <- (ID<=4, K<=0, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #7463, #7464 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7493 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7564 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #7792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7731 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7568, #7598, #7768 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7665 `Al <- (Ba<=0, ID<=1, K<=0, Na<=0.9, Si<=0.6) [RHS<=0.5]` | #7571, #7733, #7766, #7784, #7843, #7888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7669 `Al <- (Ba<=0, ID<=14, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #7576, #7577, #7670, #7711, #7878 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7716 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #7589, #7590, #7594, #7597, #7641, #7642, #7646, #7654, #7674, #7754, #7762, #7818, #7828 | condizione ridondante × 13 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7645, #7841 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7617 `Al <- (Ca<=2, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #7628, #7811, #7814, #7857, #7859 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7806, #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7629 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #7807, #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7631 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7819, #7865 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7746 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #7651, #7652, #7673, #7742, #7743, #7756, #7820 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7653 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #7660, #7718, #7745, #7750, #7751, #7824 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7662, #7714, #7744, #7759, #7803, #7822 | condizione ridondante × 6 |
| RHS=Al, soglia 0.5 | #7668 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7767, #7790 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7757 `Al <- (ID<=1, K<=1.3, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7671, #7672, #7734, #7780, #7821, #7866, #7873, #7874, #7889 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7687 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #7702, #7706, #7707, #7710, #7712, #7720, #7763, #7772, #7773, #7786, #7833, #7846, #7876, #7880 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7705 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #7771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7770 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7779 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.4, Si<=0.4) [RHS<=0.5]` | #7783, #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7813 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7849 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #7869, #7890 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035, #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7913 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.4]` | #8041, #8054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7929 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #7926, #7946, #7947, #8015, #8043, #8053 | condizione ridondante × 6 |
| RHS=Al, soglia 0.4 | #7932 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7970 `Al <- (Ba<=0, ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.4]` | #8002, #8010, #8014, #8089 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #8062 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #8007 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #8033 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #8046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8094 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #8129, #8135, #8136 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8127 `Al <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0.3]` | #8108, #8138, #8154 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8254, #8531, #8549 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8255, #8257, #8474, #8607 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8591 `Si <- (Al<=0.1, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8259, #8345 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8261, #8262, #8298, #8299, #8300, #8303, #8363, #8364, #8370, #8371, #8383, #8426, #8428, #8469, #8529, #8553, #8596, #8610 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8561 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8266, #8271, #8277, #8278, #8306, #8360, #8392, #8393, #8394, #8399, #8401, #8413, #8416, #8419, #8420, #8421, #8422, #8436, #8437, #8438, #8440, #8441, #8457, #8481, #8486, #8487, #8502, #8543, #8544, #8554, #8555, #8556, #8557, #8562, #8576, #8586, #8606 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.5 | #8378 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.5) [RHS<=1.5]` | #8275, #8336, #8339, #8340, #8506, #8524, #8547, #8643 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8281, #8287, #8414, #8477, #8479, #8494 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8282 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8492, #8538, #8567, #8568, #8623 | condizione ridondante × 8 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8286, #8418, #8443, #8579, #8580, #8581, #8602, #8603, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8572, #8638 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8291, #8295, #8337, #8376, #8377, #8409, #8518, #8527, #8635 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8641 `Si <- (Ca<=3, K<=0, Mg<=0.2, Type<=0) [RHS<=1.5]` | #8296 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8301 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8642 `Si <- (Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.5]` | #8302, #8514, #8516 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310, #8331 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8464, #8467 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8319, #8328, #8503, #8525 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519, #8637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8456 `Si <- (Al<=0.1, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8332, #8362, #8398, #8400, #8405, #8470, #8501, #8608, #8612 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8389, #8550, #8551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8347 `Si <- (Ca<=3, ID<=6, K<=0, Mg<=0.4) [RHS<=1.5]` | #8408 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8356 `Si <- (Ca<=1, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8507 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505, #8511 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8532 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8366 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368, #8395, #8402 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369, #8404 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8386, #8390, #8552 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8396 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8423 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8425, #8432, #8571, #8636 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8482, #8653 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8496 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8448 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8574 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1.5]` | #8449, #8575, #8577 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8495, #8537, #8573, #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8582, #8588 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8472 `Si <- (Al<=0.2, Ba<=2, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8465, #8570 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8473, #8558 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8626 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8508 `Si <- (Ca<=1, K<=0.7, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8521 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8535 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8536, #8542, #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8566 `Si <- (Al<=0.3, Ba<=2, ID<=4, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8583, #8624 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8654 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.6, Na<=1) [RHS<=1.5]` | #8655, #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660, #8729, #8789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664, #8764, #8851 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8882 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.9) [RHS<=1.4]` | #8663, #8666, #8673, #8676, #8677, #8678, #8679, #8680, #8711, #8718, #8721, #8722, #8749, #8796, #8804, #8806, #8824, #8883 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8669 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8672, #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8846 `Si <- (Al<=1.3, Ca<=0, K<=0, Na<=0.4) [RHS<=1.4]` | #8681, #8695, #8697, #8714, #8723, #8768, #8829, #8848, #8859, #8860 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8684 `Si <- (Al<=0.2, Ca<=4, ID<=9, K<=0, Mg<=0.4) [RHS<=1.4]` | #8856 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8797 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8685 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8696, #8861, #8901, #8903 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8713 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6) [RHS<=1.4]` | #8698, #8701, #8702, #8705, #8752, #8770, #8828 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8827 `Si <- (Ca<=1, K<=0.1, Mg<=0.2, Na<=0.4, Type<=3) [RHS<=1.4]` | #8706, #8731 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8822 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8758 `Si <- (Al<=0, Ca<=2, K<=0, Mg<=0.6) [RHS<=1.4]` | #8709, #8710, #8715, #8725, #8733, #8734, #8735, #8736, #8759, #8760, #8785, #8788, #8849 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8727, #8732 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8728, #8753, #8775, #8816, #8825, #8852, #8853, #8864, #8865, #8880, #8892, #8912, #8914, #8915 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8836 `Si <- (K<=0, Mg<=0.4, Na<=0.4, Type<=3) [RHS<=1.4]` | #8730, #8742, #8773, #8780, #8837, #8845 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8741, #8890 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8744 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=1.5, Na<=0.7, Type<=0) [RHS<=1.4]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8751, #8807, #8881 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772, #8843, #8873 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8886 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8786 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8819 `Si <- (K<=0.1, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8795, #8887 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858, #8870, #8871 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8893 `Si <- (Al<=0.5, Ca<=0, Fe<=0, K<=0.7, Na<=0.2) [RHS<=1.4]` | #8894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9321 `Si <- (Ca<=0, ID<=4, Na<=0.5) [RHS<=1.3]` | #8918, #8932, #8934, #8947, #8948, #8994, #9009, #9038, #9049, #9050, #9056, #9058, #9062, #9081, #9082, #9086, #9087, #9090, #9091, #9101, #9102, #9129, #9144, #9145, #9150, #9151, #9152, #9164, #9211, #9213, #9216, #9253, #9254, #9256, #9281, #9282, #9297, #9306, #9307, #9311, #9312, #9317 | condizione ridondante × 42 |
| RHS=Si, soglia 1.3 | #8919 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.3]` | #9227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9262 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9285 `Si <- (Al<=0.4, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #8926, #9033, #9040, #9041, #9043, #9044, #9283 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8929, #8975, #9027, #9078, #9107, #9134, #9284, #9286 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9267 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=1.3]` | #8931, #9077, #9291 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8977, #8980, #8983, #8984, #8985, #9000, #9010, #9052, #9180, #9183, #9186, #9187, #9240, #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9203 `Si <- (Ca<=0, K<=0, Na<=0.4, Type<=3) [RHS<=1.3]` | #8945, #8953, #8982, #8991, #8999, #9035, #9179, #9244, #9245 | condizione ridondante × 9 |
| RHS=Si, soglia 1.3 | #8951 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8954 `Si <- (Al<=1, Ca<=1, K<=0, Na<=0.2, Type<=3) [RHS<=1.3]` | #9002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8955 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8960, #8974, #9093, #9094, #9167, #9234 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9236, #9237, #9257 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8969 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #8986, #8988, #9031, #9039, #9125, #9175, #9226 | condizione ridondante × 7 |
| RHS=Si, soglia 1.3 | #8995 `Si <- (Al<=0, Ca<=1, K<=0, Mg<=1.3, Na<=0.6) [RHS<=1.3]` | #8996, #9007, #9008, #9034, #9042, #9198 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9287 `Si <- (Al<=0.1, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #8998, #9127, #9250 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003, #9243, #9246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9097, #9228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9028, #9105, #9113, #9114, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9191 `Si <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=1.3]` | #9024, #9054, #9073, #9184 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9135, #9292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032, #9271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9120, #9224 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9059, #9063, #9142, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209, #9313 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #9210 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9133 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9252 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9140, #9141 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9235, #9251, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9193, #9201, #9275 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9194 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9272 `Si <- (Al<=0.5, Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9273, #9274 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9326, #9340, #9397, #9437, #9643, #9730, #9770 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #9520 `Si <- (Al<=0.1, Ca<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9327, #9343, #9347, #9378, #9420, #9592, #9681 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9329, #9428 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9575, #9608, #9700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9334, #9441, #9456, #9613, #9694, #9696 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9403 `Si <- (Al<=1.1, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9337, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9641 `Si <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9336, #9368, #9409, #9419, #9515, #9523, #9644, #9702 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9516, #9755 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9359 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383, #9598, #9619, #9749 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470, #9542 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9601 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9374, #9625, #9707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9375, #9657 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9379, #9385, #9457, #9483, #9484, #9488, #9489, #9547, #9554, #9559, #9597, #9604, #9637, #9651, #9655, #9752, #9754, #9758, #9760 | condizione ridondante × 19 |
| RHS=Si, soglia 1.2 | #9381 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9423, #9602, #9603 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9424 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9595, #9684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9478 `Si <- (Al<=0, K<=0, Mg<=0.2, Na<=0.8) [RHS<=1.2]` | #9393, #9394, #9429, #9627, #9628 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9400 `Si <- (Ca<=3, ID<=2, K<=0, Mg<=0.4) [RHS<=1.2]` | #9510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9527, #9660 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9462, #9513, #9590, #9614, #9636, #9695, #9698, #9763 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9438, #9468 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9416, #9469, #9475, #9606 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9771 `Si <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=1.2]` | #9417, #9577, #9631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9427, #9430, #9472, #9473, #9474, #9522 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9620 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9431, #9432, #9433 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9573 `Si <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9439 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440, #9662 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9704 `Si <- (Al<=0.2, Ba<=0, K<=0.4, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9661, #9678, #9693, #9697 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9506, #9514, #9576, #9737, #9747 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9508 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9505, #9612 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9583 `Si <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9526, #9528, #9579, #9584 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9530 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9529, #9543, #9580, #9591 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9581 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9533, #9675 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9541 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9550 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.4) [RHS<=1.2]` | #9561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9564, #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9582 `Si <- (Al<=0.4, ID<=5, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676, #9689, #9761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626, #9706 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9778, #9780, #9781, #9790, #9800, #9802, #9814, #9824, #9839, #9840, #9845, #9846, #9849, #9856, #9898, #9958, #9969, #10000, #10047, #10064, #10066, #10094, #10096, #10097, #10099, #10100, #10101, #10106 | condizione ridondante × 28 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9792, #9870, #9896, #9911, #9964, #9966, #9967, #10002, #10028, #10029 | condizione ridondante × 11 |
| RHS=Si, soglia 1.1 | #9785 `Si <- (Al<=0.4, Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #10037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10034 `Si <- (Al<=0.2, K<=0.4, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9787, #9878 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9863 `Si <- (Al<=1.1, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9796, #9931, #9935, #9940, #10016 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9891, #9892, #9901, #9941, #9942, #9950, #9951, #9957, #9995, #9996, #10018, #10021, #10024, #10057, #10072, #10076, #10077, #10103, #10105 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9909 `Si <- (Al<=0, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9813, #9853, #9854, #9855, #9885, #9913, #10027, #10049 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9973 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.3, Na<=0.7) [RHS<=1.1]` | #9830 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #9880, #9998, #10052, #10084 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #10093 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9861 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.3) [RHS<=1.1]` | #9917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874, #9893, #10082 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9883, #9907, #9914 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9894, #9910, #9955, #10010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9924, #9930, #10043 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9915, #9960, #10008 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9918 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #10044 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #10081 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9938 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10023 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10004, #10032 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10030 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085, #10086 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10079 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #10055 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10126, #10157, #10178, #10248, #10389, #10436, #10437, #10439 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10110, #10116, #10134, #10147, #10179, #10194, #10198, #10254, #10257, #10275, #10392, #10409, #10564 | condizione ridondante × 13 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10404, #10415 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10119, #10244, #10345, #10350, #10405, #10406, #10410, #10490, #10493 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10130 `Si <- (Ca<=0, ID<=4, K<=0.3, Na<=0.4) [RHS<=1]` | #10123, #10132, #10215, #10216, #10221, #10222, #10225, #10226, #10228, #10231, #10235, #10236, #10237, #10243, #10279, #10286, #10287, #10294, #10296, #10298, #10337, #10340, #10352, #10355, #10357, #10360, #10416, #10420, #10424, #10430, #10432, #10447, #10449, #10450, #10452, #10458, #10472, #10475, #10476, #10478, #10480, #10481, #10483, #10485, #10486, #10508, #10517, #10520, #10522, #10523, #10525, #10528 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10292 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10173, #10177, #10276, #10531 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10191, #10273, #10274, #10491 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10140, #10142, #10143, #10145, #10180, #10208, #10213, #10267, #10269, #10270, #10335, #10363, #10364, #10365, #10387, #10388, #10454, #10455, #10457, #10488, #10519, #10545, #10546, #10560 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10169 `Si <- (ID<=1, K<=1.5, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10151, #10209, #10380, #10390 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10153 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10181, #10391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10354, #10516 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10555 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10196, #10558 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10201 `Si <- (Al<=0.2, Ca<=3, ID<=3, K<=0, Mg<=0.3) [RHS<=1]` | #10234, #10329, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10204, #10348, #10358, #10361 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10349 `Si <- (K<=0.1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10259, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10281 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1]` | #10322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10489, #10512 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10403, #10422, #10496 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10402 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #10408, #10431 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10445 `Si <- (Al<=0, Ca<=2, K<=0, Na<=0.3) [RHS<=1]` | #10553, #10556 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10605, #10671 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10601, #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10584, #10603 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10596, #10597, #10598, #10610, #10611, #10659, #10661, #10712, #10713, #10723, #10740, #10763, #10766, #10779, #10820 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Si, soglia 0.9 | #10769 `Si <- (Al<=1.2, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10593, #10604, #10762 | sbilanciata × 3 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10865 `Si <- (Al<=0, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0.9]` | #10616, #10706, #10869, #10870 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10676 `Si <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.4) [RHS<=0.9]` | #10627, #10628, #10632, #10642, #10643, #10646, #10648, #10649, #10650, #10653, #10654, #10655, #10656, #10678, #10695, #10750, #10751, #10805, #10810, #10819, #10823, #10824, #10825, #10826 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10657, #10836, #10872 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10698, #10699, #10782, #10790, #10794, #10806, #10812, #10829, #10837, #10838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10754, #10791, #10830 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10716 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10787 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #10832 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11102 `Si <- (ID<=5, K<=0.3, Na<=0) [RHS<=0.8]` | #10886, #10905, #10911, #10912, #10915, #10921, #11080, #11092, #11103, #11202 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11219 `Si <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.8]` | #10887, #10917 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10981 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #10899, #10902, #10927, #10930, #10932, #10942, #10991, #11039, #11046, #11098, #11134, #11136, #11137, #11139, #11170, #11174 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10988 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.3, Na<=0.3) [RHS<=0.8]` | #10944, #11022, #11030, #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10945 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10952, #10953, #10956, #11058, #11061, #11118, #11119, #11120, #11121, #11122, #11138, #11157 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.8 | #10946 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11013, #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10947 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11212 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #10949, #11099 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11024 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10950, #10989, #11031 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #10955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #11125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10959, #11065 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11016, #11063, #11165 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11206 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11209, #11211 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11113 `Si <- (Al<=0.4, Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11123 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11225, #11248, #11250, #11275, #11289, #11304, #11305, #11309, #11311, #11317 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11228 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #11233, #11249, #11259, #11264, #11274, #11277, #11316 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #11273 `Si <- (Ba<=0, Ca<=1, ID<=2, K<=0, Na<=0.2) [RHS<=0.7]` | #11258, #11314, #11315 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11332, #11333, #11335, #11339, #11340, #11341, #11342, #11343, #11344, #11345, #11346, #11347, #11348, #11350, #11354, #11355, #11356, #11359, #11363, #11365, #11367, #11369, #11379, #11387, #11388, #11390, #11392, #11393, #11396, #11402, #11404, #11407, #11409, #11410 | condizione ridondante × 34 |
| RHS=Si, soglia 0.6 | #11384 `Si <- (ID<=1, K<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11325, #11330 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11373, #11374 | condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #11428 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #11415, #11421, #11429, #11432, #11445, #11461, #11468, #11469, #11470, #11481, #11492, #11495, #11508, #11511 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11463, #11482, #11498 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #11549 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0) [RHS<=0.4]` | #11524, #11528, #11529, #11533, #11537, #11538, #11539, #11544, #11545, #11546, #11555, #11562 | condizione ridondante × 12 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11677 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11658 `K <- (Al<=1.1, Ca<=3, Na<=0.1, Type<=1) [RHS<=1.5]` | #11610 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11620 `K <- (Ba<=1, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11619 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11621 `K <- (Ba<=1, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11662 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664, #11667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11666 `K <- (Al<=1.1, Ba<=0, Na<=0) [RHS<=1.5]` | #11626, #11627, #11668 | sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11665 `K <- (Al<=0.4, Ba<=0, Na<=0.1) [RHS<=1.5]` | #11628, #11629, #11642 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11630 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11644 `K <- (Al<=0.8, Ba<=1, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11635 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11673 `K <- (Al<=0.5, Ca<=4, ID<=4) [RHS<=1.5]` | #11634, #11646 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11636 `K <- (Al<=1, Ba<=1, Ca<=4, Fe<=0, ID<=4) [RHS<=1.5]` | #11637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11656 `K <- (Al<=0.2, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11657, #11663 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #11849 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11693, #11782 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11870, #11980, #11993 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11900 `K <- (Al<=1, ID<=1) [RHS<=1.4]` | #11695, #11711, #11841, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11696, #11996, #12185 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11954, #12010 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11969 `K <- (Ca<=2, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=1.4]` | #11699, #12055 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11700, #11701, #11702, #12048 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12161 `K <- (Al<=0.6, Mg<=0.4, Na<=0.5, Si<=1) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12094 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.5) [RHS<=1.4]` | #11704, #12169 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11706, #11866 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #11961, #12177 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11995 `K <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=1.4]` | #11716 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11717, #11794, #11972, #11983, #12171, #12187 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11925 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11829, #12047, #12074 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12110 `K <- (Ca<=3, Si<=0.1, Type<=1) [RHS<=1.4]` | #11721, #12019 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12023 `K <- (Ca<=2, Na<=0.9, Si<=1.5, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753, #11772, #11773, #12044, #12046 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11724, #11807, #11906 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11888 `K <- (Ba<=1, Ca<=2, ID<=13, Na<=1.5, Type<=0) [RHS<=1.4]` | #11725, #11889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11730 `K <- (Ba<=1, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12086 `K <- (Ca<=2, ID<=15, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11731, #12005 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11732 `K <- (Ba<=1, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11826, #12029 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #12089 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11737 `K <- (Al<=1.1, Ba<=1, ID<=7, Na<=0.1) [RHS<=1.4]` | #11998, #12032 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11742 `K <- (Ca<=2, Mg<=1.5, Na<=0.9, Si<=1.2) [RHS<=1.4]` | #11739, #11745, #11774, #12028, #12054 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12149 `K <- (Al<=1.5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #11743, #11746 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11747 `K <- (Ca<=5, Mg<=0.1, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #12150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12098, #12104, #12155 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11752 `K <- (Al<=0.7, Ca<=3, Mg<=1.3, Si<=1, Type<=3) [RHS<=1.4]` | #12045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12134 `K <- (Ba<=1, Ca<=2, Si<=1.4, Type<=0) [RHS<=1.4]` | #11754, #11971, #12016, #12017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11755 `K <- (Al<=0, Ca<=2, Si<=1.5) [RHS<=1.4]` | #11820, #11943 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #12136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11760, #12068, #12117 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #12082, #12152 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #12050, #12157 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11771, #11823, #12031 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11775, #12043 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11777 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.2, Type<=0) [RHS<=1.4]` | #11929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11850, #11930, #11931 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11779 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.3, Type<=0) [RHS<=1.4]` | #11868, #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11780 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #12126 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11783, #11933, #11934, #11935 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11786 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #12009, #12172 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11788 `K <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11902, #11962 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #12083, #12170 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11791 `K <- (Al<=0.9, ID<=15, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12123 `K <- (Al<=0.8, Ba<=1, Ca<=4, ID<=3) [RHS<=1.4]` | #11795, #11869 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12183 `K <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.4]` | #11796, #12124 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11799 `K <- (Al<=0.6, Ba<=1, ID<=7, Mg<=0.9) [RHS<=1.4]` | #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12000 `K <- (Al<=0.7, Ca<=4, ID<=3) [RHS<=1.4]` | #11800, #11871 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12001 `K <- (Al<=0.3, Ca<=4, ID<=4) [RHS<=1.4]` | #11801, #11873 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11805 `K <- (Al<=1.1, Ba<=1, Fe<=0, ID<=4, Na<=0.3) [RHS<=1.4]` | #11848, #11938 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11810, #11882, #11911 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812, #12140 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11814 `K <- (Al<=0.5, Ca<=2, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11819, #11886, #12167 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11815 `K <- (Al<=1.3, Ca<=2, Na<=0.9, Si<=1.2) [RHS<=1.4]` | #11816, #11887 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11818 `K <- (Al<=0.3, Ca<=2, Na<=1, Si<=1.4) [RHS<=1.4]` | #12021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11821, #11896 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11947 `K <- (Al<=0.5, Ca<=1, Na<=0.9, Type<=3) [RHS<=1.4]` | #11822, #11941, #11946, #11949, #11953, #12091 | sbilanciata × 6 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11824, #12027, #12072, #12141 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11846 `K <- (Ca<=2, ID<=15, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11845, #11878, #12008 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #12006, #12007 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11830, #12057, #12063, #12064, #12075, #12076, #12116 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12060 `K <- (Al<=0.4, Mg<=0.7, Na<=0.9, Type<=4) [RHS<=1.4]` | #11832, #11833, #12079 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12115 `K <- (Mg<=0.7, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1.4]` | #11834, #12049, #12053, #12114 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12163 `K <- (Al<=0.4, Mg<=0.7, Na<=0.5, Si<=1.5) [RHS<=1.4]` | #11835, #12093, #12164 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11959 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11862, #11884, #11991 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11855, #11940, #11944, #11951, #12081, #12158 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11879, #11912, #11978 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #11872, #12132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11880 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11881, #11960, #12084, #12085, #12127 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11885 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12181 `K <- (Ca<=2, ID<=5, Na<=0.6) [RHS<=1.4]` | #11908 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11919 `K <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #12022, #12135 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11920 `K <- (Al<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12059, #12069, #12113 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11926 `K <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=1.4]` | #11950, #11964, #12056 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #12165 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11957 `K <- (Al<=1.1, Ca<=2, Na<=0) [RHS<=1.4]` | #11968 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11974 `K <- (Al<=0.5, Ca<=2, Mg<=1.4, Type<=1) [RHS<=1.4]` | #11976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11977 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #12186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11985 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12180 `K <- (Al<=0.1, Na<=0) [RHS<=1.4]` | #12013, #12014 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12035 `K <- (Ba<=1, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.4]` | #12033, #12036 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12120 `K <- (Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=1.4]` | #12051 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12066 `K <- (Al<=1.1, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=1.4]` | #12122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12067 `K <- (Al<=1, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=1.4]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12070 `K <- (Al<=1, Mg<=0.4, Na<=0, Type<=5) [RHS<=1.4]` | #12100, #12162 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12130 `K <- (Al<=0.5, Ca<=2, ID<=15, Mg<=1.4) [RHS<=1.4]` | #12073, #12129 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12080 `K <- (Al<=0.6, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=1.4]` | #12077, #12078 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12151 `K <- (Al<=0.4, Mg<=0.1, Na<=1, Si<=1.5) [RHS<=1.4]` | #12097, #12102 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12105 `K <- (Al<=0.5, Ca<=6, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12121 `K <- (Mg<=0.7, Na<=0.1, Si<=1.5, Type<=3) [RHS<=1.4]` | #12166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12176 `K <- (ID<=7, Na<=0.3, Si<=0.2) [RHS<=1.4]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12191 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12196, #12204 | condizione ridondante × 2 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12278 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12248 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12247, #12263 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.2 | #12216 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #12217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12221 `K <- (Al<=0.5, Mg<=1.2, Si<=0) [RHS<=1.2]` | #12223, #12244, #12275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12261, #12266, #12267, #12274 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12228 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1.3) [RHS<=1.2]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12257, #12273 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12254 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12411 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12312 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=1.1]` | #12281, #12311, #12329, #12375, #12384 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12300, #12334, #12335, #12358, #12395 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12288 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.1]` | #12370 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12328, #12437 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12421 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320, #12321 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12295, #12296, #12324 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12299 `K <- (Ba<=0, Mg<=1.3, Na<=0.8, Si<=1.3, Type<=2) [RHS<=1.1]` | #12307, #12385, #12392, #12416 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12305 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.1]` | #12301, #12306, #12393, #12410 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12391, #12394, #12397, #12433 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12406 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12314, #12341, #12441, #12450 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12448 `K <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12318, #12443, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12323 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12330 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12331, #12361, #12369 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12337, #12365, #12367, #12377, #12414, #12415 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12342 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12344, #12408, #12409 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12423 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12371, #12436 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12360 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12376 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6) [RHS<=1.1]` | #12398, #12417 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12426 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12479 `K <- (Ba<=0, Ca<=4, ID<=15, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12456, #12480, #12650, #12682, #12689 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12457, #12469, #12470, #12476, #12485, #12513, #12554, #12614, #12615, #12673 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 1 | #12605 `K <- (Ba<=0, Ca<=6, Mg<=0.5, Na<=1.5, Si<=0.7) [RHS<=1]` | #12458 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12623 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1.3, Type<=3) [RHS<=1]` | #12459, #12460 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12461, #12500, #12632 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12462, #12478, #12519, #12646, #12676 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #12464 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Type<=0) [RHS<=1]` | #12506, #12596 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12507 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12561, #12641, #12643, #12701 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12467, #12514, #12533, #12534, #12622, #12666, #12667, #12715 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12551, #12552, #12553, #12563, #12616, #12637 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483, #12558 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12575 `K <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1]` | #12477, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12694, #12705 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12611 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12484, #12516, #12537, #12555, #12671, #12675, #12696 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12486, #12562, #12679, #12681 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12528, #12529 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12703, #12704 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12491 `K <- (Al<=1.2, Ca<=0, Si<=1.3) [RHS<=1]` | #12720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12492 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12493 `K <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.4, Type<=1) [RHS<=1]` | #12633 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12494, #12599, #12683 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12509, #12510 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12628 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12501 `K <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1]` | #12587, #12588, #12598, #12600, #12635 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12631, #12634 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12508 `K <- (Al<=1.5, Ba<=0, Ca<=1, Mg<=0.7, Type<=1) [RHS<=1]` | #12535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12522 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.3) [RHS<=1]` | #12609, #12639, #12640, #12698, #12699 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12642, #12644, #12677, #12680 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12624 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1.3, Type<=5) [RHS<=1]` | #12526, #12540, #12619, #12625, #12687, #12688 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12690 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.4) [RHS<=1]` | #12536, #12662 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12538 `K <- (Al<=1.4, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #12539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12693, #12724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12544 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=1]` | #12543, #12656, #12658 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12545 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1]` | #12597, #12651, #12653, #12654 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12547, #12620, #12652, #12655, #12684 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12695 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12565 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12697 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12559 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=1, Type<=1) [RHS<=1]` | #12608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12560, #12577, #12578, #12706 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12585, #12594, #12621 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12592, #12603 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12593 `K <- (Al<=1.5, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.2) [RHS<=1]` | #12606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12657 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12607 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3, Na<=1.4) [RHS<=1]` | #12610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12647, #12648, #12649 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12668 `K <- (Al<=0.3, Ca<=1, Si<=1.5, Type<=4) [RHS<=1]` | #12691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12965, #12970 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12908 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12751, #12755, #12759, #12801, #12830, #12831, #12832, #12834, #12844, #12845, #12904, #12905, #12906, #12945, #12950, #12990, #12999, #13001, #13002, #13015, #13016 | condizione ridondante × 25; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12899 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #12729, #12895, #12933, #12975 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12821 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=3) [RHS<=0.9]` | #12731, #12800, #12819, #12871, #12897, #12974 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12894 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=0.9]` | #12732, #12744, #12877, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12778 `K <- (Al<=1.2, Ba<=0, Ca<=1, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12733 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12925 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=14, Si<=1) [RHS<=0.9]` | #12737, #12926 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12941 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #13019 `K <- (Ca<=0, Na<=0.6, Si<=1.4) [RHS<=0.9]` | #12740, #12785, #12953 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12889 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1.3, Na<=1.2) [RHS<=0.9]` | #12741, #12971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12752 `K <- (Ba<=2, Ca<=1, Na<=0.8, Type<=1) [RHS<=0.9]` | #12750, #12760, #12762, #12903 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12884, #12885, #12910, #12912, #12957, #13008 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12763 `K <- (Al<=0.5, Ca<=0, Si<=1.3) [RHS<=0.9]` | #12756, #12758, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12938, #12954, #12986, #13000, #13018 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.9 | #12849 `K <- (Al<=1.2, Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12836, #12838, #12839, #12841, #12944, #12947, #12955, #12958, #12961, #12977, #12982, #12992, #12996 | sbilanciata × 10; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12942, #13009 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12767, #12867, #12870, #12872, #12873, #12918, #12919 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #12993 `K <- (Ba<=1, Ca<=1, Na<=0.8, Si<=1) [RHS<=0.9]` | #12772, #12797, #12799, #12802, #12804, #12809, #12813, #12827, #12829, #12835, #12837, #12843, #12946, #12948, #12952, #12988, #12991, #13014, #13017 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12775 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12776 `K <- (Ba<=1, Ca<=1, ID<=14, Si<=0.9) [RHS<=0.9]` | #12794, #12826, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13013 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.9]` | #12779, #12987, #13012 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12780, #12880, #12881, #12916, #12917 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12783, #12810, #12811 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12846 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Type<=1) [RHS<=0.9]` | #12792, #12847, #12924 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12855, #12858 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12796 `K <- (Ca<=1, ID<=15, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #12859, #12984 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12865, #12866, #12898, #12901, #12979 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12812, #12822, #12935, #12936, #12937, #12976 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12816 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.2, Type<=1) [RHS<=0.9]` | #12818, #12931 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12932 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12962 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12951, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12842, #12994 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12981 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=1) [RHS<=0.9]` | #12848, #12956 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12969 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Si<=1.1) [RHS<=0.9]` | #12850, #12851, #12964 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12852 `K <- (Al<=0.5, Ca<=0, ID<=15, Na<=1.4) [RHS<=0.9]` | #12857, #12985 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12853 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1) [RHS<=0.9]` | #12854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12868 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12890 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=1.3, Na<=1) [RHS<=0.9]` | #12921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12922 `K <- (Al<=0.5, Ba<=0, Ca<=2, ID<=15, Na<=1) [RHS<=0.9]` | #12923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13007 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13452, #13453, #13484, #13485, #13495 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13253, #13259 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13152 `K <- (Al<=0.8, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13028, #13053, #13085, #13254, #13423, #13493, #13524, #13525 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13029 `K <- (Ba<=0, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13256 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13151, #13243, #13247, #13290, #13337, #13425, #13545 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13187, #13190, #13191, #13192, #13307, #13317 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13072, #13324 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272, #13365 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13497 `K <- (Al<=1.4, Ba<=0, Mg<=1.3, Na<=0.2, Si<=0.7, Type<=3) [RHS<=0.8]` | #13037, #13042, #13500 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13276 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13039, #13070, #13073, #13091, #13128, #13210, #13215, #13299, #13300, #13313, #13315, #13363, #13383, #13499 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13404 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #13040, #13498 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13216, #13367, #13370, #13458 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13188, #13212, #13371 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13064, #13065, #13150, #13289, #13335, #13336, #13451 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13047 `K <- (Al<=0.4, Ba<=0, ID<=14, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13342 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13056, #13232, #13255, #13339, #13424, #13494 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13059, #13088, #13388, #13422, #13509, #13510, #13537 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13527 `K <- (Ca<=1, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13060, #13061, #13346, #13528 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13062, #13227, #13345 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13063, #13143, #13182, #13226, #13532 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13553 `K <- (Al<=0.5, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13066, #13228, #13559 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13067 `K <- (Al<=1.1, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #13196, #13415 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13376 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13222 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #13076, #13134, #13211 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517, #13536 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13368, #13386, #13420 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13263, #13573 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13340, #13413, #13574 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13391 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13099, #13102, #13511, #13512, #13563, #13564 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13100 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.8]` | #13514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13249 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13567 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13390 `K <- (Ca<=1, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13137, #13348, #13399 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13295 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13305 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=0.8, Si<=1) [RHS<=0.8]` | #13114, #13306, #13353 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13115 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3, Type<=2) [RHS<=0.8]` | #13298, #13355 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13116 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #13496 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13140 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.4, Type<=0) [RHS<=0.8]` | #13117, #13141, #13351 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13125 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=1, Type<=0) [RHS<=0.8]` | #13118, #13127 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13560 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13219 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #13120, #13132, #13221, #13308, #13459, #13462, #13501 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13126 `K <- (Ba<=0, Mg<=0.2, Na<=1.2, Si<=1, Type<=2) [RHS<=0.8]` | #13121, #13310 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13205 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=0.8]` | #13122, #13130, #13502 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359, #13364 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13323 `K <- (Al<=1.5, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13131, #13352 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13136, #13194, #13195 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13142, #13239, #13402, #13411 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13146 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.5) [RHS<=0.8]` | #13257, #13483 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13448 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13164, #13437, #13438 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13544, #13548 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13163, #13285, #13582, #13583 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13165, #13417 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13327 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=1.3) [RHS<=0.8]` | #13166, #13330, #13468 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13174, #13236, #13408 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13172 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13470, #13518 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13552 `K <- (Al<=0.4, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.8]` | #13175, #13280, #13286, #13429, #13550 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13486 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13178, #13440, #13492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13491 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=0.8]` | #13179, #13344, #13439 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13245 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.5, Type<=1) [RHS<=0.8]` | #13180, #13251, #13334, #13427, #13435, #13487 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13506 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.8]` | #13189 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13203 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=0.6, Type<=4) [RHS<=0.8]` | #13419, #13463, #13464, #13504 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13204, #13209, #13217, #13303, #13304, #13382 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13207 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13350, #13457 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13220 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13208, #13347, #13421, #13460, #13461 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13314 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13213, #13372, #13379 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13214, #13373 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13472 `K <- (Ca<=2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13223, #13240 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13233, #13235, #13292, #13476 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13234, #13294, #13475 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13244 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Type<=0) [RHS<=0.8]` | #13246, #13428 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13252 `K <- (Ba<=0, ID<=15, Mg<=0.5, Na<=0.8, Si<=1.4) [RHS<=0.8]` | #13250, #13258 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13269 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1) [RHS<=0.8]` | #13270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13275 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #13274, #13302, #13312 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13539 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13296 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13297 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13309, #13311 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13321 `K <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13325, #13354, #13385 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13360 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6, Si<=1.5) [RHS<=0.8]` | #13322, #13366, #13381 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13328, #13469, #13508 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13566 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13338 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13349, #13398 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13377 `K <- (Al<=0.6, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13369, #13374, #13503 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13375 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13515, #13533, #13534, #13565 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13482 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13401 `K <- (Al<=1.2, Ba<=0, Na<=0.1, Si<=0.8, Type<=3) [RHS<=0.8]` | #13400, #13406, #13409 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430, #13431, #13449 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13543 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=12) [RHS<=0.8]` | #13432 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13433 `K <- (Al<=0.5, Ba<=0, Ca<=2, ID<=13, Na<=1) [RHS<=0.8]` | #13434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13467 `K <- (Ca<=0, Na<=0.5, Type<=3) [RHS<=0.8]` | #13473, #13570 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13474 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #13478, #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13513 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Si<=1.2, Type<=2) [RHS<=0.8]` | #13569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13585, #13586, #13592, #14074, #14085, #14087, #14088, #14218 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13587, #13588, #13594, #13684, #13740, #13742, #13967, #13968, #14005, #14119, #14279 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13589, #13687, #14075 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13591 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=13, Si<=0.4) [RHS<=0.7]` | #13593, #13779 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13595 `K <- (Al<=1, Ca<=1, Fe<=0, ID<=6, Si<=1.5) [RHS<=0.7]` | #14003, #14198 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #14202 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704, #14253 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891, #14127, #14129, #14132 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13825 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.2) [RHS<=0.7]` | #13608, #13701, #13702, #14133 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13745 `K <- (Ca<=1, ID<=15, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13721, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #13725 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.5, Si<=0.5) [RHS<=0.7]` | #13611, #14269 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14139 `K <- (Ba<=0, Mg<=0.6, Na<=1, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #14041, #14143 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13613, #13615, #13618, #13728, #13749, #13752, #13753, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13726, #13963 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14112 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Si<=1.3) [RHS<=0.7]` | #13616, #13727, #13729, #13770, #13772, #13939 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13730 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.4) [RHS<=0.7]` | #13617, #13771 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13619 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=3) [RHS<=0.7]` | #13910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13782, #14153 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13901, #13950 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13949, #14007 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13678 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13623, #13634, #13654, #13781, #13902, #13903, #13945, #13951, #13975, #14151, #14230, #14249, #14299 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13982, #13983 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13626 `K <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1.3, Si<=0.3) [RHS<=0.7]` | #14260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13627 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13679, #13895, #13978, #13995, #14080, #14081, #14084, #14148, #14192, #14193 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13630, #13799, #13801, #13984, #13985, #13986, #14006 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #13890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13641 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #13718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648, #13652 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14027 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13649, #13788, #14187, #14317 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13650, #13651, #13656, #14255 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13659, #14045 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13660 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.7]` | #14293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13884 `K <- (Al<=1.1, Ca<=2, Si<=0, Type<=3) [RHS<=0.7]` | #13661, #13662, #13936 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13746, #13754, #13831, #13872, #14234, #14257, #14326 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #14144, #14265, #14266 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14039, #14040 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13669 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #14037, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13855, #13973, #13976, #14149 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13674, #14185, #14189, #14259, #14297 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14025 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #13676, #13980, #14098, #14298 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14049 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #13680, #13816, #13953, #13979, #14123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13681 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.4) [RHS<=0.7]` | #14086, #14281 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13682 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=4, Na<=1.5) [RHS<=0.7]` | #14089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13683, #14120 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13685 `K <- (Al<=1, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #13739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #14013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13691, #13719, #13720, #13896 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13820 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=1.5) [RHS<=0.7]` | #13692, #13898 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #13693, #13819, #14145 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13694 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13731, #13875, #14059 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166, #14178 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #13905, #14158, #14169 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13736 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13737, #13839, #13886, #14243 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13748 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #14090 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13755 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=0.7]` | #14124, #14126 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13762, #13766, #13830 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13763, #13851, #13897, #14258, #14303 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13767, #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13765 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #13848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13768, #13773, #13774, #13879, #13912, #13943, #14286 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13932, #14019, #14023, #14069, #14275 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13881 `K <- (Al<=0.4, Ca<=4, Si<=0, Type<=4) [RHS<=0.7]` | #13775, #14096, #14271, #14273, #14278 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13843, #14056, #14065, #14068 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14026 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13785, #13854, #14110, #14186 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13786 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13887, #14261 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13787, #14229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13889 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #13789, #13790, #14077, #14079, #14188 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13888 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13793, #13794, #13795, #13796, #14078, #14256 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13893 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13797, #13798, #13894, #13981 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13809 `K <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14121, #14122, #14125, #14319 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13826, #14252 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14010 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #13833, #13926, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14116 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13966, #14066, #14314 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13909, #14164 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #14285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13842, #13913, #13914, #14138 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13989, #14270 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13916 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #13857, #13858, #13859, #13862, #13906, #13908 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13863, #14097 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14287 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13876 `K <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #14114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14171 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #13904, #14161, #14244 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14155 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13907, #14165, #14177 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13921 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #14302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13930, #14009 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13929, #13987, #14011 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13933, #14022, #14060, #14070, #14276 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13993 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #13934, #14290 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #13935, #14291 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952, #14100 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13954, #13955, #14292 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13956, #13957 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14113 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13960 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13997, #14046, #14272 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14004 `K <- (Ba<=0, Fe<=0, ID<=6, Mg<=1.3, Si<=0.8) [RHS<=0.7]` | #14199 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #14063, #14064 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14055 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14035 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.7]` | #14162, #14172, #14173, #14204 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14205 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #14036, #14159, #14163, #14183 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #14042, #14295 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14044 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14242, #14247 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14053 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #14156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14061, #14062, #14067, #14274, #14313 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14094 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #14109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14104 `K <- (Al<=0, Ba<=0, Mg<=1.3) [RHS<=0.7]` | #14296 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #14130 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14207 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14136, #14167, #14176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #14160, #14206 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14142 `K <- (Ba<=1, Mg<=0.1, Na<=0.8, Si<=0) [RHS<=0.7]` | #14316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14170 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14179, #14211, #14213 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14174 `K <- (Al<=1.5, Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #14203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14180 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.3) [RHS<=0.7]` | #14182, #14214 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14181 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.7]` | #14215 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14196 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=0.7]` | #14254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14212 `K <- (Al<=1.2, Ba<=0, Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.7]` | #14248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14221 `K <- (Ca<=1, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=0.7]` | #14280 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #14236 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14237 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #14241, #14268 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14955, #14956, #15193 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #14883, #15374 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14332 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #15110 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #14614, #15369 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14491, #14492, #14493, #14494, #14504, #14621, #14627, #14631, #14913, #14914, #15223, #15329, #15330, #15337, #15344, #15346 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14375, #14462, #14501, #14625, #14691, #14726, #14894, #14931, #15035, #15041, #15199, #15200 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15357 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14459, #14466, #14623, #14921, #14987, #15164, #15331 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14345, #14980, #15034 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14719 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14346, #15133, #15137, #15209 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14558 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #14347, #14509, #14515, #14539, #14714, #14715, #15087, #15134, #15135, #15136, #15182, #15190, #15210 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14710 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14685, #14844, #14854, #15250 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14350, #14356, #14412, #14645, #14648, #15001, #15013, #15014, #15015, #15121, #15170, #15171 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14352, #14353, #15122 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14354 `K <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655, #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14643, #14646, #15123 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14358, #14414, #14481, #14599, #14647, #15173 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14836, #15364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14360 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14881 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14361, #14447, #15003, #15081, #15363 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14362 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14369, #14482, #14653 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14840 `K <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14366, #14370, #14654, #14770, #14838 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14371 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5) [RHS<=0.6]` | #14417, #14560, #15053, #15146 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14454, #14458, #15033 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14376 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #14897, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14521 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #14379, #14385, #14389, #14392, #14463, #15108, #15224 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #14380, #14382, #14402, #14826, #14842, #15175, #15180, #15287, #15366 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14384, #14403, #14425, #14448, #14464, #14478, #14523, #14581, #14594, #15107, #15177, #15244, #15272 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #14712, #15098, #15252, #15376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14819 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14390, #14817 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14393 `K <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14411, #15047 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #15225 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14395, #14416, #14600, #14767, #14818, #14993 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14396 `K <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14397, #14398, #15228 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15016 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14399, #15017, #15018 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14400 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14822, #14823, #14835 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14401 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14814, #14825 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15010 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #14404, #14406, #15009, #15012, #15021, #15044, #15046 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14769 `K <- (Al<=1, Ca<=1, ID<=13, Mg<=0.1, Si<=1.5) [RHS<=0.6]` | #14405, #14579, #14597, #14848, #15045 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14409 `K <- (Al<=0.7, Ba<=0, ID<=13, Mg<=0.2, Na<=0.9, Si<=1.5) [RHS<=0.6]` | #14407, #14408, #14410, #14413 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14415, #14771, #14846, #14877, #14878, #15371 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #14717, #15056, #15086 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14426, #14995, #15246, #15291 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15245 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14427, #14766, #15232, #15295 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14429 `K <- (Ca<=1, ID<=4, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14433, #14676, #14837, #15176 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14473, #15025, #15027 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14682, #14996, #14998 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #14582, #14587, #14918, #15011, #15267 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14439 `K <- (Al<=0.6, Ba<=0, Si<=0, Type<=3) [RHS<=0.6]` | #14440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #14541, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14820, #15008, #15105, #15109, #15167 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14450 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #14692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14660 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14456 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #14696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15166 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #14457, #14697 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14461 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #14536, #14565, #14790, #14796, #14922, #15156 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14468, #14469, #15116, #15119, #15126 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14522, #14812, #14821, #15024, #15106, #15229 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14593 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #14479, #14595, #15368 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14485 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #14916, #15207 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14537, #14725, #14791, #14797, #15077, #15234, #15238, #15281 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #14518, #15144, #15149, #15150, #15151, #15153, #15154, #15264, #15289 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14489, #14519, #15058, #15242 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14508, #15296 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14497 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #15300, #15302 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14626 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14729, #14787, #15155 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #15338 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14506, #14962, #14964, #14975, #15312, #15314 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14510, #14538, #15083, #15181, #15183, #15191, #15211 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14743, #14755 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14516 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.7, Type<=1) [RHS<=0.6]` | #15303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15265 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #14520, #14555, #14568, #14732, #14782, #15059, #15143, #15233, #15236, #15237, #15239, #15241 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14867 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14711, #15082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #15061, #15062, #15071 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14543, #14544, #14547, #14563, #14793, #14795, #14901, #14902, #14907, #15051, #15052, #15063, #15064, #15066, #15067, #15068, #15069, #15070, #15092, #15235, #15240, #15283, #15284, #15285, #15345, #15350, #15351, #15358 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14545 `K <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #15216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15220 `K <- (Ca<=2, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #14549, #14751, #15085 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14943, #14946, #14947, #14948, #14950, #14951, #15186, #15189 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14794 `K <- (Ba<=1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14728 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14554, #14798 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14556 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #15215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14574 `K <- (Al<=0.5, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14760 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14596, #14598, #14994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160, #15378 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14605, #15326 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14606, #15090 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14608 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14613 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #15006 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14988 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #14620, #14635, #15208, #15256, #15323, #15342 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14624, #14629, #14695, #14777 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15349 `K <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14630, #14730 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15339 `K <- (Al<=0.2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14633, #14701, #15076 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14851 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=1.5) [RHS<=0.6]` | #14638 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14640, #14642, #14997, #15292 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15248 `K <- (Ca<=1, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14641, #14667, #14768, #15007, #15206, #15247 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14644, #14651, #14677, #14869 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15060 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14658 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14659 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #15311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14665, #14970 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14680 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14885, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14689, #14828, #15020, #15120 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14957 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14699, #14958, #14961 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14959, #15214 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15139 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #14704 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14707 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=4, Si<=1.5) [RHS<=0.6]` | #15385 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14941 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.6]` | #14720, #14949, #15089 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15187 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.5, Type<=1) [RHS<=0.6]` | #14735, #14737, #14738, #15184, #15185 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14850, #15280 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14744 `K <- (Al<=0.4, Ca<=3, Mg<=1.5, Na<=0.3, Si<=0.2, Type<=4) [RHS<=0.6]` | #14750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15218 `K <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #14745, #14747, #15194 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14746 `K <- (Al<=0.5, Ca<=2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14748 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14967 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14752, #15319 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14753, #15196, #15197 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14754 `K <- (Al<=0.5, Ca<=3, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #15198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14757 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14847, #14991, #14992 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14761, #14765, #15227, #15249, #15293 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14762 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.4, Si<=1.5) [RHS<=0.6]` | #14763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14764 `K <- (Al<=0.8, Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #15294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14778, #14783 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14779, #14781, #15192 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14785 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #15074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14786, #15219 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #15297 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15099 `K <- (Ba<=0, Na<=0.3, Si<=0) [RHS<=0.6]` | #14806, #14807, #14892, #14905, #14926 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #15305, #15306 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15002, #15004, #15005 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14831 `K <- (Ba<=1, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #15000, #15174 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14858 `K <- (Al<=0.5, Ca<=1, ID<=2, Na<=0.9) [RHS<=0.6]` | #15030 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14953 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14928 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #15094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14937 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #14933, #14940 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14939, #14971, #14972, #15088 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14938 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14936, #15037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #15318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #15315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14968 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15316, #15322 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15325 `K <- (Al<=0.5, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.5) [RHS<=0.6]` | #14974, #15040 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15343 `K <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.5) [RHS<=0.6]` | #14976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15328 `K <- (Ca<=0, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14982 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15019 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #15023, #15028, #15117, #15178 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15031 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15072 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15201 `K <- (Al<=0, Ba<=1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #15078 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15202 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15222 `K <- (Ca<=2, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=5) [RHS<=0.6]` | #15324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15442 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15637 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15390, #15455, #15491 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15503 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=8, Na<=0.2) [RHS<=0.5]` | #15392, #15393, #15526, #15530, #15595 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #15654 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15394, #15528, #15600, #15656 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15663 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #15396, #15454 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15397 `K <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15531, #15619, #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15515, #15587, #15609 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15478, #15558, #15580, #15604, #15605, #15608, #15633, #15634 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15433, #15434, #15457, #15497, #15537, #15538 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15428, #15441, #15443, #15453, #15488, #15489, #15621, #15647 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15429, #15522, #15599 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15476 `K <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=0, Type<=3) [RHS<=0.5]` | #15480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15648 `K <- (Al<=0.8, ID<=3, Na<=0.1, Si<=1.1) [RHS<=0.5]` | #15495 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15499 `K <- (Ba<=0, Ca<=1, ID<=3, Na<=0.1) [RHS<=0.5]` | #15520, #15591, #15611, #15612, #15615, #15624 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15506 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15510 `K <- (Al<=0.1, ID<=4, Na<=0.3, Type<=0) [RHS<=0.5]` | #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15532, #15547, #15618, #15629, #15653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15556 `K <- (Al<=0.8, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15579, #15607, #15636 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15622 `K <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15875 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15721 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15797, #15803, #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15735 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15847 `K <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.1) [RHS<=0.4]` | #15851, #15854 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15921, #15947 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15894, #15929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15895 `K <- (Al<=0.1, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15986 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15900, #15917, #15918, #16007, #16009, #16016, #16032 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16099, #16238, #16245, #16259 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16482 `Ca <- (Fe<=15) [RHS<=11]` | #16479, #16480, #16481, #16483, #16484 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16490 `Ca <- (Type<=4) [RHS<=10]` | #16486, #16489 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16491, #16492, #16493, #16494, #16502, #16503, #16505, #16507 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16497, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16508 `Ca <- (Al<=0.4) [RHS<=8]` | #16537, #16538 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16520, #16525, #16533 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16512, #16513, #16515, #16535, #16536 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16519, #16524 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16530 `Ca <- (Na<=1.5, Type<=2) [RHS<=8]` | #16521, #16527, #16531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16539, #16558, #16559, #16560, #16597 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16540 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #16594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16544, #16548, #16561, #16584, #16586, #16601, #16602, #16608, #16611, #16614, #16628 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16579, #16589 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16573, #16577 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16554, #16557, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16572, #16578, #16603, #16612 | condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16618, #16620 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16580 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #16581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16625 `Ca <- (K<=1.2, Si<=0.2) [RHS<=7]` | #16609, #16617 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683, #16756 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16674, #16754, #16808 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16699, #16733, #16766, #16793 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640, #16757 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647, #16718 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16678, #16716, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16657, #16659, #16661, #16663, #16695, #16721, #16722, #16723, #16726, #16732, #16734, #16744, #16762, #16764, #16782, #16788 | condizione ridondante × 18 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16780 `Ca <- (Ba<=0, K<=1.5, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16653, #16738, #16739, #16741 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16655, #16680, #16698, #16758 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664, #16777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16763, #16774 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16662, #16694, #16770, #16776 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16767, #16778, #16800 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16671 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #16684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16672, #16677, #16693, #16729, #16784 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16675 `Ca <- (Ba<=0, K<=1.5, Na<=1, Si<=0.8) [RHS<=6]` | #16735, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16676, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16707, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16717 `Ca <- (ID<=15, Mg<=1.5) [RHS<=6]` | #16709, #16711, #16712, #16786 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16737 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16750 `Ca <- (Al<=0.6, Na<=1.5, Si<=1.5, Type<=1) [RHS<=6]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16751, #16752, #16753 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16768, #16798, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16794 `Ca <- (Al<=0.7, K<=0.3, Si<=1.5, Type<=0) [RHS<=6]` | #16796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814, #17113 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16815 `Ca <- (Al<=0.5, ID<=13, Na<=0) [RHS<=5]` | #16816, #17114, #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16817, #16953, #16959, #16960, #17115 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17104, #17116, #17192 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16821 `Ca <- (Al<=0.1, ID<=15, Na<=0.6) [RHS<=5]` | #17091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16824 `Ca <- (Al<=0.5, Na<=0.3, Si<=0.5) [RHS<=5]` | #17044 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16825, #16863, #17045, #17147 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16827 `Ca <- (Al<=0.7, Na<=1.4, Si<=0) [RHS<=5]` | #16846, #17020 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16932 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #16830, #16831, #16853, #16917, #16943, #16992, #17019 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16842, #16871, #16883, #16884, #16901, #16905, #16907, #16908, #16910, #16911, #16926, #16955, #16999, #17000, #17002, #17013, #17014, #17017, #17056, #17092, #17094, #17098, #17107, #17143, #17160, #17175, #17197, #17198, #17199 | condizione ridondante × 29; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16870, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17154 `Ca <- (Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=5]` | #16844, #17031 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16848 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Na<=0.9, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16856, #16874, #16974, #17131, #17178 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16975 `Ca <- (Al<=0.8, ID<=15, Na<=0.4, Si<=0.6, Type<=1) [RHS<=5]` | #16850, #16875 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #16851, #16852, #16877, #16976, #16977, #16981, #17132 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127, #17179 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16996 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #16864, #16867, #16964 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16866 `Ca <- (Al<=0.2, Si<=0, Type<=1) [RHS<=5]` | #17003, #17085, #17174 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869, #17109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17016 `Ca <- (Al<=1, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=5]` | #16872, #17001, #17015, #17075 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16873, #16878, #16978, #17172 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17089, #17187 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16888 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #16967, #16970, #16971, #17052 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16918 `Ca <- (Al<=0.8, Na<=1.5, Si<=0, Type<=0) [RHS<=5]` | #16893, #16922, #17046 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17071, #17171, #17173 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17159 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=5]` | #16898, #17125 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16946, #17156 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16902 `Ca <- (Al<=1.5, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #17121, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #17096, #17097, #17165, #17168, #17196 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #17024, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16913 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.7, Type<=1) [RHS<=5]` | #17021, #17134 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16914 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #17135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16915 `Ca <- (Al<=0.3, Na<=1.5, Si<=0.5, Type<=1) [RHS<=5]` | #17018, #17136 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17030 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923, #16929, #17033 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16927 `Ca <- (Al<=1.5, ID<=10, Mg<=1.5) [RHS<=5]` | #16958, #17099, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16994, #17078 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17037, #17038 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16933 `Ca <- (K<=0.4, Na<=1.5, Si<=0) [RHS<=5]` | #17004, #17065 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16936, #16995, #17080 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17027, #17035, #17036, #17039, #17042, #17120 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16950 `Ca <- (Al<=0.4, ID<=2) [RHS<=5]` | #17062, #17102 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17144 `Ca <- (Al<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17146, #17163, #17169, #17176 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055, #17117 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17118, #17193 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17191 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17026, #17032 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #17051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17061 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #17148 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17100 `Ca <- (ID<=15, K<=0.2, Mg<=1.5) [RHS<=5]` | #17129 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17442, #17499, #17577 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17370, #17429, #17533 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17535 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #17210, #17365, #17431 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17457, #17558, #17565, #17617, #17619, #17649, #17667 | condizione ridondante × 12 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17475, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471, #17548 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17674 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.9, Type<=3) [RHS<=4]` | #17225 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17269 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17226, #17401 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17227, #17228 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17626 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=1) [RHS<=4]` | #17230, #17259, #17317, #17394, #17520 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17237, #17590, #17635 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17371, #17478, #17480, #17486 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17239, #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17316 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Type<=0) [RHS<=4]` | #17241, #17403, #17502, #17504 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243, #17498, #17500 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17464 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=4]` | #17246, #17278, #17342, #17445, #17459, #17461, #17467, #17468, #17529, #17531, #17638 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17249, #17250, #17357, #17463, #17466, #17532 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17248, #17252, #17274, #17276, #17277, #17280, #17283, #17321, #17322, #17324, #17325, #17326, #17330, #17335, #17338, #17339, #17360, #17362, #17443, #17444, #17446, #17447, #17450, #17451, #17469, #17501, #17510, #17530, #17543, #17544, #17545, #17555, #17556, #17561, #17563, #17564, #17598, #17601, #17611, #17615, #17636, #17637, #17654, #17666, #17669, #17671, #17672 | condizione ridondante × 27; sbilanciata × 20 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253, #17416 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17255 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=1.2, Type<=5) [RHS<=4]` | #17258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17425, #17472 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17584 `Ca <- (ID<=14, K<=0.4, Na<=1.1, Si<=0.3) [RHS<=4]` | #17270, #17272, #17402, #17582, #17585 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17485 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17306, #17487 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17309, #17656 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17527, #17652 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17580 `Ca <- (ID<=14, K<=0.2, Na<=1.1, Si<=1.5) [RHS<=4]` | #17329, #17579, #17581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17337 `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | #17358, #17668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17341, #17361, #17382, #17384, #17462, #17553, #17605, #17641, #17642, #17646, #17655, #17670 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17372 `Ca <- (K<=0, Na<=0.4, Si<=1.3) [RHS<=4]` | #17497 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17546 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=4]` | #17375, #17379 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17376 `Ca <- (Ba<=1, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17562, #17603, #17644, #17653 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17435 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #17393, #17519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17408 `Ca <- (Al<=0.1, ID<=10, Na<=0.4, Si<=1.4) [RHS<=4]` | #17395 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17541, #17542, #17665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17623, #17639 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17448, #17449, #17460, #17528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17574 `Ca <- (ID<=15, K<=0, Na<=0.7) [RHS<=4]` | #17506, #17572, #17587 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17569 `Ca <- (ID<=4, K<=0.2, Na<=1.3) [RHS<=4]` | #17508 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17512 `Ca <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=4]` | #17609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17534 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #17591 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17540 `Ca <- (Al<=0, ID<=14, Si<=1.1) [RHS<=4]` | #17628 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17679 `Ca <- (Al<=0, ID<=10, Na<=0.9) [RHS<=3]` | #17677, #17996, #17999, #18397 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18723 `Ca <- (Al<=0, ID<=13, Si<=1.1) [RHS<=3]` | #17680, #18000, #18398, #18639, #19011, #19014 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17682, #18632, #19009, #19069, #19070 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17685, #17769, #17771, #17776, #17777, #17975, #17986, #17992, #18286, #18292, #18293, #18298, #18299, #18301, #18302, #18304, #18473, #18492, #18493, #18495, #18496, #18503, #18504, #18512, #18696, #18705, #18706, #18707, #18711, #18712, #18715, #18716, #18718, #18760, #18762, #18763 | condizione ridondante × 37 |
| RHS=Ca, soglia 3 | #18509 `Ca <- (ID<=15, K<=1.5, Mg<=0.4, Na<=0.7) [RHS<=3]` | #17686, #17988, #18300, #18303 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18753 `Ca <- (ID<=1, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17687, #17963, #18490 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18338 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.8, Na<=0.3) [RHS<=3]` | #17688, #17691, #18330, #18334, #18339, #18773 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17781, #18213, #18241, #18316, #18329, #18336, #18938, #18939, #18942, #18948, #19042, #19116 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #17693 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17692, #18514 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18120, #18269, #18353, #18415, #18730, #18943, #18996, #19086 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18453 `Ca <- (Al<=0, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17695, #18452, #18688, #19080 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17696, #17701, #17942, #17943, #18209, #18346, #18547, #18560, #18790 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17932, #18216, #18276, #18344, #18410, #18546, #18559, #18742, #18780 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17698, #17955, #18270, #18271, #18272, #18337, #18454, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18944, #18945, #18950, #18994, #19052, #19053, #19054 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17699, #17808, #17818, #18210, #18555, #18793, #18831 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18868 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #17700, #18550, #19082 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18406 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18417, #18567, #18816 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17706, #17707, #17773, #17774, #17775, #18307, #18308, #18309, #18585, #18588, #18592, #18764, #18957 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18295, #18296, #18491, #18502, #18589, #18701, #18702, #18704, #18858 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17990 `Ca <- (Al<=1.2, ID<=13, Mg<=0.7, Na<=1) [RHS<=3]` | #17712, #17713, #17994, #18591, #18650, #18863 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17913, #17917, #18138, #18150, #18166, #18180, #18252, #18255, #18835, #18978, #18982, #18985, #18998, #19074, #19089, #19090 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #18976, #18980, #18984, #18990, #18991 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #17794, #18077, #18173, #18184, #18188, #18787, #18932, #18956, #18983, #18989 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17779 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #17720, #18356 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #17725 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17726 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17727, #17728, #18364, #19095 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17729, #17732, #17733, #18890 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17730, #17741, #17847, #19015 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18311, #18728 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #17753, #18004, #18373, #18383, #18384, #18668, #19100 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #17738, #18374, #18671, #19029 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19019 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=0.7) [RHS<=3]` | #17740, #17846, #18001, #18377, #18665 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18155, #18284, #18371, #18372, #18385, #18386, #18387, #18389 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #17752, #17991, #18399, #18474, #18633, #18856, #18877, #19108, #19109 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18313, #18370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18488 `Ca <- (ID<=3, K<=1.5, Si<=0.3) [RHS<=3]` | #17756, #17792, #18263, #18889, #19102 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #19033, #19113 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17759, #17768, #17880, #17907, #17908, #17909, #18598 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901, #18243 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17893 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17866, #17898, #17900 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17770 `Ca <- (ID<=15, K<=1.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #19112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #17983, #18291, #18501, #18586, #18587, #18649, #18703, #18709 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #18228, #18573 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18239 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18242 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17782, #17788, #18012, #18028, #18029, #18078, #18244, #18687, #18977, #19122, #19123 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18521 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #17783, #17787, #18258, #18515 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19035 `Ca <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17785, #18404, #18519 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786, #18518 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #17789, #18245, #19124 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18479 `Ca <- (ID<=4, K<=1.5, Si<=0.2) [RHS<=3]` | #17791, #18262 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17958, #18112, #18433, #18460, #18921, #18922, #18926 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17796, #17834, #17939, #18026, #18032, #18045, #18049, #18089, #18090, #18097, #18101, #18430, #18431, #18621, #18623, #18625, #18627, #18683 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17797, #17798, #17806, #17807, #18147, #18151, #18170, #18171, #18172, #18441, #18458, #18624, #18682, #18893, #18895, #19120, #19121, #19134 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17929, #18031, #18113, #18114, #18819 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062, #18412 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17952 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=1.4, Si<=1.5) [RHS<=3]` | #17802, #17803, #17824, #18192, #18194, #18549, #18557, #18566, #18900, #18961 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #17804, #17937, #17940, #18021, #18030, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18153, #18436, #18810, #18812, #18840, #18928 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #19040 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17810, #18073 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17924, #17930, #17945, #17946, #17947, #18086, #18093, #18527, #18541, #18543, #18551, #18552, #18554, #18919 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18178 `Ca <- (K<=1.1, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=3]` | #17813, #17815, #18139, #18146, #18179, #18253, #18833, #18836 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18174, #18248, #18440, #18463, #18464, #18830 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18250 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17816, #18137, #18834, #19001 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18648 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18556, #18820, #18924 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #17821, #18214, #19063 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17822, #18057, #18124, #18125, #18920 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18104 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.5, Si<=1.2, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #17833, #18095, #18103, #18127, #18135, #18136, #18142, #18181, #18185, #18894, #18899, #18903, #18907, #18911, #18912 | condizione ridondante × 14; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #17827, #18335, #18779, #19041 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #17828, #18039, #18043, #18102, #18827 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18424, #18425, #18432 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837, #17848 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #17838, #18005, #18368, #18669, #19023, #19026, #19028 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17839, #17840, #18390 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17844 `Ca <- (Al<=0.9, ID<=11, K<=0.2, Na<=0.8, Si<=1.3) [RHS<=3]` | #17842, #17843, #17860 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18160, #18280, #18281, #18282, #18884, #19067, #19068 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17849, #17850, #17851, #17853 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #17852, #17854, #17855, #17856, #18388, #18881 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18482 `Ca <- (ID<=14, K<=0.5, Si<=0) [RHS<=3]` | #17857, #17858, #17859, #18721, #18722, #18757, #19022, #19030, #19031 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #18219 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17876 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18608, #18618 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18603 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17888 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17875 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17879 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17881, #18231 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18570 `Ca <- (Al<=0.4, K<=0, Na<=0.4, Si<=0.9) [RHS<=3]` | #17882 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17884 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934, #18655 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18230, #18609, #18610 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17914 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #17892, #18593, #18971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17897 `Ca <- (Al<=0.6, K<=0.2, Na<=0.8, Si<=1.5, Type<=0) [RHS<=3]` | #18107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17903, #18236 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17911, #18617 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #18257, #18981, #19081 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17956, #18083, #18084, #18087, #18091, #18092, #18098, #18429 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #17920, #17921, #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18279 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17923, #17938, #18018, #18019, #18040, #18044, #18048, #18064, #18085, #18096, #18183, #18187, #18437, #18803, #18805 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17925, #17951, #18058, #18116, #18140, #18444 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18059, #19130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18526 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.4, Si<=0.9) [RHS<=3]` | #17928, #18529, #18530, #18536, #18542, #18544 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17935, #17936, #18143 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #17941, #18074, #18118, #18182, #18553, #19118, #19128, #19131 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047, #18128 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18069, #18141, #18445, #18446, #18564, #18923, #18927 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18068 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17959, #17995, #18508, #18700, #18708, #18859, #18861, #19032, #19104 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #17961, #17962, #18852, #18885 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #17964, #18467, #18468, #18498 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17985 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17966, #19002, #19005 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #19004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17973, #18305, #18470, #18471, #18584 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18500 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=0.2) [RHS<=3]` | #17972, #17976, #18288, #18289, #18710 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17981, #17984, #18506, #18507, #18511, #18713 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #18510, #18590, #18717, #18862 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #19006, #19024 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #18002, #18666, #19021 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006, #18670 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18456, #18866 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18011, #18088, #18203, #18620, #18685, #18908, #18964, #18966, #19047 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18013, #18014, #18024, #18199, #18322, #18765, #18771, #18772, #18774, #18799, #18800, #18906, #18963, #18965, #18967, #18968, #19045, #19062 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19075 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.2, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19133 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18842 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18328, #18751, #18769, #18770, #18788, #18809, #18841, #18962, #19119, #19127 | condizione ridondante × 18; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18027 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18022, #18035, #18041, #18071, #18896, #18897, #18898, #18902, #18913 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18196, #18768, #18905, #19046 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18033, #18535, #18537, #18947, #18949, #19050, #19094 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042, #18680, #19129 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #18038, #18129, #18343, #18733, #18747, #18822, #19126 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #18046, #18108, #18435, #18457, #18459, #18684, #18689, #18910, #18917, #19037, #19132 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18130 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5, Type<=4) [RHS<=3]` | #18052, #18195 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18443 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18565 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #18070, #18099, #18439, #18915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18075, #19115 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #18076, #18111, #18407, #18528, #18531 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18121, #18122, #18348, #18845, #18935, #18992, #19087 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081, #18952 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18156 `Ca <- (ID<=15, K<=0.3, Na<=1.4, Si<=0.6, Type<=1) [RHS<=3]` | #18158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18285, #18369, #18376 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18161 `Ca <- (ID<=15, K<=1.5, Na<=0.2, Si<=0.5, Type<=1) [RHS<=3]` | #18163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18382 `Ca <- (Al<=0.6, ID<=15, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18162, #18727 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18176, #18326, #19055, #19056, #19057, #19125 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18207 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=1, Type<=3) [RHS<=3]` | #18190, #19064 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18354 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #18191, #18204, #18206, #18331, #18958, #19048, #19051 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18215, #18462, #18651, #18652, #18691, #18784, #18959, #18960, #19044, #19065 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18201 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.3, Type<=1) [RHS<=3]` | #18197, #18198, #18200, #18791, #18792, #18904 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18208, #18676, #18692, #19114 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18211, #18217, #18794, #18795, #18796, #18798 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18218 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #18225, #18264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18267, #18594 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18222, #18265, #18595, #18808, #18993, #19091 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18234 `Ca <- (Al<=0, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #18238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18240 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18275, #18351, #18352 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18505 `Ca <- (ID<=9, K<=1.5, Mg<=1, Na<=0.4) [RHS<=3]` | #18294 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18310, #18472, #19103 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18315, #18333, #18767, #18901, #19043 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18342 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18340, #18341 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18748 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.6, Type<=3) [RHS<=3]` | #18345, #18745, #18746, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18532, #18533, #18801, #19066 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18476, #18582, #18636, #18695, #18887, #19012 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18643, #18645, #18888, #19025 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #18857, #19110 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18726, #18891 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18628, #18641, #18642, #18647, #18870 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18517 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #18523, #18677 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #18524, #18525, #18539, #18540, #18548, #18918 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18558, #19083, #19088 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18925 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18653 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #18622, #18626, #18678, #18686, #18693, #18694 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18638 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #18874, #18878 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18914 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18734 `Ca <- (K<=1.5, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=3]` | #18940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18864 `Ca <- (Al<=1.2, ID<=15, Mg<=0.3, Na<=1.1, Type<=0) [RHS<=3]` | #18860, #18865 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19107 `Ca <- (ID<=7, Na<=1, Si<=0) [RHS<=3]` | #18872, #18886, #19007 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18880 `Ca <- (ID<=12, K<=1.5, Na<=0.8, Si<=0.2) [RHS<=3]` | #19101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19135 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #19136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19152, #19718, #20877, #20882, #20883, #20887, #21047, #21395, #21403, #21466 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19140 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #19321, #19737, #21473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #20168, #20931, #21268, #21398 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19146 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1, Type<=1) [RHS<=2]` | #19150, #19419, #19430, #21461 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #19154, #19403, #19709, #19710, #20606, #20957 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19148 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.9, Type<=1) [RHS<=2]` | #19429, #19720 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20884 `Ca <- (Al<=0, ID<=15, K<=0.1, Na<=1.1) [RHS<=2]` | #19149, #19153, #19418, #19420, #19442, #19443, #19731, #20439, #20440, #20896, #21387 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19416, #19437 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19157 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=2]` | #19659, #19660, #20419 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #19218, #19219, #19226, #19305, #20791, #21024, #21044, #21045, #21089, #21090, #21160, #21302 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #20450, #21420, #21522, #21561 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19162, #19235 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19163, #19236, #19602 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19626, #19717, #19727, #19730, #19732, #19734, #19735, #21021, #21386, #21388, #21521 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19167, #19168, #19287, #19288, #19289, #19291, #19292, #19293, #19294, #19308, #19309, #19310, #19311, #19313, #19315, #19664, #19678, #19681, #19689, #21299 | condizione ridondante × 18; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19680, #19690, #21013, #21162 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19170 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19683, #19685, #19687, #21297 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19171 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19663, #20816 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #20472 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19251, #19295, #20459, #20800, #21016, #21164 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19180 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.5, Si<=1.3) [RHS<=2]` | #19725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19183, #20523, #20528, #20570, #21430 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #19184, #20330, #20671, #21348, #21444 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20524 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19185, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #20564, #20762, #20925, #21100, #21131, #21332 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19187 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.3) [RHS<=2]` | #19355, #20345, #20507, #20715, #20716, #20766, #21134, #21316, #21321, #21325 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #19188, #19493, #19514, #19544, #19846, #19879, #19910, #20294, #20342, #20415, #20508, #20561, #20590, #20928, #21322 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #21318 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #19190, #19560, #20340, #20514, #20562, #21448 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20620 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #19192, #19263, #19993, #20569, #20764 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19492, #19515, #19996, #20341, #20352, #20513, #20571, #20582, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #19194 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0) [RHS<=2]` | #19198, #19199, #19334, #21331 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #21376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #19336, #19726, #19728, #21173, #21329 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #20794, #21083 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19706, #21423, #21563 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21515 `Ca <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=2]` | #19202 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19203 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19204 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19714, #21519 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19205, #19711, #21379 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19206, #19704, #20425, #21380 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20630 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19207, #19215, #19317, #19665, #20780, #20801, #20913, #20985, #20997, #20999, #21017, #21085, #21165, #21179 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #20642 `Ca <- (ID<=10, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19208 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19210 `Ca <- (ID<=15, K<=1.1, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #19214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19211, #19284, #19614, #19623, #19740, #19741, #20422, #20448, #20547, #20633, #20634, #20814, #20879, #20912, #20993, #21073, #21391, #21418, #21422, #21558, #21560, #21562 | condizione ridondante × 22 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20639, #20650, #20652, #20811, #21006, #21078 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19223, #19445, #20178, #20899, #20961, #21035, #21094 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19216, #19217, #19290, #19628, #20455, #20784, #20994, #20998, #21007, #21074, #21081, #21087 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #21023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19222 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19224, #19671, #20428, #20435, #20893, #21262 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19225 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21095 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=2]` | #19227, #20469, #20818, #21043 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21093 `Ca <- (Ba<=1, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #19228, #21025, #21026 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20454 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=1.4, Si<=1.3) [RHS<=2]` | #19232, #19257, #19259, #19260, #20456, #20457, #20458, #21295 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19233 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234, #19669, #19672, #19674, #20468, #21289, #21421, #21520 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19606 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.4, Type<=0) [RHS<=2]` | #19237, #19241, #19242, #19244, #19246, #19603, #19604, #19605, #19613, #20390 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20987 `Ca <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19238, #19675, #20449, #20783, #20990, #21072, #21284 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20798 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19240, #19256, #21003, #21020 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19245, #19247, #19607, #19610, #19612, #20463, #20465 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19298 `Ca <- (ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #19248, #19296, #19316, #19608 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19249, #20810, #21031, #21169 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19250, #19252, #19253, #19254, #20453 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19255, #19258, #19307, #19696, #19700, #21285, #21306 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20394 `Ca <- (Fe<=0, ID<=9, K<=1.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20111, #20443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271, #19272, #19565, #19566 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19273, #19274, #19568, #19657 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19589, #19658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19276, #19277, #19397, #19407, #19408, #20529, #20532, #20960, #21509 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19279 `Ca <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=2]` | #19278, #19398, #19425, #19434, #19436, #19648, #20473, #20482, #20492, #20787, #20889, #20954, #21042, #21275, #21511 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #19281, #21281, #21513 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20385 `Ca <- (Al<=0.8, K<=0, Mg<=1.4, Si<=0.1) [RHS<=2]` | #19282, #20383, #20821, #20905 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21353 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #19283, #20822 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21414 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #19285, #21377, #21559 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19286, #19666, #19667, #20781, #21000, #21002, #21286, #21287 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19320 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19297, #19299, #19302, #19319 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21034 `Ca <- (Al<=0.7, ID<=10, K<=0.4, Mg<=1.3, Na<=1) [RHS<=2]` | #19300, #19318, #19688, #20427, #21032, #21298 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19301 `Ca <- (ID<=11, K<=0.4, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19304, #19611, #20429, #21301 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19694 `Ca <- (Al<=1.3, ID<=14, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19306, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19693 `Ca <- (Al<=0.8, ID<=15, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19312, #19670, #19686, #19697, #19698 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19323 `Ca <- (Al<=0, K<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19586 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19326 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19597, #20845 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19328, #19473, #20335, #20929, #21071, #21323 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19333, #19335, #19337, #19707, #19729, #19733, #19736, #19762, #19765, #20004, #20412, #20624, #20635, #20853, #20900, #20935, #20996, #21077, #21330, #21417, #21446 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19382, #19823, #20009, #20089, #20224, #20857 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20774 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Si<=0) [RHS<=2]` | #19341, #19343, #19358, #19550, #19767, #19775, #19884, #19939, #20622, #20732, #20747, #20875, #20970, #21367, #21426, #21552, #21554 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19342, #20836 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19344 `Ca <- (Al<=0.6, Ba<=1, K<=0.4, Mg<=1, Si<=0.1) [RHS<=2]` | #19377, #19383, #19387, #19822, #20079, #20225, #20235, #20860, #21187 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19357, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #19924, #19991, #19992, #20389, #20978, #21538, #21555 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20871, #20872, #20873, #20963, #21243, #21244, #21257 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348, #19351, #19352, #20708, #20723, #20724 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19353, #19571, #19572, #19576, #19774, #19876, #20227, #20358, #20364, #20379 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20386 `Ca <- (Al<=0, K<=0.4, Mg<=1.4, Si<=0.9) [RHS<=2]` | #19356, #19756, #19870, #19936, #20320, #20381, #21358, #21478, #21497, #21537, #21556 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19360, #19829, #20553, #20623, #20777, #21557 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19362, #19885, #20095, #20209 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21184 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.5, Si<=0.7, Type<=3) [RHS<=2]` | #19364, #19373, #19393, #19394, #20026, #20052, #20067 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20681 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7) [RHS<=2]` | #19365, #19366, #19367, #19524, #20068, #20069, #20070, #20104, #21182, #21195, #21196, #21249 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19368, #19369, #19370, #19372, #19491, #19513, #19557, #20094, #20099, #20591, #20595, #20673, #20677, #20704, #20743, #20756, #21233, #21241 | condizione ridondante × 10; sbilanciata × 8 |
| RHS=Ca, soglia 2 | #21183 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #19371 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #20059 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19556 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.3, Si<=1.1) [RHS<=2]` | #19378, #19519, #19537, #19538, #19559, #19561, #20084, #20109, #20587, #20588, #20592 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20196 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.5, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #19379 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19821 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19380, #19384, #19769, #19819, #19820, #19863, #20077, #20200, #20204, #20222, #20223, #20226, #20286, #21189 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #20219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20372, #21191, #21221, #21528 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #19389, #20028, #20033, #20036, #20091, #20092, #20750, #21209, #21210, #21240 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20159 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19390, #19946, #19950, #19952, #20122, #20125, #20138, #20140, #20143, #20147, #20148, #20151, #20162, #20187, #20189, #20191, #20243, #20244, #20248, #20254, #20263, #20264, #20265, #20278, #20309, #20310, #20311, #20314, #20318, #20574, #20589, #20594, #21225, #21226, #21242 | condizione ridondante × 23; sbilanciata × 12 |
| RHS=Ca, soglia 2 | #21451 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #19391, #20075, #20090, #21239 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19839, #19840, #19841, #19843, #19848, #19849, #19850, #20015, #20206, #20295, #20296, #20297, #20298, #20312, #21246 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19396, #19472, #20163, #20313, #20597, #21066, #21126, #21139, #21255, #21256 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19399, #19413, #19423, #19440, #19692, #20179, #20941, #20947, #20959, #21004, #21303, #21308 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20176 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.8, Type<=0) [RHS<=2]` | #19400, #19724, #20943, #21036 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #19402, #20438 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19405 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #19708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19411 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19409, #19410, #19412 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #20944 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19417, #20369, #20838, #20888, #20890 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21462 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.2, Type<=1) [RHS<=2]` | #19421, #20951 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #19422, #19433, #20436, #21082 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19424 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20949 `Ca <- (Ba<=1, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #19427, #20174, #20542 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19428, #19715, #21260 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21409 `Ca <- (Al<=0.5, ID<=13, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #20164, #20165, #20167, #20169, #21261, #21274, #21400 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19432 `Ca <- (Al<=0.1, ID<=9, K<=1.5, Na<=0.5, Si<=0.5) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20173, #20609, #20940 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441, #21402 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #20177, #20894, #20898, #21265 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20120 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #19941 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20325 `Ca <- (K<=1.3, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #21355, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20130 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #19921 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19920, #20121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20124 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19454, #19948, #20190, #20252, #20315, #21227, #21253 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #19457, #19481, #20336, #20337, #20575, #20593, #20922, #21201, #21339, #21340, #21342, #21343, #21344, #21345, #21437, #21439 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19459 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #19458, #20326, #21199, #21200, #21203, #21204 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19476 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=2]` | #19461, #19477, #19479, #21251, #21252, #21254 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19462, #19889, #20334, #20350, #20701, #20727, #21118, #21222 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19757, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19467 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #19495, #19837, #19881, #19900, #20579, #21237, #21238 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19468, #19504, #19590, #19807, #19817, #19878, #19994, #20128, #20362, #20405, #20557, #20840, #20907, #21147, #21149, #21488, #21489, #21491 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #19522 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19469, #19521, #20019, #20045, #20103, #20583, #20709, #21194, #21197, #21198 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #20153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19960 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.3, Type<=0) [RHS<=2]` | #19475, #19478, #19956, #19961, #19980, #20146, #20150 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19480, #19516, #19533, #19551, #19554, #19562, #19890, #20055, #20080, #20259, #20515, #20568, #20726, #20755, #20919, #21114, #21236, #21450 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #20737, #20739 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19483 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20556 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=2]` | #19485, #21498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19486 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=0) [RHS<=2]` | #19979, #20160 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20749 `Ca <- (Al<=1.3, Ba<=0, Mg<=0.6, Na<=0.3, Si<=1) [RHS<=2]` | #19490, #19527, #19528, #19529, #19530, #19553, #19563, #20056, #20057, #20058, #20720, #20721, #20722 | sbilanciata × 10; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19497, #21103 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19531, #20020, #20021, #20034, #20105, #20584 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #19499, #20022, #21455 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19500 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=1.3, Si<=1.4) [RHS<=2]` | #19506, #20023 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #21500 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19505 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.4, Si<=1.5) [RHS<=2]` | #19895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19507, #19525, #19526, #19543, #19548, #20044, #20060, #20078, #20085, #20086, #20087, #20664, #20706, #20707, #20711, #20713, #20725, #20738, #20741, #20742, #20744, #20757, #21180, #21223, #21231, #21234, #21235 | sbilanciata × 16; condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19793 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19517, #21333, #21337, #21341, #21436 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19546, #20035, #20049, #20050, #20072, #20081, #20082, #20083, #20106, #20107, #20585, #20596 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20703 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19523 `Ca <- (Ba<=0, K<=1.5, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=2]` | #20194, #20668, #20753, #21224 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19558, #20700, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #20344, #21132, #21449 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21493 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0, Si<=0.8) [RHS<=2]` | #19545, #19790, #20751, #21499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19981 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.5, Type<=4) [RHS<=2]` | #19552, #19880, #19905, #19978, #19982, #20576 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19569, #19867 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20844 `Ca <- (K<=0.2, Na<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19570, #19919 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20827 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #19574 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19575 `Ca <- (Al<=1.3, K<=0.1, Na<=0, Si<=0.4, Type<=1) [RHS<=2]` | #19591, #20910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19581, #19773, #19882, #20830 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19588 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #19593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19596, #19907, #20478, #20826, #20833 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19599 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19600, #19601 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20421 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.4, Si<=1.3) [RHS<=2]` | #19609, #20420, #20430, #20431, #20461 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19617, #19655, #19742, #20501, #20933, #21413 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19618, #20782, #20989 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #20986, #20988 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #21005, #21459, #21460, #21468, #21469 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20785, #20995 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #20797, #21012, #21014 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20796, #21011, #21161 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20799, #21015, #21163, #21170 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19721, #21039, #21385 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #20807, #21028, #21167 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #20804, #20808, #21029, #21168 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #20809, #21030 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #21040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #20802, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19661, #20474, #20991 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21390 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19650, #19716 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19651, #19673, #20789, #20819, #21291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20934 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #19656, #21415 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21288 `Ca <- (Ba<=1, ID<=15, K<=0.3, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19668, #19691 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21296 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.8, Na<=1.4, Si<=1.5) [RHS<=2]` | #19676, #19677, #19679, #19682, #19684, #19699, #19701, #19702, #19703, #21292, #21293, #21294, #21300 | sbilanciata × 13 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19719 `Ca <- (Al<=0.1, ID<=6, K<=1.5, Mg<=1.5, Si<=0.8) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19723 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20953 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #19738, #21174 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19739 `Ca <- (Al<=0.3, Ba<=0, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21397 `Ca <- (Al<=0.1, ID<=4, K<=1.5, Si<=0.5) [RHS<=2]` | #19743, #20494, #20939 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19745, #20489, #20493, #20541, #20842, #21053, #21270, #21382, #21383, #21492 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20659 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=1.5) [RHS<=2]` | #19752, #19999, #20332, #20666, #20675, #20676, #21097, #21181 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19753, #19755, #20333, #20660, #20662 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #19758, #20001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20260, #20702 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #20003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19763 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20006 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20567 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0) [RHS<=2]` | #19768, #19877, #19883, #19928, #19930, #19931, #19940, #20288, #20289, #20627, #20746, #20748, #20861, #20865, #20876, #20962, #20969, #20971, #20972, #20973, #21258, #21361, #21392, #21525, #21553 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19801, #19803, #20236, #20371, #21190 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19772, #19788, #20232, #20233, #20234, #21192, #21529 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19861, #19873, #19874, #20010, #20066, #20201, #20202, #20291, #21193, #21205 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #19778, #20011, #20301 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20213, #21550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207, #21359 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20773 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #19789, #19929, #20669, #20841, #20980, #21474 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19808, #19809, #20218, #20656, #20658, #20692 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #20694, #20697 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20657 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19802, #19893, #20696, #20698 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19805, #20230, #21220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19810, #19838, #19854, #19888, #20207, #20208, #20210, #20216, #20303, #21208 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #20262, #20512, #20685, #20754, #21104, #21105, #21119 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #20578, #21245 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19813, #19832, #20271, #20272, #20274, #20275 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19923 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=3) [RHS<=2]` | #19814, #20198, #20258 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20047, #20197, #20199, #20273 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #19818, #20016, #20017, #20305 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19824 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20031, #20863, #20975, #21527 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21530 `Ca <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #19828, #19865, #19866, #20302, #21540 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19964 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.5, Type<=3) [RHS<=2]` | #19833, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19904, #19966, #20306, #21186 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19855 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #20041, #20043 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19856, #19859 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19857, #20220, #20228, #20229, #21188, #21216 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20268 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074, #20269 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19891 `Ca <- (Al<=0.7, K<=1, Mg<=0.3, Na<=0.6, Si<=1.3) [RHS<=2]` | #20261 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19897, #19901, #20093, #20270, #20304 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21148 `Ca <- (K<=1.2, Mg<=1.5, Na<=0, Si<=0.1) [RHS<=2]` | #19899, #20127, #21153 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19955 `Ca <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=1.3, Type<=4) [RHS<=2]` | #19903, #19927, #19935, #20760 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20517 `Ca <- (Al<=1.1, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19908, #21135 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19969 `Ca <- (Al<=0.1, Mg<=1, Na<=1.5, Si<=0.1, Type<=4) [RHS<=2]` | #19912, #19968, #19970, #20321 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #19926, #20131, #20142, #20144 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19934, #20731, #20825, #20967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19959, #20246, #20251, #21185 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19953 `Ca <- (Al<=0.3, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #20247 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19957, #20250, #21108 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20237, #20256, #20257, #20308 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19962 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19967, #20123, #20188, #20916, #21311 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19975, #20157 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19977 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #20152, #20154 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20665 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=2]` | #19997, #20186 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20000 `Ca <- (Al<=0.5, Ba<=1, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #20005, #20239, #20661, #20667, #20678, #20852, #20981, #21524 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013, #20855 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20856 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=2]` | #20008, #20867 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20014 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #20061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21250 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=1.5, Si<=0.7, Type<=4) [RHS<=2]` | #20029, #20076, #21211 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20051 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=1.4) [RHS<=2]` | #20062, #20088, #20096, #20101, #20102 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #20054 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20064, #20862, #20870, #20874 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20073 `Ca <- (Al<=0.4, Ba<=1, K<=1.3, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #20098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20097 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #20108, #21202 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20116, #20395, #20396, #20602, #21505 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393, #20400, #20486, #21266, #21396 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20114, #20779 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20132, #20137, #20185, #20323, #20324, #20621, #20625, #20626, #20851, #21356, #21366, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20126 `Ca <- (K<=1.2, Mg<=0, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20282 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20192, #20193 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #20139, #20849 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20141 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20319, #21116 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20145, #20149, #20156, #20245, #20249, #20266, #20277, #20279, #20316, #20317 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20161, #20240, #20241, #20242, #20281, #21130 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20543 `Ca <- (Ba<=1, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20166, #20530, #20544 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #20170, #20437, #21471 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20172 `Ca <- (ID<=14, K<=0.2, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20205, #20283, #20285, #20287, #20292, #20293, #20300, #20964 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20215 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20221, #20551, #20674, #20689, #20705, #20752, #21217, #21218, #21219 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20728 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3, Si<=1.4) [RHS<=2]` | #20238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20253 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20280, #21128 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #20290, #20982 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20328, #21099, #21120, #21121, #21140 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #20331, #20586, #21346, #21347, #21350, #21438, #21443 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #20338, #21122, #21138 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21070, #21123, #21137 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20347, #20670, #21319, #21456, #21486 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20355 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #20403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20356 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #20357, #20839, #20948, #20958, #21086 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20360 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #20404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20375 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.5, Si<=0) [RHS<=2]` | #20554, #20984 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20413, #20519, #21457 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20408, #21115, #21336, #21433, #21434 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21113, #21338, #21440, #21441 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20410 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #20923, #21112 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20503, #21334 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21442, #21445, #21447 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20426 `Ca <- (ID<=9, K<=1.1, Mg<=0.8, Na<=0.8, Si<=1.5) [RHS<=2]` | #20418, #20433, #21027 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21370 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #20423 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21464 `Ca <- (Al<=0, ID<=14, K<=0.3, Na<=0.4, Type<=1) [RHS<=2]` | #20442, #21472 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21096 `Ca <- (Ba<=0, ID<=13, K<=1.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20462, #20475, #20812, #20817, #21041 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #20470, #21419 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20480 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #21411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #21282, #21512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #20500, #20891, #21412 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21349, #21452, #21454 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20924, #20926, #21101, #21102, #21106, #21125 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20534 `Ca <- (Al<=0.4, ID<=13, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #20531, #20535, #20537, #20539 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21146 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #20555, #21476 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21290 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #20607, #21178, #21309 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #20761, #21495 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20638, #20805 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #21171 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649, #20806, #21091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21088 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #21480 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #21213 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #20759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20718 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.3, Si<=1.5) [RHS<=2]` | #21248 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #20730, #20733, #20734, #20745, #20966 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20771 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #21481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21075 `Ca <- (Ba<=1, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20788, #20795, #20992, #21009, #21010, #21076, #21084 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20803, #21166 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21092 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20813, #21033 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20837 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.1) [RHS<=2]` | #20878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20847 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #20909 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #20859, #20868, #20977 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20864, #20974 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20945 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #20946, #20950 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #21109, #21124, #21127 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21324 `Ca <- (Al<=0, Mg<=1, Na<=1.5, Type<=0) [RHS<=2]` | #21111, #21365 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21312 `Ca <- (Al<=0, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #21117 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21304 `Ca <- (Ba<=0, ID<=14, K<=1.5, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21305, #21307 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #21432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21564 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #21566, #21793, #21797, #21838, #21942, #22076, #22109, #22541, #22777, #22862, #22931, #23034, #23058, #23121, #23130, #23138, #23139, #23189, #23298, #23350, #23387, #23485, #23486, #23573, #23580, #23584, #23801 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23252 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23633, #23759, #23760 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23104 `Ca <- (Al<=0.1, K<=1, Mg<=1.4, Na<=0) [RHS<=1]` | #21569, #23468, #23476 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23197, #23221, #23244, #23551, #23758 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #22919, #23205, #23561 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #21853, #22130, #22255 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21841, #22131 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23126 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21576, #21577, #21596 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21579 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #23048, #23690 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #23594 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #22066 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21613, #21615, #21618, #21835, #21844, #22093, #22174, #22190 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21708, #22242 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21721, #21848, #23598 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21842, #22132 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22280 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #21590, #22070, #22142, #22278, #22279, #22322 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23059 `Ca <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #21591, #21616, #21664, #21685, #21715, #21766, #22991 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21592 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #21593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21594, #21597, #22149, #22159, #22297 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21595 `Ca <- (Al<=0.5, ID<=9, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #22075, #22980 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23127 `Ca <- (Al<=0, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #21598, #21599, #21603, #21605, #21917, #23705 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23137 `Ca <- (Al<=0.8, ID<=8, Na<=0, Si<=0.3) [RHS<=1]` | #21600, #21601, #21710, #21757, #21758, #21817, #22071, #22085, #22179, #22192, #22202, #22203, #22204, #22776, #22855, #22867, #22973, #23010, #23062, #23069, #23070, #23087, #23188, #23275, #23276, #23515, #23603, #23804 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #21604, #22184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21644 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #21608, #21620, #21648, #21676, #21862, #21864, #22241, #22319, #22323, #23022, #23041, #23043, #23056, #23589, #23621, #23624 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #21610, #21735, #21751, #22033, #22173, #22189, #22193, #22993, #23071, #23239, #23604 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21611 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=1]` | #22987, #23065 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #21694, #22105, #22988, #22995, #23045, #23073, #23074, #23095, #23097, #23098, #23186, #23274, #23357, #23429, #23431, #23442, #23444, #23456, #23457, #23488 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23049 `Ca <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21614, #23015, #23086 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23050 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21617, #22194, #23054, #23060, #23061 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21625 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21619, #21626 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23052, #23055 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23092 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #21622, #22303, #22969, #22990 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #21623 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21624 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21907, #21927, #22261 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21631, #21670, #21916, #21945, #22267, #23697 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21632 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.7, Type<=0) [RHS<=1]` | #21932, #21940, #22344 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21931 `Ca <- (Al<=0.1, ID<=11, K<=0, Na<=0.4, Si<=1.5) [RHS<=1]` | #21634, #22345, #22371 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21635 `Ca <- (Al<=0.3, ID<=11, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21911, #22290 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21637 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21906, #22134, #22343, #23491, #23586, #23641 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21946, #23038 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21641 `Ca <- (Al<=0, ID<=9, K<=1.3, Si<=0.2, Type<=0) [RHS<=1]` | #21659, #22275, #23039 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21642, #21955, #21962 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21647, #21691, #21858, #21861, #21871, #21958, #22111, #22259, #22262, #22264, #22285, #22307, #22315, #22335, #22520, #22592, #22692, #22774, #23166, #23336, #23340, #23362, #23363, #23440, #23459, #23503, #23509, #23572, #23622, #23702, #23708, #23726, #23729, #23734, #23735 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #21649 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=1.1) [RHS<=1]` | #21782, #21863, #22332, #23169, #23287, #23461, #23623 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21651, #22331 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #21652, #21683, #23505, #23877, #23878 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21654 `Ca <- (Al<=0.2, Ba<=0, ID<=13, Mg<=1.5, Si<=0.2) [RHS<=1]` | #23374 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21656, #21665, #22269, #22300, #22336 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768, #22122, #22213, #22274 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675, #22254, #22276 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21662 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21661, #21667, #23508 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #22277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21668, #22330 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21669 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22101 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #21671, #23272, #23427 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21673 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.5) [RHS<=1]` | #21672, #22299, #22304 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22305 `Ca <- (Al<=0, ID<=9, K<=1.3, Mg<=0.9, Si<=1.5) [RHS<=1]` | #21674, #22338, #22356 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #22324, #22325 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23713 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #21679, #21965, #21968, #22112, #22341, #23026, #23089, #23364, #23382, #23574, #23694, #23723, #23730, #23876 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21680, #21748, #21762, #21765, #22210, #23014, #23084 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21681 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #22326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21687 `Ca <- (Al<=0, Ba<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1]` | #22282, #22339 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21688 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=0.4, Si<=1) [RHS<=1]` | #22340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21966 `Ca <- (Al<=0.5, ID<=1, K<=1.3, Na<=1.5, Si<=0.9) [RHS<=1]` | #21689, #21794, #22110, #22284, #22366, #22367, #22368, #23688, #23693, #23879, #23880, #23881 | condizione ridondante × 7; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21690, #21697, #22117, #22139, #22265, #22287, #22321, #23418, #23423, #23425, #23426, #23439, #23464, #23510 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #23286, #23356, #23428, #23463, #23465 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21695, #23420, #23516 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #22983, #22999, #23176, #23432 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21700 `Ca <- (ID<=5, K<=1.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #23096, #23277, #23358, #23436 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23181, #23489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21703 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #23359 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #21705, #22135, #23640, #23674 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23187 `Ca <- (ID<=1, K<=1.3, Mg<=0.4, Na<=0.8) [RHS<=1]` | #21706, #23273, #23443, #23447 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #23149, #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23067 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21712 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.4) [RHS<=1]` | #23375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #21713, #21828, #22090, #22236, #22960, #23689 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23270 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1]` | #21714, #23369 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21960 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=1]` | #21716, #22256 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21728 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.1) [RHS<=1]` | #21722, #21724, #21725, #21726, #21727, #21729, #21730, #21781, #23646, #23647, #23677 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22153 `Ca <- (Al<=0.2, ID<=7, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.5) [RHS<=1]` | #21723, #22250 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22180, #22225, #23672 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21732 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #21832, #22092, #22161, #22164, #23156 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #21733, #22171, #23044, #23587 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21736, #23023, #23025 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21737, #21738, #21759, #21777, #22205, #22235, #23011, #23024, #23082, #23435, #23441 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21815 `Ca <- (ID<=15, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #21739, #21834, #22063, #22163, #22957, #23161, #23162, #23163 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22364 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21740, #23493, #23678 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21741 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #21747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21742, #22178, #22196 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756, #22183, #22200, #23081 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23075 `Ca <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #21744, #23042 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21745 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #23360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22206 `Ca <- (Al<=0.4, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #21746, #21760, #22133, #22177 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #22187 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750, #22188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21752 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #23599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753, #22195, #23078 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754, #23027 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21755 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.7) [RHS<=1]` | #22197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21769 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21819 `Ca <- (ID<=9, K<=1.3, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #21771, #21831, #22086, #22222, #22238 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #21779, #22229 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21774 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21778, #22198, #23006, #23080 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21780, #22226, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22971 `Ca <- (ID<=2, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #21783, #22989, #23072, #23600 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785, #21969, #23313 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21855 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #21788, #21868, #21896, #22035, #22046, #22054, #22056, #22933, #23108, #23831 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21790, #21904, #23124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21791, #23267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23803 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #21796, #22106, #23064, #23134, #23285, #23581 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21953, #23185 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800, #21920, #22143, #23036 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22293 `Ca <- (Al<=0.7, ID<=4, K<=0.1, Mg<=1.5, Si<=0.3) [RHS<=1]` | #21802, #22114, #22115, #22294, #22972 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22151 `Ca <- (Al<=0.5, ID<=10, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9) [RHS<=1]` | #21803, #22073 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21805, #22081, #22084, #22088, #23685 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21806, #23686 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21807 `Ca <- (ID<=6, K<=1.1, Mg<=0.6, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #21808, #21816, #22080, #23152, #23687 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21818, #21823 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21812 `Ca <- (ID<=15, K<=0.5, Mg<=0.4, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21814 `Ca <- (ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21820 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #22223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22219 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165, #22221 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22237 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=1]` | #21822, #21830, #22162, #22239 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21824 `Ca <- (ID<=7, K<=0.4, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #22087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21829 `Ca <- (ID<=5, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.1, Type<=0) [RHS<=1]` | #21825, #22958, #23164 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21826 `Ca <- (ID<=15, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #23643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21827 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21845 `Ca <- (Al<=0.7, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22068, #22955 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21846, #21847 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22124 `Ca <- (ID<=7, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #21849, #21850 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21877 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=0.4, Si<=0.7) [RHS<=1]` | #21866, #23321 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #21872, #22470, #23236 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22913 `Ca <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #21870, #21893, #22392, #22393, #22394, #22410, #22432, #22521, #22522, #22523, #22560, #22569, #22570, #22604, #22746, #22747, #22748, #22749, #22750, #22914, #22915, #22935, #22950, #23316, #23317, #23348, #23637, #23638, #23732, #23814, #23838, #23850 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22380, #22389, #22425, #22602, #22638, #22722 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22951 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #21875, #21887, #21898, #22465, #22513, #23264, #23859, #23866 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21878, #21902, #23199, #23212, #23322, #23323, #23536 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22922 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #21879, #22059, #22401, #22431, #22573, #22783, #22905, #22943, #23107, #23338, #23341, #23393, #23817, #23830 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21895, #23209, #23631, #23754 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22945 `Ca <- (Al<=0, K<=0.4, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21881, #21894, #21900, #22443, #22458, #22824, #22833, #23343, #23822 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21883 `Ca <- (Al<=0, Ba<=1, K<=0.1, Mg<=1.3, Si<=0.9) [RHS<=1]` | #22714 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21886 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #21897, #22605, #22635, #22708, #23339, #23559 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23299 `Ca <- (Al<=0, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #21888, #22451, #23768 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21889 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #22421, #22789 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #21892, #22618, #22791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22456 `Ca <- (Al<=0.3, K<=1, Mg<=0.7, Na<=1.4, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22474, #22706, #22850, #22889, #23861 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21905, #21923, #22129, #23709 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21908 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=1.4, Si<=0.7) [RHS<=1]` | #21930, #21961, #22347, #23035 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21913 `Ca <- (Al<=0.3, ID<=3, K<=0, Na<=0.1, Si<=1.5) [RHS<=1]` | #23017, #23033 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21918 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=1]` | #21921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21919, #21963, #21964, #23424, #23512, #23714 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #21929, #22240 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23717 `Ca <- (Al<=0, ID<=15, K<=0.1, Si<=0.2) [RHS<=1]` | #21933, #21936, #23780 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22981 `Ca <- (ID<=15, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.1) [RHS<=1]` | #21934, #23111, #23114 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21935 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #21937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21939 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1]` | #22975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23722 `Ca <- (Al<=0.2, ID<=2, K<=1.3, Si<=0.2) [RHS<=1]` | #21944 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23132 `Ca <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0) [RHS<=1]` | #21956, #22519, #22527, #22561, #22571, #22585, #22781, #23133, #23142, #23635, #23681, #23682, #23778, #23784, #23785 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21957 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23731 `Ca <- (Al<=0.7, ID<=1, K<=1.3, Si<=0.4) [RHS<=1]` | #21967, #22778, #22966 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21970 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.5, Na<=0.8, Si<=0.4, Type<=1) [RHS<=1]` | #21972, #22004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23292 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #21971, #22041, #22047, #22055, #22381, #22398, #23315, #23812 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #23213, #23539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21975, #22645 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22607 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #21976, #22634, #23326, #23333 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22642, #22678, #22713 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #22002, #22691 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979, #22625, #22661 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980, #23328 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22704 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #21983 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21984 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #21996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22664, #22689 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23347 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1]` | #21987, #21997, #22001, #23314, #23349 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21988, #21990, #22676, #22680 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999, #22000, #23210, #23632 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #23819 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22720 `Ca <- (Al<=0.1, Ba<=1, K<=0.9, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #23319, #23327 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23793 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22010, #22028, #22580, #23558 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22011 `Ca <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22755, #22758, #22859, #23556, #23740, #23751 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22550 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22012, #22581 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22016 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.1, Si<=0, Type<=0) [RHS<=1]` | #22017, #22553, #22568, #23201 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22018 `Ca <- (Ba<=1, Mg<=1.4, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #22036, #22556, #22582, #22756, #22757, #22860 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23308 `Ca <- (K<=0.2, Na<=0, Si<=0.2, Type<=0) [RHS<=1]` | #22019, #22039, #22557, #22590, #22769, #23309, #23355 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22765 `Ca <- (K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22020, #22579 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22095 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #22022, #22032, #22038, #22390, #22953, #23100, #23102, #23289, #23301, #23307, #23354, #23756, #23762 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22023, #22382, #22391, #22450, #22487, #22489, #22505, #22536, #22853, #22854, #22894, #23147, #23813, #23825, #23871 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #22700 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22026 `Ca <- (Ba<=0, K<=0.3, Mg<=1.4, Na<=0, Si<=0.6) [RHS<=1]` | #22388, #22497, #22662 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23782 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0, Si<=0.2) [RHS<=1]` | #22027, #22379 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22029 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #22868, #23241, #23748 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22030 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22044 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #22053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22045 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #22736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22048, #23858 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22920 `Ca <- (Al<=0.1, Na<=0, Si<=0.6, Type<=1) [RHS<=1]` | #22058, #22413, #23203, #23377, #23763 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23297 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.4) [RHS<=1]` | #22061 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22062 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #22959, #23159 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23068 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1]` | #22072, #22074 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #22077 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22082 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22108, #23487 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23448 `Ca <- (Al<=0, ID<=1, Si<=0.9) [RHS<=1]` | #22099, #23680 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23178, #23281, #23462 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22113 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22369, #22370, #23696, #23882 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22116, #22295, #22320 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22361, #22362, #22363, #23371, #23376, #23874 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22152, #22248, #22310, #22329, #22365, #23649 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22127 `Ca <- (ID<=4, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22140, #22266, #23422 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #22128, #23720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22136 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=1]` | #23590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #22137 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22967 `Ca <- (ID<=7, K<=0, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=1]` | #22138, #22244, #22249, #22979, #23610 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23417 `Ca <- (Al<=0, ID<=15, K<=1.3, Mg<=0.6, Na<=1.5) [RHS<=1]` | #22141, #22156 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22145 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Mg<=1.1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148, #22251, #22252, #22253 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22154, #22155, #22157, #22158 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22160 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22170 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22166, #22168, #22169 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22167 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22181 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #22234, #23601, #23605 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #22182 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23004 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22191 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22207 `Ca <- (Al<=0.4, ID<=10, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22208 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22211 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22214 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22216, #22977 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22217, #23611 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22218 `Ca <- (Al<=1, ID<=8, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #23612, #23617 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23155, #23670 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #22227, #23596, #23606, #23655 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22245 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22956, #23158, #23160, #23644, #23645, #23663 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22309 `Ca <- (Al<=0.3, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22246 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22257, #22633 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22272 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.9, Si<=1.3) [RHS<=1]` | #22270, #22271, #22281, #22333, #22337, #22349 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22292 `Ca <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22273, #22348 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22286 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #22291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #22296, #23018, #23438 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23721 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #22308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22334, #23504 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22317, #23372, #23373 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23498 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=0.9, Si<=1.2) [RHS<=1]` | #22350, #22353, #22354, #22355, #22357, #22358, #23496, #23497, #23499, #23501 | sbilanciata × 10 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22352 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=1]` | #23490, #23500 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22360 `Ca <- (Al<=1, ID<=11, K<=0.5, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #23873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22372 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.6, Na<=0, Si<=0.6) [RHS<=1]` | #22496, #23204, #23745 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #23816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383, #22599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22385 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #22384, #22593, #22596, #22600 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22387 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Na<=0.5, Si<=0.5) [RHS<=1]` | #23312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22429, #22437, #22438, #22466, #22481, #22512, #22514, #22840, #22851, #22890, #22891, #23862 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23744 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0) [RHS<=1]` | #22412, #22632 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22416 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.5) [RHS<=1]` | #22415, #22575 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #23220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22647, #22790 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22420 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #22615 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22509 `Ca <- (Al<=0.4, K<=0.1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22424, #22486, #22510, #22535, #22699, #23857, #23869, #23870 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23480 `Ca <- (K<=0.3, Mg<=1, Na<=0.3, Si<=0) [RHS<=1]` | #22430, #22502, #23202 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22566, #22587, #22827 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22449 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22445, #22446, #22492, #22825, #22826, #22829 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23777 `Ca <- (Al<=0.4, Mg<=1, Na<=0.4, Si<=0) [RHS<=1]` | #22440, #22529, #22539, #22572 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22944 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #22441, #22442, #22444, #22459, #22780, #22822, #22823, #22942 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22828 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22574 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22457, #22528 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #22515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22665, #23234 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22480, #22717, #23245 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22495 `Ca <- (Al<=0.2, K<=1, Mg<=0.6, Na<=0, Si<=0.9) [RHS<=1]` | #22848, #22849, #23250, #23757 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22887, #23562 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22532, #23860 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23251 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22516, #23243 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23636 `Ca <- (Al<=0.4, Mg<=1, Si<=0, Type<=1) [RHS<=1]` | #22525, #22588, #23247, #23402 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22526 `Ca <- (Al<=0.1, K<=0.8, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #22723, #22907 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22531, #23254, #23563 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22533, #22534 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22565, #23227, #23543 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #22551, #22552, #23847 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22567, #22577, #22589 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23578 `Ca <- (ID<=15, K<=1.3, Na<=0.1, Si<=0) [RHS<=1]` | #22578, #22586, #22782, #23776, #23796, #23797 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22595 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=1]` | #22654, #22703, #22716, #23325 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23346 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1, Si<=0.3, Type<=3) [RHS<=1]` | #22597, #22715 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22598 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22655, #22721 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #22693, #22694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22606 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22639 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1, Na<=0.3, Si<=0.9) [RHS<=1]` | #22608, #22629 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #22613, #22614, #23335 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22616 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22646 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.1) [RHS<=1]` | #22619, #22695 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22620 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23331 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Si<=1.4, Type<=2) [RHS<=1]` | #22623, #22630, #22631, #22688, #23330, #23332, #23337 | sbilanciata × 7 |
| RHS=Ca, soglia 1 | #22624 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #22648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22626 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #22636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22641 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22652, #22675, #22685 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22671, #22672, #22684 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22673 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.5, Si<=1) [RHS<=1]` | #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22677 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23192 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22707 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23334 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #22719, #23400 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #22724, #23053, #23799 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23148 `Ca <- (Al<=0.8, Fe<=0, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #22726, #22961, #22962, #23798 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22727 `Ca <- (K<=0, Mg<=1.1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22730, #22743, #22795, #22897, #22903 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22728, #22729, #22742, #22771, #22772, #22873, #22877, #22882, #22895, #22899, #22900, #22901, #22902 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22785, #22896 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22911 `Ca <- (K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22739 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22741 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #22792 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23848 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23834 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #23863, #23865 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22754, #22881 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22762 `Ca <- (K<=0.3, Mg<=1.4, Na<=0, Si<=0.9, Type<=0) [RHS<=1]` | #22869 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22842, #22865, #22875, #22883 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22871, #22872, #22876 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22770, #23453, #23467 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23177 `Ca <- (ID<=2, K<=0.2, Mg<=0.4, Na<=1.3) [RHS<=1]` | #22773, #23434, #23575 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22831 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22811 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22787, #23868 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23841 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22802, #22804, #22805, #22806, #22807, #22808, #22838, #23826, #23835, #23837, #23840, #23844 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23836 `Ca <- (Al<=0, K<=1.3, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22798, #22803, #23466 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23827 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1]` | #22810 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23872 `Ca <- (Al<=0.1, K<=0, Mg<=1.1, Si<=1.5, Type<=0) [RHS<=1]` | #22817 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22830 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22864, #23520 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23538 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22835, #22837 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22841, #23545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22843 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22866, #22892 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22863 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23398 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22916, #23399, #23526, #23529 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22917, #23475, #23524, #23525, #23527, #23528, #23567 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23484 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #22923, #22928, #22929, #22998, #23172, #23583 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23385 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #22932, #22963 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23030 `Ca <- (ID<=10, K<=0.4, Mg<=0.4, Na<=0.2, Si<=0.4) [RHS<=1]` | #22974, #22985, #22986 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22976, #22997 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #23003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23001 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23007 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #23607 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23012 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #23083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #23016 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #23085, #23616 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23460 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23032, #23591, #23592 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23129 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #23140, #23582 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23153 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #23658, #23668 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23154 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #23669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23280, #23283, #23458 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23183 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #23437 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23198 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #23541 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #23206, #23214, #23540, #23549 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #23211, #23216, #23217, #23218, #23232, #23246, #23412, #23548 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #23560 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23229, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23256 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #23396 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23266 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #23792, #23810, #23833, #23849, #23864 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #23304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23433 `Ca <- (Al<=0.1, ID<=2, K<=1.3, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23271, #23278, #23279 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23284, #23445, #23446 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23318 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #23320, #23537 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23370 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.9, Si<=1, Type<=0) [RHS<=1]` | #23366, #23367, #23368 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23397 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23409, #23410 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #23404, #23405, #23411, #23530, #23542, #23845, #23855 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #23679, #23684 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #23471 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23492 `Ca <- (Al<=0.5, Ba<=0, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #23513, #23514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23507 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.3) [RHS<=1]` | #23495, #23506 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23533 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=2) [RHS<=1]` | #23553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23535 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23564 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #23565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23585 `Ca <- (ID<=2, K<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23595 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=1]` | #23615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23597 `Ca <- (Ba<=0, ID<=9, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #23609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23608 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23614 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23656, #23657 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23625 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #23627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #23628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23742 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #23629, #23741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23642 `Ca <- (Al<=0.9, Ba<=0, ID<=15, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23648 `Ca <- (Al<=1.5, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #23675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23650 `Ca <- (Al<=1.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23651 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23654 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #23653, #23667 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23659 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23660 `Ca <- (Al<=0.6, Ba<=0, ID<=10, K<=0, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=1]` | #23671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23665 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #23662, #23664, #23666 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23695 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23875 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23823 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23852, #23853 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23883 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #23885, #23908, #23909, #23910, #23913, #23914, #23917, #23938, #23939, #23974, #23988, #23992, #23993, #24005, #24065, #24066, #24068, #24069, #24108, #24110, #24114, #24192, #24195, #24211, #24249, #24261, #24281, #24282, #24283, #24420, #24426, #24429, #24466, #24478, #24482, #24484, #24485, #24490 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24104 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #23890, #23949, #24028, #24148, #24220, #24328, #24344 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #23891 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0]` | #23963, #23965, #24090 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #23893 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #24319, #24381, #24382, #24386, #24391, #24393 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #24113 `Ca <- (Al<=0, ID<=1, Mg<=0.6, Na<=1.5) [RHS<=0]` | #23895, #23955, #24396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24486 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #23896, #23951, #23959, #24004, #24222 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #23912 `Ca <- (Al<=0.3, ID<=15, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0]` | #24003, #24152 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23918 `Ca <- (Al<=0, ID<=5, Mg<=0.5, Na<=0.5, Si<=0.6) [RHS<=0]` | #23962, #24131, #24163 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24475 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #23923, #23924, #24166, #24242, #24476 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24134, #24226, #24434 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24111 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23930, #24428 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24106 `Ca <- (Al<=0, ID<=2, Mg<=0.9, Na<=0.3) [RHS<=0]` | #23934, #23935, #23936, #23944, #24112, #24165, #24196, #24487, #24494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #23940 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #24157, #24158, #24443, #24473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23942 `Ca <- (Al<=0.1, ID<=6, Mg<=0, Na<=0.4, Si<=0.3) [RHS<=0]` | #24227, #24354, #24362, #24388, #24390, #24430 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24107 `Ca <- (Al<=0, ID<=3, Mg<=0.6, Na<=0.5) [RHS<=0]` | #23948, #23979, #23980, #23983, #24023, #24033, #24219 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #23952 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23953 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.1, Si<=0.2) [RHS<=0]` | #24228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23976 `Ca <- (ID<=2, K<=1.3, Mg<=0, Na<=0.1) [RHS<=0]` | #23957, #23964, #23966, #23968, #23982, #23986, #23987, #24087, #24088, #24102, #24103, #24341, #24349, #24356, #24389, #24458, #24470, #24472 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #24464 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24176 `Ca <- (Al<=0.3, ID<=14, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0]` | #23969 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24179 `Ca <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23970 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23972, #24011, #24012, #24013, #24016, #24018, #24019, #24020, #24025, #24026, #24035, #24056, #24057, #24058, #24059, #24060, #24061, #24062, #24071, #24077, #24080, #24082, #24093, #24094, #24095, #24097, #24101, #24117, #24123, #24127, #24128, #24137, #24143, #24162, #24205, #24206, #24207, #24213, #24215, #24218, #24236, #24237, #24269, #24270, #24274, #24275, #24276, #24277, #24279, #24287, #24297, #24327, #24330, #24365, #24366, #24372, #24374, #24375, #24411, #24445, #24450, #24480, #24498, #24499 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #23975 `Ca <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23989, #24305 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24105 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #24024 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24027 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24039, #24098, #24139 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24029 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24063, #24079, #24096, #24151, #24326, #24355, #24385, #24433 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24037 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24149 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24041 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #24072, #24076, #24124, #24125, #24136, #24189, #24197, #24204, #24238, #24239, #24240, #24325, #24334, #24336, #24369, #24371, #24423, #24439, #24440, #24441 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #24067, #24075 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24235, #24400, #24452, #24489, #24492 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24133 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #24321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24135, #24142, #24268, #24329, #24500 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24140, #24322, #24323, #24342 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24216 `Ca <- (Al<=0.1, ID<=2, K<=0.4, Mg<=0.1, Si<=1) [RHS<=0]` | #24141 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24150 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #24345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24155 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #24180, #24379 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24175 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24352, #24392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24447 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #24225, #24467, #24479 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24248 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24324 `Ca <- (Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #24335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24337 `Ca <- (Ba<=0, ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #24360, #24387 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24343 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24350 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #24359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24357 `Ca <- (Ba<=0, ID<=4, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24403 `Ca <- (ID<=3, K<=0, Mg<=1.4, Na<=0.5, Si<=0.1) [RHS<=0]` | #24410, #24432, #24437, #24438 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 3 | #24507 `Ba <- (RI<=1.5) [RHS<=3]` | #24502, #24503, #24504, #24506, #24508, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24513, #24514, #24546, #24564, #24658, #24723, #24758, #24815, #24867 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24515 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #24573, #24712 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24519, #24548, #24598, #24642, #24744 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24624, #24866 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24522 `Ba <- (ID<=15, Si<=0.2) [RHS<=2]` | #24617, #24619, #24620, #24662, #24673, #24935 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24523, #24524, #24525, #24531, #24534, #24691, #24790, #24843, #24886, #24898, #24908, #24910, #24911 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24529 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24530, #24690 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24601 `Ba <- (K<=1.3, Na<=0.2, Type<=3) [RHS<=2]` | #24532 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24533 `Ba <- (Al<=0.1, K<=0.8, Na<=1.1, Type<=4) [RHS<=2]` | #24740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24604 `Ba <- (K<=0.1, Na<=1.3, Type<=2) [RHS<=2]` | #24536, #24537, #24822, #24823, #24890, #24891 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24538 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #24689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24541 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24547, #24732 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24641 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24551, #24720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24670, #24905, #24913 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24550 `Ba <- (Ca<=3, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #24552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24553 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #24912, #24918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24694 `Ba <- (Al<=1.2, K<=1, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24561, #24906 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24701 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24567, #24612, #24745 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24769 `Ba <- (K<=0.5, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24647, #24703 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24570, #24630, #24698, #24711, #24765 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24755 `Ba <- (Al<=0.4, K<=1.3, Na<=0.7, Si<=0.5) [RHS<=2]` | #24571, #24580 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24572, #24581, #24629, #24767, #24784, #24829, #24830 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24775 `Ba <- (K<=1.2, Na<=0.6, Si<=1.4, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24688, #24693, #24696, #24825 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24578, #24590 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24735 `Ba <- (Al<=1, K<=0.6, Si<=0.4) [RHS<=2]` | #24577, #24592, #24700, #24770, #24772 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24584 `Ba <- (Al<=0.4, K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24779 `Ba <- (K<=1.3, Na<=0.3, Si<=1.4, Type<=4) [RHS<=2]` | #24586, #24695, #24835 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24614, #24631, #24776, #24834 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24591, #24596, #24597, #24709, #24757, #24771, #24777 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24600, #24707, #24759, #24762 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24774 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24603 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #24820 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24605 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #24810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24787 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24606, #24808, #24817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24833 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1) [RHS<=2]` | #24613, #24692, #24780 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24748 `Ba <- (Al<=0.2, K<=0.7, Na<=1, Si<=1.5) [RHS<=2]` | #24616, #24741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24902, #24907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24625 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #24850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24868 `Ba <- (Al<=0.1, Ca<=1, K<=0.7) [RHS<=2]` | #24627, #24789, #24837, #24887, #24897, #24931 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24628, #24654, #24657, #24783, #24827 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24853 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24635 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #24706 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24636 `Ba <- (Al<=0, Mg<=1.5, Type<=1) [RHS<=2]` | #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24638 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24640 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24702 `Ba <- (Al<=1, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24646, #24708, #24768, #24826 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24648 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Si<=0.6) [RHS<=2]` | #24752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24781 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24756 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24656 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24813 `Ba <- (Al<=1, ID<=1, Si<=1.5) [RHS<=2]` | #24666 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24903 `Ba <- (Al<=0.2, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24667, #24929 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | #24669 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24679 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24681 `Ba <- (Al<=1, Ca<=3, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24797 `Ba <- (Al<=0.1, K<=0) [RHS<=2]` | #24685 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24687 `Ba <- (Al<=0.2, ID<=15, K<=0.1) [RHS<=2]` | #24924 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24705 `Ba <- (Al<=0.2, K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24722 `Ba <- (Na<=0, Si<=1.5, Type<=4) [RHS<=2]` | #24941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24816 `Ba <- (Si<=0.2, Type<=0) [RHS<=2]` | #24725 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24729 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #24844 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24730 `Ba <- (Al<=0.1, Mg<=1.5, Na<=0.5) [RHS<=2]` | #24899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24896 `Ba <- (Al<=0.2, K<=1.3, Na<=0.3) [RHS<=2]` | #24733, #24892 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24842, #24884 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24841 `Ba <- (ID<=15, K<=0.5, Na<=0.6) [RHS<=2]` | #24737 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24738 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24749 `Ba <- (Al<=0.2, K<=1.1, Na<=0.6, Si<=1) [RHS<=2]` | #24926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24750 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24751 `Ba <- (Al<=0.2, K<=1.3, Na<=0.7, Si<=0.7) [RHS<=2]` | #24754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24753 `Ba <- (Al<=0.2, K<=1.3, Na<=0.8, Si<=0.6) [RHS<=2]` | #24927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24773, #24799 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24782, #24803, #24920 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24818 `Ba <- (ID<=15, K<=0.1, Mg<=1.5) [RHS<=2]` | #24785, #24840, #24852 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24943 `Ba <- (ID<=15, Na<=1.5, Si<=1.5) [RHS<=2]` | #24811, #24812 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24870 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #24819, #24934 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24828, #24959 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24832, #24921 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24851 `Ba <- (Ca<=1, Na<=0.4, Type<=0) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24862 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24937 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24863 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24885 `Ba <- (Al<=0.1, Ca<=4, K<=1.3, Type<=1) [RHS<=2]` | #24958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24904 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #24928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25245, #25264, #25920 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25028, #25255, #25899 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24965 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #25040, #25260, #25901 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #24997, #25008, #25010, #25023, #25126, #25543, #25720, #25816 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24967, #24994, #25007, #25009, #25021, #25125, #25542, #25724 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25012, #25048 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25119 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #24969, #25626, #25627, #25702 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #24971, #25025, #25061, #25063, #25133, #25471, #25476, #25483, #25869 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24972, #24975, #24985, #24986, #25069, #25111, #25113, #25114, #25118, #25275, #25288, #25289, #25314, #25374, #25375, #25479, #25487, #25489, #25555, #25606, #25617, #25694, #25699, #25734, #25735, #25744, #25806, #25836, #25911, #25913, #25914, #25915, #25916 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25254 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24973, #25470, #25877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #24974, #25062, #25070, #25115, #25475, #25478, #25804 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #24976 `Ba <- (Al<=0.6, ID<=15, K<=1.3, Si<=0.9, Type<=0) [RHS<=1]` | #24980, #25294 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977, #25158 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #24978, #25026, #25027, #25146, #25473, #25560, #25630, #25706, #25808, #25876 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24979 `Ba <- (Al<=0.6, ID<=15, K<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #25157 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24984 `Ba <- (Al<=0.1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25020, #25550 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24990 `Ba <- (ID<=11, K<=1.3, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1]` | #25291, #25493 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25696 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25096 `Ba <- (K<=0.1, Na<=1.4, Type<=0) [RHS<=1]` | #25003, #25005, #25022, #25024, #25071, #25145, #25185, #25733, #25774, #25827, #25865 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25004, #25863 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25099, #25688, #25689, #25879, #25880 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25117, #25624 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25840 `Ba <- (Ca<=1, ID<=15, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25042, #25043 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25103, #25807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25060 `Ba <- (Al<=0.6, ID<=11, K<=1.3, Na<=0.5, Si<=0.9) [RHS<=1]` | #25135, #25141 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25064, #25067, #25428, #25472, #25805, #25850, #25868, #25871, #25873, #25875 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25065, #25066, #25128, #25130, #25132, #25138, #25140, #25427 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25104 `Ba <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25068, #25700 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25584 `Ba <- (Al<=1.3, K<=1.1, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25178 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25074 `Ba <- (Al<=1, K<=1.3, Na<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25161, #25166, #25176, #25181, #25183, #25301, #25579, #25580 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25600 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #25076, #25077, #25082, #25084, #25226 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25078, #25081, #25086, #25091, #25092, #25160, #25162, #25583, #25587, #25589 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25080, #25283, #25818 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25603 `Ba <- (K<=0.6, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #25085, #25726, #25728 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25462 `Ba <- (Al<=1.3, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #25088, #25089 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25326 `Ba <- (Al<=0.4, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25090, #25464, #25581, #25585 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25719 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25098 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #25878 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25263 `Ba <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.3) [RHS<=1]` | #25101, #25112, #25469, #25568 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25545 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #25105, #25107, #25127, #25420 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #25422, #25565, #25566, #25618, #25697, #25698, #25881 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25544, #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25569, #25775, #25888 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25131 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0.3, Si<=1) [RHS<=1]` | #25139, #25426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25616 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #25134, #25690, #25693 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25424 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25148 `Ba <- (Al<=0.3, ID<=15, Si<=0.9, Type<=0) [RHS<=1]` | #25500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25149 `Ba <- (Al<=0.1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25235, #25241, #25251, #25496, #25510, #25788 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25236, #25242, #25259, #25497, #25506, #25739, #25800 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25610 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25169 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.5, Na<=1.4, Si<=0.1) [RHS<=1]` | #25167, #25168, #25180 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25835 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=1]` | #25170, #25909 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25174 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #25179, #25300 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25227 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25231, #25897 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25230, #25830, #25898 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25232 `Ba <- (Al<=0.4, Mg<=1.5, Na<=0.5, Si<=0.9, Type<=0) [RHS<=1]` | #25567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25481 `Ba <- (Al<=0.4, ID<=11, Na<=0.4, Si<=1.4) [RHS<=1]` | #25233, #25234, #25239, #25491, #25492 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25240, #25488, #25498 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25262 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.5) [RHS<=1]` | #25244, #25249, #25490, #25787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25248, #25484, #25494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25250, #25313 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25252 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25253 `Ba <- (Ca<=2, ID<=2, Na<=0.8, Si<=1.5) [RHS<=1]` | #25908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25274, #25282, #25290, #25466, #25604, #25609, #25932, #25943 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25279 `Ba <- (K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25284, #25302 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25930 `Ba <- (Al<=0.8, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25280, #25287, #25304, #25306, #25931, #25933, #25935, #25937, #25941 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25286 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #25285, #25305, #25927, #25929, #25936 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25293 `Ba <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25817, #25832 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25421, #25455, #25456, #25457, #25460, #25540, #25541, #25557, #25619, #25620, #25717, #25746, #25749, #25825, #25861, #25864 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25443 `Ba <- (Al<=0.1, ID<=1) [RHS<=1]` | #25712 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25820, #25926 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #25467 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25474 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #25837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25477, #25554, #25803 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25480, #25486, #25710, #25838, #25851, #25853, #25886 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25482 `Ba <- (Al<=0.1, ID<=11, Na<=0.5, Si<=1.4) [RHS<=1]` | #25615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25502 `Ba <- (Al<=0.4, Ca<=3, ID<=6, Si<=1.5) [RHS<=1]` | #25503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25796 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #25529, #25860 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25556 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25558 `Ba <- (ID<=15, K<=1.3, Si<=0.1) [RHS<=1]` | #25704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25613 `Ba <- (Al<=0.2, ID<=15, K<=0.7, Na<=0.3) [RHS<=1]` | #25882 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25625 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25614, #25678, #25691, #25692, #25695, #25885 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25676 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #25681, #25824, #25862 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25815 `Ba <- (Al<=0.7, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1]` | #25679 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25849 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25713 `Ba <- (Al<=0.7, ID<=1, Si<=1.5) [RHS<=1]` | #25802 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25854, #25874 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25725 `Ba <- (Al<=0.6, K<=1.3, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25730 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #25855 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25786, #25792, #25793, #25795 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25922 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #25852 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25857 `Ba <- (Al<=0.1, Ca<=1, ID<=11, Mg<=1.4) [RHS<=1]` | #25858, #25884 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25939 `Ba <- (Al<=0.8, K<=1.3, Mg<=1, Si<=0.1, Type<=1) [RHS<=1]` | #25940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #25948, #25950, #25951, #25952, #26034, #26057, #26058, #26061, #26174, #26178, #26183, #26232, #26249, #26250 | condizione ridondante × 14 |
| RHS=Ba, soglia 0 | #25956 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #25949, #25953, #25958, #26014, #26015, #26026, #26027, #26030, #26032, #26040, #26059, #26090, #26098, #26137, #26172, #26211, #26214, #26240, #26243, #26244, #26245, #26248 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26023 `Ba <- (Al<=0, ID<=9, K<=1.3, Mg<=0.6, Na<=0.8) [RHS<=0]` | #26065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26028, #26029, #26060, #26242 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26281 `Fe <- (Type<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26279 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26392, #26422, #26469, #26470, #26573, #26576, #26577 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26285, #26342, #26410, #26424 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26331 `Fe <- (Al<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26290, #26291, #26295, #26314, #26326, #26449 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26332 `Fe <- (Al<=0.4, Mg<=1.4, Si<=0.2) [RHS<=0]` | #26292, #26315, #26327 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26294, #26378, #26541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26297 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #26608 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26379, #26405, #26441 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26593 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26316, #26563 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26302, #26303, #26309, #26310, #26329, #26335, #26406, #26414, #26417, #26418, #26419, #26446, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 15; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26556 `Fe <- (Ca<=1, ID<=9, Si<=1.5, Type<=0) [RHS<=0]` | #26304, #26305, #26471, #26536, #26613 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26311, #26340, #26396, #26498, #26516 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26318, #26319, #26323, #26354, #26357, #26358, #26374, #26384, #26407, #26524, #26529, #26535, #26540, #26586, #26595 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26321, #26385, #26503, #26504 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26478 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #26322 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26366, #26584 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26330, #26564, #26591 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26334 `Fe <- (Al<=0.7, Mg<=1.5, Si<=0) [RHS<=0]` | #26440, #26570 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26473 `Fe <- (K<=0.1, Si<=1.5, Type<=2) [RHS<=0]` | #26336, #26387, #26388, #26390, #26416, #26483, #26525, #26530, #26532, #26567 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26337, #26394, #26428, #26430, #26431, #26582, #26583 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26338, #26346, #26460, #26461, #26513 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26344 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26364, #26427, #26548, #26575, #26578 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26347, #26370, #26551, #26553, #26581 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26348, #26368, #26451, #26459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26465 `Fe <- (Al<=0.2, Ca<=0, Na<=1.5) [RHS<=0]` | #26349, #26519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26555 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #26350, #26518, #26546, #26547, #26557, #26614 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26353, #26356, #26373, #26376, #26377, #26386, #26420, #26505, #26506, #26507, #26531, #26560, #26565, #26568, #26589, #26590, #26592 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26360 `Fe <- (Al<=0.8, Ca<=1, Na<=0, Si<=0.7) [RHS<=0]` | #26437, #26497, #26527 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26365 `Fe <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.4) [RHS<=0]` | #26549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26367 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26371 `Fe <- (Al<=0.2, Mg<=1.5, Type<=1) [RHS<=0]` | #26425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26499 `Fe <- (ID<=15, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26372, #26490 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26421 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #26381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26481, #26566, #26571 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435, #26485, #26487 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26398, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26520 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26426, #26462, #26552, #26580 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26432, #26493, #26542, #26544 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26433, #26511, #26543, #26545 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509, #26616 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26450 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #26597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26603 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #26605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26625 `Type <- (Fe<=15) [RHS<=6]` | #26619, #26620, #26621, #26622, #26623, #26624, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638, #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26639, #26640, #26642, #26643, #26645 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #26651 `Type <- (Al<=0, K<=0.5, Si<=0) [RHS<=4]` | #26648, #26649, #26650, #26652, #26654, #26655, #26656, #26657, #26658, #26660, #26662, #26665, #26666 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 4 | #26659 `Type <- (Al<=0.2, Mg<=0.4, Na<=0, Si<=0.3) [RHS<=4]` | #26653, #26661 | condizione ridondante × 2 |
| RHS=Type, soglia 3 | #26668 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #26670, #26671, #26672 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26675 `Type <- (ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #26674, #26768 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26691, #26700, #26701, #26712, #26713, #26715, #26730, #26732, #26741, #26766 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26699 `Type <- (Al<=0, K<=0, Si<=0) [RHS<=2]` | #26679, #26683, #26684, #26685, #26686, #26687, #26688, #26690, #26693, #26695, #26697, #26703, #26704, #26706, #26708, #26716, #26719, #26722, #26723, #26725, #26727, #26729, #26731, #26733, #26735, #26738, #26739, #26740, #26744, #26747, #26751, #26753, #26760, #26762, #26763, #26769, #26770, #26771, #26772, #26773 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26726, #26750 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26702 `Type <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=2]` | #26689, #26717, #26720, #26737, #26756 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26748 `Type <- (Ca<=0, Na<=0.1, Si<=0) [RHS<=2]` | #26692, #26694, #26696, #26698, #26705, #26711, #26721, #26724, #26728, #26736, #26755, #26758, #26759 | condizione ridondante × 13 |
| RHS=Type, soglia 2 | #26709 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #26757 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26764, #26765 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26718, #26754 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26961 `Type <- (Al<=0.8, Ca<=1, ID<=3) [RHS<=1]` | #26774, #26898 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26939 `Type <- (Ca<=2, ID<=3, Mg<=1.5) [RHS<=1]` | #26775, #26845, #26899, #26921, #26943, #27018 | sbilanciata × 6 |
| RHS=Type, soglia 1 | #26965 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #26776, #26981, #27007, #27072, #27099 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26982, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26972 `Type <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1]` | #26778, #27074 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26779, #26964, #26980, #27071, #27088 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26968 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #26780, #26838, #26957, #26963, #26971, #26983, #26995, #27006, #27033, #27075, #27098 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26786, #26960, #26986, #27057 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26801, #26969, #26973, #26984, #26999, #27059, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26904, #27060, #27082, #27084 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26789, #26790, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26911, #26920, #26929, #26935, #26942, #26947, #26948, #26949, #26954, #27012, #27016 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #27020, #27106 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26793, #26871, #26928, #26987, #27027, #27105 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26819 `Type <- (ID<=15, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=1]` | #26794 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26795 `Type <- (Al<=0.7, ID<=15, Mg<=1.4, Na<=0.8, Si<=0.9) [RHS<=1]` | #26796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26912 `Type <- (ID<=1, Mg<=1) [RHS<=1]` | #26797, #26804, #26850, #26885, #27050 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26848, #26852, #26875, #26937, #26938, #26951, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27024, #27056, #27076, #27078, #27101, #27111 | condizione ridondante × 23 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26806, #26820, #26830, #26853, #26859, #26924, #27000, #27085, #27086 | condizione ridondante × 10 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26834 `Type <- (ID<=15, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26807, #26823, #26854, #26934 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26808, #26809, #26927 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26817, #26831, #26856, #26931 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26930, #26936 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26818, #26975, #27003, #27005, #27040, #27079, #27092 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26835, #26878 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26902 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #26839, #26901 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #27043 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26842 `Type <- (ID<=10, K<=0, Si<=0) [RHS<=1]` | #26846, #26867, #26870, #26952, #26978, #27008, #27035, #27041, #27044, #27053 | condizione ridondante × 10 |
| RHS=Type, soglia 1 | #26860 `Type <- (Al<=0, ID<=15, K<=0.1, Na<=1.5) [RHS<=1]` | #26869, #26976, #26985, #27032, #27047, #27112 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #27038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #26886, #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26872 `Type <- (Al<=0.4, Ca<=1, ID<=14, K<=0.3, Na<=0.5) [RHS<=1]` | #26873, #26992, #26993 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019, #27066 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26879 `Type <- (ID<=10, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #27031 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26887 `Type <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #27046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26889, #26891 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26890, #26989 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #26900, #26944, #27029, #27081, #27087, #27102, #27108 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #26998, #27100, #27107 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27069, #27070 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26922, #26923, #27048 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27096 `Type <- (ID<=15, Na<=0.1, Si<=0) [RHS<=1]` | #26916, #26953, #26979, #27009, #27052 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26919 `Type <- (ID<=15, K<=0.4, Mg<=0.5) [RHS<=1]` | #26932, #27021, #27030 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27064 `Type <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.5) [RHS<=1]` | #26925, #27104 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27015 `Type <- (Al<=0.8, ID<=15, Mg<=0.5) [RHS<=1]` | #26933, #26945, #27026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27063, #27083 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26988, #26991 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27080 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #26996, #27004 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27017 `Type <- (Al<=0, ID<=15, Mg<=1.4) [RHS<=1]` | #27110 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025, #27067 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27113, #27278, #27316, #27325, #27410, #27436 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27114, #27437 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27129 `Type <- (ID<=1, Si<=0) [RHS<=0]` | #27115, #27118, #27121, #27124, #27125, #27126, #27128, #27136, #27137, #27138, #27143, #27144, #27161, #27162, #27167, #27169, #27172, #27173, #27175, #27177, #27178, #27179, #27184, #27185, #27188, #27194, #27196, #27202, #27205, #27210, #27211, #27212, #27217, #27225, #27226, #27231, #27232, #27233, #27236, #27237, #27239, #27240, #27241, #27243, #27244, #27245, #27246, #27247, #27258, #27259, #27260, #27262, #27263, #27266, #27277, #27282, #27287, #27289, #27291, #27292, #27293, #27296, #27298, #27302, #27303, #27304, #27306, #27307, #27308, #27310, #27322, #27324, #27328, #27330, #27331, #27332, #27333, #27334, #27339, #27341, #27342, #27343, #27344, #27345, #27347, #27348, #27350, #27351, #27356, #27357, #27358, #27359, #27360, #27363, #27365, #27366, #27367, #27368, #27369, #27370, #27371, #27372, #27377, #27379, #27380, #27381, #27382, #27384, #27385, #27386, #27388, #27390, #27395, #27396, #27397, #27398, #27399, #27400, #27405, #27406, #27407, #27408, #27418, #27422, #27432, #27435, #27442, #27444 | condizione ridondante × 128 |
| RHS=Type, soglia 0 | #27317 `Type <- (ID<=3, K<=0.4, Na<=0.2) [RHS<=0]` | #27116, #27412, #27438 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27413 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #27117, #27318, #27416, #27439 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #27320 `Type <- (ID<=2, K<=1.3, Na<=0.2) [RHS<=0]` | #27119, #27281, #27326, #27415, #27441 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27123, #27242 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27354 `Type <- (Ca<=1, ID<=2, Si<=0) [RHS<=0]` | #27122, #27166, #27168, #27170, #27183, #27190, #27195, #27200, #27204, #27252, #27312, #27323, #27327, #27329, #27337, #27340, #27362, #27364, #27375, #27401, #27440, #27443 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27133 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27127, #27141, #27147 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27319 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #27130, #27135, #27145, #27275, #27352 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27156 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27131, #27139, #27273 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27140 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #27220, #27230, #27299, #27420 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27269 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27148, #27276 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27151 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27218, #27374 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27336 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #27152, #27253, #27321, #27346, #27392, #27402, #27423 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27254, #27425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27155 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=1.4) [RHS<=0]` | #27255, #27426 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27158 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.5) [RHS<=0]` | #27428, #27431 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27159 `Type <- (ID<=3, K<=0.4, Mg<=0, Na<=1.5) [RHS<=0]` | #27430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27163 `Type <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0) [RHS<=0]` | #27214, #27215, #27286, #27378 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27174 `Type <- (Al<=0, ID<=5, K<=0.4, Na<=1.3) [RHS<=0]` | #27164, #27182, #27191, #27192, #27223, #27224, #27238, #27300, #27301, #27393, #27394, #27421 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27256 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #27165, #27311, #27391 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27235 `Type <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27171, #27203, #27207, #27283, #27290, #27355 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #27176 `Type <- (Al<=0.2, ID<=8, K<=0, Na<=0.1) [RHS<=0]` | #27383 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27180 `Type <- (Al<=0.2, ID<=8, K<=0.4, Na<=0) [RHS<=0]` | #27264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27187, #27309, #27389 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27197 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27193 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=0]` | #27206, #27208, #27249, #27250 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27198 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27248, #27294, #27295 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27213, #27219, #27221, #27251 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27216 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27222 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #27234, #27373, #27376 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229, #27427 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27272 `Type <- (Al<=0.3, ID<=5, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27267, #27270 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27271 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27280, #27335, #27409, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27297 `Type <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=0]` | #27284 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27403 `Type <- (Al<=0, Ca<=1, ID<=6, K<=0.4) [RHS<=0]` | #27288, #27305 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16488 | `Ca <- (K<=1.5) [RHS<=10]` | 2628 |
| 16489 | `Ca <- (Ba<=0) [RHS<=10]` | 2370 |

Copertura: Cov(A→B) = 75.09%, Cov(B→A) = 98.06%; il minimo è 75.09%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 13940 regole riduce il termine quadratico di circa **3.9 volte** ((27445/13940)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8036 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_1/soglia_15/rfd_potate_glass_86_1_soglia_15.csv`
