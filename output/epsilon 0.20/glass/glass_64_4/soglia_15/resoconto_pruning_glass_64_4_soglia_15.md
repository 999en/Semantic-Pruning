# Potatura semantica delle RFD — glass_64_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_64_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 12951 |
| RFD rimosse | 14494 |
| Riduzione | 52.8% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 12951 |
| Cluster con più di una RFD | 3731 |
| Cluster da una sola RFD | 9220 |
| RFD con donor set vuoto (non fuse) | 7343 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.49x |

## Lettura del risultato

La riduzione è 52.8% (14494 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3731 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1. Cluster di 11 regole; rappresentante scelta: #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12470 | `K <- (Al<=1.5, Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | 5 | 584 | 0.3307 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 12474 | `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | 4 | 608 | 0.3246 | 0.0000 | **rappresentante** |
| 12476 | `K <- (Ba<=2, Ca<=1, Na<=0.9, Type<=1) [RHS<=1]` | 4 | 566 | 0.5892 | 0.0707 | sbilanciata (somma distanze 0.5892 contro 0.3246) |

La regola #12470 ha 5 attributi LHS contro 4 di #12474, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 35 regole; rappresentante scelta: #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17330 | `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | 4 | 497 | 2.9287 | 0.0643 | sbilanciata (somma distanze 2.9287 contro 2.5659) |
| 17333 | `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | 4 | 529 | 2.5659 | 0.0000 | **rappresentante** |
| 17335 | `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | 4 | 453 | 5.1013 | 0.1493 | sbilanciata (somma distanze 5.1013 contro 2.5659) |
| 17556 | `Ca <- (K<=1, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=4]` | 4 | 594 | 3.8102 | 0.1139 | sbilanciata (somma distanze 3.8102 contro 2.5659) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17333 ha la somma di distanze minima (2.5659). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17335 (5.1013). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #12, #14, #53, #105, #349, #352 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #232 `Na <- (Ca<=0, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #19, #37, #59, #64, #69, #70, #72, #84, #86, #90, #97, #118, #119, #126, #127, #187, #190, #360, #365, #366, #367, #368 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #88 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1.1, Type<=1) [RHS<=1.5]` | #36, #89 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #138 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=1.3, Si<=0.7, Type<=0) [RHS<=1.5]` | #39, #40, #43, #44, #136, #140 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #42 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #273, #286 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #171 `Na <- (Al<=0.8, Ca<=0, ID<=15, Mg<=0.5, Si<=1.1) [RHS<=1.5]` | #47, #275 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #338, #373 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #54 `Na <- (ID<=15, K<=0, Mg<=1.5, Si<=0.2) [RHS<=1.5]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #208 `Na <- (Al<=0.9, Ca<=0, Mg<=0.4, Si<=0.2) [RHS<=1.5]` | #56, #57, #58, #60, #65, #66, #67, #107, #210, #303 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #62 `Na <- (Al<=0.4, Ca<=0, Mg<=0.3, Si<=1.1, Type<=1) [RHS<=1.5]` | #121 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #115 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #114 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #75 `Na <- (Al<=0.7, Ca<=0, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=1.5]` | #106, #109, #123, #124, #130, #302, #304, #307 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #94 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #372 `Na <- (ID<=15, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #100, #102, #265, #267 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #101 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.5]` | #166, #214, #242, #243, #291 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #370 `Na <- (Al<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #103, #131, #358 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #135 `Na <- (Al<=0.3, Ca<=2, ID<=15, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.5]` | #133, #134 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #139, #272, #274, #284 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #147, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #224, #228 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #151 `Na <- (Al<=0.4, Ca<=1, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #277 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #157 `Na <- (Al<=0.4, Ca<=1, ID<=15, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #204, #245 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #276 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #250 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.5]` | #177, #247, #249 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #181 `Na <- (Al<=0.9, Ca<=0, ID<=15, Mg<=0.5, Si<=0.9) [RHS<=1.5]` | #263, #288 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #254 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #301 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #290, #292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #221 `Na <- (ID<=3, K<=0, Si<=0.3) [RHS<=1.5]` | #355 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #241, #356 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #258, #259 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #269 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.5]` | #270, #278 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #305 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Mg<=0.8, Si<=0.7) [RHS<=1.5]` | #309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #427, #432, #553, #610, #661, #674 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #388 `Na <- (Al<=0.9, Ca<=0, ID<=15, K<=0.2, Mg<=0.5) [RHS<=1.4]` | #491, #677 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #407 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #409, #410, #496 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #447, #561, #563, #612, #622 | condizione ridondante × 7 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #440 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #550 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #434 `Na <- (Al<=0.8, Ca<=3, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.4]` | #433, #437, #470, #490, #544 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #439, #475, #481 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442, #494 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #446, #448 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #542 `Na <- (Al<=0.8, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #461, #554 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #460 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #468, #600, #601 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #477 `Na <- (Al<=0.7, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #680 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #541 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.4]` | #483 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #545 `Na <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=1.4]` | #485, #543, #569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #511 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #515, #517, #536 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #514, #575 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #559 `Na <- (Ca<=2, ID<=15, K<=0, Si<=0.1) [RHS<=1.4]` | #520 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #528, #608 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #530 `Na <- (Al<=0.4, Ca<=1, K<=0.2, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #579 `Na <- (Al<=0.9, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #574, #578, #580 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #690 `Na <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=1.4]` | #581, #696, #703 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #689, #695, #700 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #710 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #828, #833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #718, #720, #721, #722, #739, #750 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #753, #947 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #744, #849 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #748 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #915 `Na <- (Al<=0.1, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #763, #809, #916, #924 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #825 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.4, Si<=1) [RHS<=1.3]` | #779, #827, #869 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #870 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #793, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #901 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #961, #988 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #801 `Na <- (ID<=8, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #831, #832, #850 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #803, #804, #807, #877, #886, #890, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #819 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #878 `Na <- (Al<=0.9, Ca<=0, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #816, #887 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #820 `Na <- (Al<=0.2, Ca<=2, K<=0.4, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #826 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #830, #989 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #835, #939, #1004 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #879, #892, #894, #897, #907, #985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971, #1024 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #937 `Na <- (Al<=0.4, K<=0.1, Mg<=0, Si<=0.2) [RHS<=1.3]` | #885, #1035 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1015 `Na <- (Al<=0.7, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=1.3]` | #889, #1029, #1039 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1011, #1020 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #935, #968, #1018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1025 `Na <- (Al<=0.1, K<=0.4, Mg<=0.2, Si<=0.9, Type<=0) [RHS<=1.3]` | #1028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1299 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1069, #1078, #1186, #1191, #1231, #1244, #1257, #1310, #1344, #1345 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1187, #1293 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1098, #1156, #1183, #1298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1306 `Na <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1.2]` | #1075, #1243, #1275, #1343 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1085 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1088 `Na <- (Al<=0.7, Ca<=4, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1118, #1119, #1148, #1168, #1330, #1331 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1188 `Na <- (Ca<=2, ID<=3, K<=0, Si<=0.3) [RHS<=1.2]` | #1090, #1281, #1302, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1091, #1173, #1213, #1260, #1261, #1332 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1099, #1254 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1157 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1245, #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1219, #1223 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1268 `Na <- (Al<=0.1, ID<=3, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1127, #1128, #1162 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1338, #1353 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1181, #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1224 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #1329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1269 `Na <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.2]` | #1295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1285 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #1303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1360, #1361, #1414 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1363 `Na <- (Al<=0.5, ID<=14, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #1358, #1421, #1422, #1459, #1460, #1461, #1462, #1475, #1477 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1433 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #1371, #1411, #1444 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1375, #1376, #1379, #1382, #1392, #1456, #1458 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1410 `Na <- (ID<=11, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1484, #1486 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1440 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #1485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1450 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.5) [RHS<=1.1]` | #1453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1509 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #1497, #1533, #1537 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1564, #1611, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1592, #1594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1579 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1569 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1638 `Na <- (Al<=0, Si<=0, Type<=1) [RHS<=0.8]` | #1623, #1624, #1628, #1645, #1647 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1670 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #1679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1826, #1887, #1916, #2009, #2012, #2100, #2103 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1828, #1836, #1843, #1851, #1857, #1859, #1864, #1870, #1874, #1875, #1876, #1885, #1886, #1891, #1895, #1914, #1927, #1932, #1936, #1943, #2006, #2024, #2025, #2050, #2101, #2102, #2116, #2120, #2124, #2126 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1989 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.8, Type<=2) [RHS<=1.5]` | #1831 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1832 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.5, Si<=1.1, Type<=3) [RHS<=1.5]` | #2030 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1833 `Mg <- (Al<=0.4, Ba<=1, Ca<=2, Na<=0, Si<=1.5, Type<=2) [RHS<=1.5]` | #1834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835, #1973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1873 `Mg <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.2, Type<=1) [RHS<=1.5]` | #1841 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1877, #1880, #1883, #1971, #2023, #2035, #2054, #2055, #2056, #2059 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1856 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1867, #1889, #1894 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2123 `Mg <- (Al<=0.5, ID<=2, K<=0, Si<=1.5) [RHS<=1.5]` | #1858 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1866, #2002 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1868 `Mg <- (Al<=0.3, ID<=11, K<=0, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1881 `Mg <- (Al<=0.6, K<=0.2, Na<=0, Si<=0.3, Type<=1) [RHS<=1.5]` | #1871, #2105, #2106, #2107, #2108, #2115, #2141, #2142, #2144 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2034 `Mg <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1.5]` | #1879, #1970, #2075, #2135 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #2113 `Mg <- (Ba<=0, Ca<=1, ID<=4, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1890, #1893, #1940, #1942, #1944, #2071 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1946, #1957, #2031, #2079, #2080, #2081, #2089, #2090, #2091, #2092, #2093, #2134 | condizione ridondante × 12 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1901, #1953, #1955, #1959, #1968, #2000, #2021, #2086, #2087, #2138, #2139, #2146 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1952, #1972, #2137 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1988 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1960, #1961, #1969, #1992 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2019 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Si<=0) [RHS<=1.5]` | #1912, #1945, #2032, #2104, #2132 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1918, #2063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1926, #2064 | sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1931, #1933 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1951 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.4, Si<=0.3) [RHS<=1.5]` | #1993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1962 `Mg <- (Al<=0.1, Na<=0, Si<=1.5, Type<=1) [RHS<=1.5]` | #1996 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #2082, #2088, #2095 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1986 `Mg <- (Al<=0.7, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1.5]` | #1995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1994 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=4) [RHS<=1.5]` | #2109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #2047, #2119 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2017 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.5) [RHS<=1.5]` | #2008, #2045 | sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #2014, #2069 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #2070 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #2018, #2125 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2027 `Mg <- (Al<=0.4, Ba<=1, Ca<=2, K<=0.4, Na<=0, Si<=1.5, Type<=2) [RHS<=1.5]` | #2028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2076 `Mg <- (Al<=0.6, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.5]` | #2114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2148, #2167, #2168, #2252 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2152, #2199 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2154, #2172, #2213 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2155, #2201 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2232 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Si<=0) [RHS<=1.4]` | #2156, #2268, #2272 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166, #2178 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2194, #2212 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2261 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2196 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.4]` | #2200, #2205, #2238, #2294 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2208, #2263, #2265, #2297 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2262 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2284 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2249 `Mg <- (Al<=0.1, ID<=5, K<=0.2, Na<=0.1) [RHS<=1.4]` | #2256 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2535, #2551 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2300, #2301, #2435, #2440, #2465, #2513, #2514, #2538, #2540, #2541, #2599, #2626 | condizione ridondante × 12 |
| RHS=Mg, soglia 1.3 | #2302 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=2) [RHS<=1.3]` | #2516 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2303, #2306, #2407, #2414, #2426, #2539 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2600 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.4, Type<=3) [RHS<=1.3]` | #2304, #2562, #2564 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2305, #2409, #2434, #2436, #2568, #2572 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2406, #2458, #2459, #2472 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2308 `Mg <- (Al<=0.4, Ba<=1, Ca<=1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.3]` | #2309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2333, #2405, #2560, #2561, #2565, #2567 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2520 `Mg <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=1.3]` | #2312, #2447, #2449, #2453, #2473, #2547, #2549 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2317 `Mg <- (Al<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2337, #2355, #2359, #2370, #2421, #2452, #2461, #2475, #2523, #2544 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.3 | #2324 `Mg <- (Al<=0.2, ID<=10, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2480, #2487, #2612 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2363 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.1) [RHS<=1.3]` | #2335, #2423, #2439, #2524, #2548, #2566, #2604, #2605 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2336, #2545 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2528 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2338 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2431, #2571, #2573, #2627 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2410, #2437, #2598 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2354 `Mg <- (Al<=0, Ca<=1, Na<=0.4, Si<=0.5) [RHS<=1.3]` | #2438, #2445 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2357, #2366, #2411, #2420, #2422, #2463, #2470, #2478 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2375 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2384, #2390, #2391, #2398, #2488, #2495, #2590 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2387 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2479, #2485, #2493, #2557 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2417 `Mg <- (Ba<=0, Ca<=1, K<=0, Na<=0, Type<=3) [RHS<=1.3]` | #2418, #2504, #2505, #2509, #2510, #2511, #2631 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2455, #2610, #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534, #2552 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2550 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2588 `Mg <- (Al<=0.4, Ba<=1, Ca<=1, K<=0.2, Na<=0, Si<=1.5) [RHS<=1.3]` | #2517, #2518 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2623 `Mg <- (Ca<=4, ID<=1, Na<=0.4) [RHS<=1.3]` | #2536, #2615 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2679 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2692, #2701, #2702, #2706, #2713, #2714, #2740 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2637, #2700, #2708, #2719 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2684, #2685 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2660, #2661, #2676, #2687, #2689, #2722, #2729 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #2680 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #2716, #2717, #2741 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2703 `Mg <- (Al<=0.6, Ca<=1, K<=0.2, Na<=0.5, Si<=0, Type<=1) [RHS<=1.2]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2759 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #2761, #2765, #2791, #2840, #2841 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2763 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2764, #2783, #2786, #2798, #2826, #2827, #2828 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2883 `Mg <- (ID<=2, Na<=0.2, Si<=0.5) [RHS<=1.1]` | #2775 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2782 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, Na<=1.5, Si<=0) [RHS<=1.1]` | #2866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2793, #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2852 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2812 `Mg <- (Al<=0.6, Ca<=4, ID<=2, Na<=0.2) [RHS<=1.1]` | #2815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2989 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2966 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #2888, #2891, #3063 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2946 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #2953, #2954, #2958, #2990, #2991, #3005, #3006, #3007, #3033, #3039, #3042, #3043, #3044, #3045, #3047, #3049, #3069, #3070, #3116 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2977 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #2981, #2993, #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2978, #2980, #2994, #3015 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2979 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #3019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995, #3058, #3108 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3129 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #3125, #3179, #3293, #3393, #3396, #3466 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3139 `Mg <- (Al<=0, Na<=0, Type<=0) [RHS<=0.9]` | #3131, #3297 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3294 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3144 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3363, #3364, #3367 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3152 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3385 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3153, #3235, #3473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3155 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3161 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3167 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3307 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3340, #3386 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3392 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=0.9]` | #3426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3674, #3680 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3679, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3525 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #3561 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3528 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3552 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530, #3707 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3675 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #3560, #3579, #3584 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #3575 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3683 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #3605, #3709 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3741 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3647, #3651, #3656, #3743 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3817, #3858, #3872, #3904 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3810 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3888, #3898, #3906, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.7 | #3897 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4062 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.5]` | #4192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193, #4218, #4220, #4221, #4229, #4237 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4067, #4069, #4070, #4072, #4118 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4125 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.7) [RHS<=0.5]` | #4091 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4143 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #4113, #4191, #4200, #4203, #4211 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4121 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #4122, #4126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4287, #4299 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4285, #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #4288 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4333 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #4391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4377, #4378, #4380, #4381, #4399, #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #4340 `Mg <- (ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4384, #4385 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4382 `Mg <- (Al<=0.1, ID<=2, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.3]` | #4392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4448 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4416, #4417, #4473, #4490 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4447 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4481 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4627 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4621, #4622, #4624, #4626, #4658, #4695, #4710, #4711, #4722, #4740, #4753, #4756, #4766, #4797, #4798, #4819 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4628, #4675, #4799, #4824 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4598, #4625, #4629, #4654, #4716, #4738, #4782 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4605, #4662, #4768, #4784 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4677, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4741, #4747, #4748, #4749, #4761, #4807, #4813 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4608, #4728 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4610, #4676, #4678, #4694, #4699, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4611, #4619, #4633, #4635, #4651, #4670, #4673, #4781, #4808, #4820 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4613, #4636, #4637, #4780, #4792 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4614, #4620, #4623, #4682, #4683, #4720, #4726, #4730, #4803, #4814 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4667 `Al <- (Ba<=1, ID<=7, Na<=0.3) [RHS<=1.5]` | #4615, #4762 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4618, #4697, #4723, #4752, #4755, #4816 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4812 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4643, #4661, #4672, #4684, #4685, #4696, #4735, #4770, #4778 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4648, #4650, #4659, #4686, #4724, #4790, #4823, #4825 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4666 `Al <- (Ba<=0, ID<=15, Na<=0.3) [RHS<=1.5]` | #4822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4671, #4704, #4706, #4725, #4776, #4779, #4800, #4809, #4815 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4832, #4876, #4911, #4916, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4847, #4859, #4860, #4905 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4841 `Al <- (Ba<=0, Ca<=1, K<=0.6, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #4845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4843, #4849, #4880, #4881, #4917, #4919, #4946, #4947 | condizione ridondante × 9 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4852 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #4846, #4856 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4854, #4882, #4912, #4942, #4943 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4931 `Al <- (Ba<=1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4864, #4867, #4902, #4924 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4927, #4932 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4853, #4877, #4934, #4941 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4909, #4922 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4940 `Al <- (Ba<=0, Ca<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4956, #4957, #4958, #4959, #4962, #5009, #5037, #5066, #5068, #5076, #5077, #5081 | condizione ridondante × 12 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5016 `Al <- (Ca<=1, K<=0.7, Na<=0.3, Type<=1) [RHS<=1.3]` | #4966, #4978, #4991, #4993, #5007, #5031, #5033, #5042, #5089 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4975, #4976, #4983, #4987, #4988, #4990, #5013, #5045, #5047, #5055, #5063, #5065, #5078, #5086, #5088, #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=Al, soglia 1.3 | #4971 `Al <- (Ba<=2, ID<=7, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #4974, #5017, #5041, #5046, #5064, #5090 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4982 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5030, #5061 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #5026, #5027, #5034, #5073 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #5038, #5062 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5024 `Al <- (Ca<=1, Na<=0.3, Type<=0) [RHS<=1.3]` | #5032 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5094 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #5131, #5155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5207, #5218, #5235 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5231, #5233, #5234 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5097, #5098 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5105, #5107, #5108, #5124, #5125, #5143, #5200 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5202 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5104, #5110, #5111, #5122, #5123, #5226 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5182, #5223, #5247 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5113 `Al <- (Ca<=0, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5159 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5126, #5176, #5184, #5232 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5174, #5199, #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5133, #5134, #5157, #5190, #5191, #5238, #5239, #5241 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5135 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5188 `Al <- (Ba<=0, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5141, #5154, #5162, #5163, #5164, #5185, #5203, #5206, #5208, #5237 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5192, #5193, #5210 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5171 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.3, Type<=3) [RHS<=1.2]` | #5183 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5252 `Al <- (ID<=8, Si<=0.1) [RHS<=1.1]` | #5335 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5342 `Al <- (Ca<=1, ID<=15, Na<=0.3, Type<=0) [RHS<=1.1]` | #5254, #5266, #5307, #5325, #5349, #5441 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5413, #5454, #5510 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5288, #5336, #5358, #5423, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5286 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5259, #5260, #5287, #5299, #5362, #5365 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5262, #5275, #5283, #5311, #5387, #5389, #5405, #5443, #5444, #5482, #5483, #5485, #5490 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5271, #5272, #5282, #5290, #5294, #5338, #5380, #5385, #5393, #5395, #5396, #5435, #5436, #5492, #5503, #5504, #5523 | condizione ridondante × 17 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5276, #5280, #5281, #5312, #5424, #5474, #5494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5278, #5296, #5381, #5392, #5486, #5487, #5491, #5493 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5337, #5346, #5377, #5379, #5422, #5461, #5462, #5500 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5297, #5298, #5347, #5348, #5359, #5420, #5429, #5445 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5473 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5303, #5375, #5416, #5448, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5305, #5324, #5410, #5442, #5456, #5459 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5310, #5411, #5415, #5509, #5517 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5355, #5370, #5469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5320, #5327, #5356, #5371, #5372, #5373, #5404, #5407, #5438, #5439, #5440, #5470, #5471 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5374, #5505 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5351 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5419 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=1.5, Type<=2) [RHS<=1.1]` | #5357, #5363, #5421 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5528 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #5391 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5452, #5453, #5475 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5599 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #5530, #5675, #5722, #5800, #5808, #5811, #5819, #5842, #5861 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5600, #5685, #5818, #5841, #5862 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5790 `Al <- (Ba<=1, ID<=13, K<=0.4, Mg<=1.5, Na<=0.2) [RHS<=1]` | #5534, #5535, #5651, #5652, #5789 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #5650 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5536, #5683, #5787, #5857 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5538, #5637, #5640, #5655, #5656, #5657, #5780, #5783, #5784, #5786, #5891, #5892, #5893 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5760 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5541, #5665, #5674, #5680, #5681, #5682, #5690, #5798, #5801, #5825 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5546, #5578, #5614, #5620, #5621, #5644, #5666, #5667, #5668, #5670, #5671, #5735, #5736, #5737, #5738, #5739, #5747, #5775, #5836, #5838 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5569, #5641 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5544, #5582, #5697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5545 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=0.3) [RHS<=1]` | #5570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5696, #5770 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5548, #5552, #5593, #5608, #5679, #5730, #5754, #5759 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5684 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5713, #5753, #5782 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5781, #5823, #5890 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5580, #5587, #5748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5588, #5705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5563, #5564, #5568, #5590, #5630, #5741, #5774, #5793, #5804, #5831, #5832, #5833 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5565 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #5830 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5596, #5607, #5611, #5624, #5820, #5846, #5847 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5872 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5815, #5863, #5871 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664, #5678, #5726, #5757, #5799, #5824, #5864 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5766, #5767 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5604, #5712, #5718, #5869, #5889 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5609, #5692, #5710, #5765, #5768, #5788 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5612, #5695, #5719, #5731, #5769 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5613 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.7) [RHS<=1]` | #5867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5619 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5673, #5797 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5639 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #5645, #5686, #5687, #5700, #5776, #5777, #5840, #5860 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5764, #5813 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5659 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #5660, #5661 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5672, #5740, #5805, #5807, #5859, #5881 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5752 `Al <- (ID<=15, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5693, #5694, #5721, #5762 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5803, #5828, #5851, #5853 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5728, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5749 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=3) [RHS<=1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5896, #5939, #6130, #6133, #6310, #6338 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6251, #6259 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6252 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900, #6078 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6254 `Al <- (Ba<=0, ID<=10, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5901, #6067, #6079, #6081 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6070 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5903, #5988, #6096, #6253, #6300 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #5911, #6082, #6131, #6138, #6256, #6260, #6368 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125, #6385 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987, #6021, #6104, #6186, #6236 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #5989 `Al <- (Ba<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5916, #6231 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6184, #6233 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5946, #5957, #5980, #6100, #6194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5951, #6292 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5920 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #5956, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6026 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #5928, #6004, #6009, #6040, #6042, #6049, #6050, #6051, #6052, #6093, #6094, #6107, #6152, #6153, #6154, #6155, #6156, #6157, #6158, #6159, #6169, #6177, #6178, #6179, #6215, #6220, #6304, #6328, #6329, #6330, #6331, #6332, #6333, #6337 | condizione ridondante × 34 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6062, #6087 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #5932, #6234 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6086, #6180, #6185, #6203, #6208 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6116 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #5947, #5949, #5950, #5993, #6099, #6101, #6198, #6238, #6279, #6280, #6281, #6290, #6315, #6316 | condizione ridondante × 14 |
| RHS=Al, soglia 0.9 | #5952 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #5961, #6360 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6039 `Al <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0.9]` | #5953, #5981, #6114, #6359 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #6263, #6296, #6322 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5963, #5964, #6014, #6015, #6112, #6244, #6312, #6313 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6017, #6018, #6122, #6317 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #5967, #6013, #6019, #6020, #6201, #6243, #6318 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5977 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #6113 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5978 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5983, #5984, #5985, #5986, #6048, #6076, #6150, #6166, #6174, #6181 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5994 `Al <- (Ca<=1, K<=0.2, Si<=0, Type<=3) [RHS<=0.9]` | #6102 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #5996, #6041, #6212, #6223, #6389 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6225 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #5997, #6187 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5999 `Al <- (ID<=9, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=0.9]` | #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #6195 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6342 `Al <- (ID<=2, Na<=0.2, Type<=1) [RHS<=0.9]` | #6002, #6261, #6262, #6266, #6269, #6374 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #6010, #6285, #6354 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6162, #6182, #6189, #6217 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6047 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #6196, #6264 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6056, #6301 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6059, #6085, #6175, #6302 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6173 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6063, #6083, #6084, #6172 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6165, #6369 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6072, #6074, #6080, #6170, #6255, #6258, #6367 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6284, #6286 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6167, #6188, #6218, #6334, #6372, #6373, #6387, #6388 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6224 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6216, #6311 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6344 `Al <- (Mg<=0, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.9]` | #6239 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6393 `Al <- (ID<=15, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #6396, #6537 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6395, #6499, #6538 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6425, #6464, #6611 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6471, #6520, #6521 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6468, #6533, #6551 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6429, #6470, #6528, #6530, #6535, #6555, #6603, #6614, #6644, #6705 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Al, soglia 0.8 | #6412 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #6447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6413, #6415, #6450, #6474, #6506, #6524, #6565, #6567, #6622 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6448, #6451, #6566, #6623, #6698 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6416, #6424, #6525, #6543, #6544, #6545, #6586, #6588, #6636, #6707, #6728, #6729 | condizione ridondante × 12 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6418, #6598, #6607, #6643 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6439 `Al <- (Ca<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6443, #6444, #6512, #6626, #6645, #6676, #6708, #6712, #6713, #6716 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6624 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6446, #6455, #6460, #6571, #6574, #6627, #6628, #6629, #6647, #6651, #6653 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6522 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6452, #6453, #6519 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6572, #6652 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6457, #6458, #6459, #6461, #6493, #6495, #6496, #6508, #6523, #6618, #6621, #6633, #6675, #6714, #6717, #6718, #6727 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6683 `Al <- (ID<=1, K<=0.4, Na<=1.4, Si<=0.4) [RHS<=0.8]` | #6479, #6630, #6682 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6688, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6735 `Al <- (Ba<=1, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6638, #6680, #6690 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6500, #6556, #6569, #6637, #6640, #6673, #6738 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6736, #6739 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6517 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #6491, #6620 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6497 `Al <- (K<=0.3, Mg<=1.5, Na<=0.3, Si<=0, Type<=1) [RHS<=0.8]` | #6498, #6515, #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6505 `Al <- (Ca<=0, ID<=1, Si<=0.6) [RHS<=0.8]` | #6591, #6593, #6724 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6667, #6695, #6697, #6702 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6610 `Al <- (Ca<=2, ID<=14, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6554, #6612, #6613, #6615 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6568, #6580, #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6658, #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6782, #6916, #7102 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6752, #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #6774, #6825, #6899, #6928, #6984, #6993, #7023, #7119 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6788, #6848, #6850, #6975, #7107 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6873, #7061 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6831, #6872, #6884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6796, #6797, #6832, #6876, #6878, #6888 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6798 `Al <- (Ca<=1, K<=0, Na<=0, Si<=0.1) [RHS<=0.7]` | #6851, #6860, #7011, #7012, #7053 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6970, #6971, #7042 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6814, #7100, #7101 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6946 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #6815, #6879 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6942 `Al <- (Ba<=0, ID<=13, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6820, #6877, #6889 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7018 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #6824, #6827, #6900, #6965, #7076, #7079 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6828 `Al <- (Ca<=0, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #6841, #6842, #6989, #6995, #6997, #7035, #7115 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #7019, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7010, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133, #7135 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #7038, #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6941, #7090 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7080, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7132 `Al <- (Ba<=1, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6844, #7026, #7082, #7086 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #6979, #7025, #7037, #7084 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6854, #6915, #6963, #7077 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7059 `Al <- (Ca<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #6863, #6954, #7040, #7108, #7109, #7111 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6912 `Al <- (ID<=8, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6880, #6924, #6925, #7001, #7005 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6896 `Al <- (ID<=8, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6917, #6926, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6910, #6947 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6911 `Al <- (ID<=2, K<=1.3, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6943, #7122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6913, #6929, #7103, #7121, #7143 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6945, #7000 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6939 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7021 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7083 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7027, #7029 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7050 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #7099 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7144 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7145, #7153, #7154, #7214 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7146 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #7235, #7236, #7401, #7409, #7413 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7210, #7340, #7526 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7383, #7388, #7506, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7452, #7479 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7356 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #7187, #7481 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7202, #7454, #7462, #7483, #7490, #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #7366 `Al <- (Ca<=0, ID<=1, Si<=0.4) [RHS<=0.6]` | #7194, #7196, #7238, #7268, #7429 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261, #7274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7209 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #7466, #7467 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7215 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #7283, #7549 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7382, #7406, #7539 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7482 `Al <- (Ba<=0, ID<=6, Mg<=0, Na<=0.5, Si<=0.5) [RHS<=0.6]` | #7241, #7292, #7298, #7378, #7379, #7403, #7426, #7434, #7496, #7510, #7522 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7242, #7300, #7329, #7411, #7435 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404, #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7253 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=1.4, Si<=0.2) [RHS<=0.6]` | #7473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7515 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7294 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7430 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7297 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #7303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7301, #7440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7302, #7330, #7432 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7309 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #7537 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7361, #7465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7362, #7519 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7419, #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7509 `Al <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7520 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.6]` | #7436, #7441 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7598, #7641, #7757, #7821 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7841 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7722 `Al <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #7606, #7612, #7658 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7618, #7708, #7806, #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7644 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #7695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7746 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #7651, #7652, #7742, #7743, #7747, #7756, #7820 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7731 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7671, #7672, #7734, #7843, #7866, #7874 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7687 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #7702 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7705 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #7771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7748 `Al <- (ID<=2, K<=1.3, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #7871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7765 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.4, Si<=0.3) [RHS<=0.5]` | #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7770, #7793 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7779, #7783 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7782 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7869 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=1, Si<=0.1) [RHS<=0.5]` | #7890 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8058, #8062 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035, #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8106 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #8134, #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #8187 `Al <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #8203, #8216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8280, #8283, #8297, #8304, #8305, #8307, #8344, #8346, #8387, #8451, #8483, #8497, #8526, #8559, #8590, #8600, #8621, #8629, #8632, #8647 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8255 `Si <- (Al<=0.7, Ca<=1, Mg<=1.3, Na<=0.3, Type<=3) [RHS<=1.5]` | #8257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8591 `Si <- (Al<=0.1, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8363 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8262 `Si <- (Al<=0, Ca<=1, Mg<=0.7, Na<=1.1, Type<=3) [RHS<=1.5]` | #8298, #8364, #8553 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8532, #8561 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8456 `Si <- (Al<=0.1, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8266, #8277, #8332, #8470, #8608, #8612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8270, #8271, #8314, #8342, #8343, #8345, #8350, #8351, #8352, #8372, #8373, #8435, #8436, #8437, #8438, #8439, #8440, #8441, #8450, #8455, #8462, #8463, #8468, #8471, #8481, #8520, #8540, #8541, #8543, #8544, #8551, #8564, #8576, #8578, #8586, #8594, #8597, #8598, #8599, #8604, #8611, #8616, #8628, #8630, #8631, #8658, #8659 | condizione ridondante × 47 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8457 `Si <- (Al<=0.2, Ca<=0, Na<=0.6, Type<=0) [RHS<=1.5]` | #8278, #8306, #8360, #8361, #8362, #8400, #8401, #8405, #8499, #8501, #8502, #8505, #8511, #8557, #8562, #8606 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8279, #8301, #8302, #8514, #8516, #8642 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8414, #8494 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8282 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8567, #8568, #8623 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8286, #8443, #8580, #8602 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8473 `Si <- (Al<=0.2, Ba<=2, Ca<=1, Mg<=0, Na<=1.1) [RHS<=1.5]` | #8290, #8638 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8291, #8295, #8377, #8409, #8424, #8518, #8527, #8635, #8639 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8589 `Si <- (Al<=1.1, K<=0, Na<=0) [RHS<=1.5]` | #8296, #8309, #8385 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8299, #8300, #8303, #8428, #8529 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8317, #8318, #8327, #8328, #8333, #8338, #8503, #8513, #8519, #8637 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8319, #8324, #8375, #8423, #8525 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8509 `Si <- (Ca<=1, K<=0.7, Mg<=0.4, Na<=0.4, Type<=2) [RHS<=1.5]` | #8331, #8508 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8565 `Si <- (Ca<=1, ID<=4, K<=0) [RHS<=1.5]` | #8347, #8408, #8633 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8356, #8474, #8507, #8607 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8359 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=1.5]` | #8357, #8358 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369, #8386, #8404, #8552 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8370 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.4, Type<=3) [RHS<=1.5]` | #8371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8433, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8395, #8396, #8402 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8554 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8398, #8399, #8555, #8556 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8425 `Si <- (Al<=0.2, K<=0.1, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8472, #8570 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8454, #8479, #8484, #8488 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8448, #8496, #8582, #8588 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8495, #8537, #8573, #8622 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8464 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8571 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8610 `Si <- (Al<=0, Ca<=1, Mg<=0.4, Na<=1.1) [RHS<=1.5]` | #8469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8535, #8542, #8625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8492 `Si <- (Al<=0.3, ID<=3, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8539, #8566, #8624, #8626 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8574, #8577, #8583 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8581 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8654 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.6, Na<=1) [RHS<=1.5]` | #8655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660, #8729, #8789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8663, #8666, #8676, #8678, #8711, #8718, #8721, #8722, #8804, #8806, #8882, #8883 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8772 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8673, #8677, #8679, #8680, #8698, #8701, #8702, #8705, #8713, #8728, #8749, #8752, #8753, #8770, #8796, #8824, #8825, #8828, #8892 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8684 `Si <- (Al<=0.2, Ca<=4, ID<=9, K<=0, Mg<=0.4) [RHS<=1.4]` | #8685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8765, #8811, #8868, #8895 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8688, #8781, #8900 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838, #8839 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8901 `Si <- (Al<=1, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8696, #8813, #8857, #8861, #8903 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8836, #8845, #8871 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8731 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #8827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8810 `Si <- (Ca<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8737, #8763, #8800, #8801, #8803, #8854, #8864, #8865, #8866, #8874, #8875, #8884, #8889, #8896, #8898, #8912, #8914, #8915, #8916 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8742, #8773, #8837 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8741, #8890 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8881 `Si <- (Al<=0, Ca<=1, Mg<=0.3, Na<=1.1) [RHS<=1.4]` | #8751, #8807 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8762 `Si <- (Ba<=0, K<=0, Na<=0, Type<=5) [RHS<=1.4]` | #8767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8843, #8873 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8852 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.4]` | #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8917 `Si <- (Al<=0, ID<=15, Na<=0.3) [RHS<=1.3]` | #8927, #8928, #8932, #8934, #8941, #8973, #8976, #9015, #9019, #9045, #9080, #9081, #9082, #9083, #9086, #9087, #9090, #9091, #9092, #9117, #9119, #9128, #9130, #9131, #9139, #9211, #9213, #9214, #9215, #9224, #9229, #9253, #9254, #9255, #9256, #9269, #9278, #9279, #9280, #9281, #9287, #9289, #9290, #9295, #9296, #9298, #9299, #9300, #9306, #9307, #9311, #9312, #9317, #9318, #9321 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.3 | #9282 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #8918, #8986, #8988, #9125 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9262 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9108 `Si <- (Al<=0.4, Mg<=0.4, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9104 `Si <- (Ca<=1, ID<=4, K<=0.7, Na<=0.4) [RHS<=1.3]` | #8936, #8937, #9115 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9016 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.8) [RHS<=1.3]` | #8943, #8950, #9088, #9149, #9188, #9197, #9264, #9315 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #8951, #8955, #8956, #9030, #9174, #9195, #9200, #9204 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #8957, #8958, #8960, #9013 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8974 `Si <- (Al<=0.2, Ca<=1, ID<=11, K<=0, Mg<=0.5, Type<=0) [RHS<=1.3]` | #9093, #9094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9132, #9284, #9285, #9286 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8994 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #8980, #9000, #9009, #9010, #9031, #9038, #9039, #9052, #9129, #9175, #9180, #9186 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9292 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9113 `Si <- (ID<=4, K<=0.5, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9020, #9105, #9114, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073, #9191 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032, #9227, #9271 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9283 `Si <- (Al<=0, Ca<=1, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9033, #9040, #9041 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034, #9042 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9172 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9037 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9043, #9044 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9063 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9055, #9059, #9142, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9112 `Si <- (ID<=5, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.3]` | #9060, #9066, #9068 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9072 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=15, Na<=0) [RHS<=1.3]` | #9162, #9233, #9322, #9323 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9076 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #9210 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095, #9276 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9097 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9234 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9118 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.3]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9252 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9126 `Si <- (Al<=0.3, Ba<=0, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9246 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9141, #9178, #9270, #9272, #9274 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9171 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9169, #9235, #9310 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9193 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9201, #9275 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9212 `Si <- (Al<=0.5, Ba<=0, Ca<=1, ID<=5, Na<=0.5) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9324 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #9325, #9332, #9366, #9368, #9369, #9376, #9377, #9405, #9406, #9408, #9419, #9434, #9435, #9436, #9483, #9484, #9485, #9488, #9489, #9490, #9492, #9507, #9518, #9519, #9520, #9521, #9524, #9525, #9532, #9535, #9536, #9537, #9540, #9544, #9547, #9609, #9633, #9634, #9637, #9656, #9657, #9663, #9687, #9690, #9691, #9710, #9713, #9714, #9715, #9716, #9717, #9719, #9722, #9724, #9725, #9727, #9728, #9729, #9739, #9740, #9741, #9743, #9751, #9752, #9754, #9758, #9760, #9762, #9764, #9765, #9767, #9768, #9769 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9327 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.2]` | #9378, #9420, #9655, #9681 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9329, #9428 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9334, #9441, #9563, #9576, #9737 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9337, #9403, #9458, #9512, #9548 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9336 `Si <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9409, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9338, #9508 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9461, #9635, #9698 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9340, #9364, #9438, #9468, #9480, #9645, #9646 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9352, #9397, #9400, #9746 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9712 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #9356, #9495, #9677, #9679, #9692 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9463 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=13, Na<=0) [RHS<=1.2]` | #9357, #9572, #9653, #9654, #9669, #9772, #9774 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9359, #9757 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9643 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470, #9542 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9660 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9578, #9612 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9598 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=1) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9427 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.5, Type<=3) [RHS<=1.2]` | #9433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9430, #9522 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9620 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9431 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9439 `Si <- (Ba<=0, K<=0, Na<=0, Type<=4) [RHS<=1.2]` | #9446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9630 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9442, #9557, #9640 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452, #9454 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549, #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9456, #9506, #9509 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9736 `Si <- (Fe<=0, ID<=9, K<=0.5, Na<=0) [RHS<=1.2]` | #9464, #9668, #9670, #9773 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9564, #9639, #9759 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9702 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9500 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9573, #9575, #9709 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9580 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9529, #9530, #9543 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9550 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.4) [RHS<=1.2]` | #9533, #9552, #9613, #9675, #9694, #9747 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9551 `Si <- (Al<=0.5, Ca<=1, ID<=14, K<=0, Na<=0.1) [RHS<=1.2]` | #9696 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9553 `Si <- (Al<=0.7, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | #9561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9641 `Si <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9566, #9567, #9666, #9667 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9579 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9583, #9584 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9591 `Si <- (Al<=0.2, ID<=5, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9689 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9610 `Si <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.2]` | #9673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626, #9706 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #9777, #9779, #9780, #9781, #9782, #9786, #9791, #9795, #9797, #9798, #9800, #9802, #9803, #9804, #9805, #9862, #9868, #9944, #9945, #9946, #9952, #9953, #9956, #9958, #9959, #9962, #9968, #9969, #9970, #9971, #9972, #10019, #10020, #10045, #10053, #10054, #10055, #10056, #10058, #10059, #10065, #10066, #10067, #10068, #10069, #10070, #10073, #10074, #10075, #10080, #10088, #10089, #10091, #10094, #10095, #10096, #10097, #10098, #10099, #10100, #10101, #10104, #10106, #10107 | condizione ridondante × 61; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9778 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1.1]` | #9790, #9840, #9845, #9846, #10064 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9784, #9792, #9964, #10002, #10028, #10029 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #10034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9793, #10012, #10014, #10015, #10036, #10040 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9934 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9794, #9923, #9935, #9940, #10016 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9863 `Si <- (Al<=1.1, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9796, #9931 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9867, #9936 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9901, #9941, #10018, #10021, #10103, #10105 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9810, #9833, #9870, #9915 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9813 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.2, Type<=1) [RHS<=1.1]` | #9885, #10027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9817 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093, #10102 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9942, #9995, #10024 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9866 `Si <- (Al<=1.1, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10041 `Si <- (Al<=0.6, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10037 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911, #9954, #10081 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9912 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9965, #10092 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9976, #9982 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9948 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9951 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9957, #9996, #10072 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9966 `Si <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #9967, #10008 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10057 `Si <- (Ba<=2, Ca<=1, ID<=15, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10076, #10077 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10084 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085, #10086 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10108 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #10112, #10113, #10114, #10115, #10118, #10120, #10121, #10122, #10123, #10136, #10146, #10148, #10149, #10152, #10159, #10197, #10206, #10208, #10243, #10244, #10252, #10256, #10258, #10260, #10262, #10263, #10264, #10265, #10266, #10268, #10352, #10355, #10356, #10357, #10360, #10372, #10373, #10374, #10378, #10381, #10385, #10386, #10432, #10448, #10451, #10458, #10472, #10473, #10474, #10475, #10476, #10477, #10478, #10479, #10480, #10481, #10482, #10483, #10485, #10486, #10487, #10488, #10495, #10499, #10500, #10501, #10502, #10503, #10504, #10505, #10506, #10507, #10535, #10536, #10537, #10538, #10539, #10540, #10543, #10547, #10548, #10549, #10550, #10562, #10567 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10248, #10389, #10437 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10194, #10198, #10257, #10275, #10403, #10422, #10496 | condizione ridondante × 9 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10399, #10404, #10415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10119, #10350 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10289, #10290, #10510 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10163, #10164, #10165, #10516, #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10134, #10147, #10179, #10254, #10392, #10564 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10491 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10438 `Si <- (ID<=15, K<=0, Na<=0) [RHS<=1]` | #10137, #10302, #10446, #10551 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10138 `Si <- (ID<=7, K<=1.5, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10139, #10176 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10454 `Si <- (Al<=1.1, ID<=3, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #10140, #10143, #10455 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10142, #10145, #10180, #10267, #10270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10178, #10181, #10391, #10436, #10439 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10158 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10170, #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10161, #10409, #10413, #10497, #10570 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10167 `Si <- (ID<=15, K<=1.5, Mg<=0, Na<=0.1) [RHS<=1]` | #10168, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10276, #10531 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10555 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10196, #10402, #10408, #10431 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10204, #10348, #10358, #10361 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10380 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10209, #10335 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10213, #10364, #10365, #10387, #10545 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10435 `Si <- (ID<=15, Mg<=0, Na<=0) [RHS<=1]` | #10247, #10369, #10395, #10396 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10249 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #10305, #10347, #10461, #10468 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10557 `Si <- (Al<=0.6, K<=0, Mg<=0.7, Na<=0) [RHS<=1]` | #10250, #10251, #10336, #10394, #10467, #10469 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10345, #10519 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10278, #10382, #10541 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10280 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=1]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462, #10484 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10367 `Si <- (Al<=0, ID<=15, Mg<=0.2, Na<=0.8) [RHS<=1]` | #10447, #10449, #10453, #10492, #10544, #10561 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10375 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10457 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10405 `Si <- (Al<=0.3, K<=0.4, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10410 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10420 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1]` | #10424, #10430, #10450, #10452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10511 `Si <- (Fe<=0, ID<=14, K<=0.2, Na<=0) [RHS<=1]` | #10459, #10460, #10533, #10568, #10569 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10489 `Si <- (Ba<=0, K<=0, Na<=0, Type<=1) [RHS<=1]` | #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10513 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.3) [RHS<=1]` | #10515, #10527 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10546 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10560 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10579 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #10571, #10572, #10573, #10574, #10575, #10576, #10577, #10578, #10594, #10595, #10625, #10626, #10627, #10628, #10660, #10665, #10668, #10758, #10765, #10768, #10770, #10772, #10773, #10775, #10776, #10778, #10815, #10818, #10819, #10823, #10824, #10825, #10826, #10828, #10829, #10831, #10834, #10835, #10850, #10851, #10852, #10853, #10854, #10855, #10856, #10858, #10859, #10860, #10861, #10862, #10863, #10873, #10875 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10593 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10604, #10605, #10769 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10611, #10659, #10661, #10713, #10726, #10740, #10766, #10779 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10597 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10610, #10763 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10599 `Si <- (ID<=15, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10711 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10753, #10757, #10767, #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10683, #10720 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10606 `Si <- (ID<=5, K<=1.5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10670 `Si <- (Al<=0.1, K<=0, Na<=0, Type<=1) [RHS<=0.9]` | #10617, #10785, #10830, #10866 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10673 `Si <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10631, #10658, #10716 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10762 `Si <- (Al<=0.4, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10671 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10874 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #10672, #10715 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10872 `Si <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.4) [RHS<=0.9]` | #10712 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10717 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #10735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10752 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10741, #10782 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10754 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #10756, #10786, #10791, #10868 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10755 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #10792 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10794 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10812 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10876, #10877, #10878, #10879, #10880, #10881, #10882, #10883, #10884, #10904, #10906, #10907, #10908, #10911, #10913, #10945, #10952, #10953, #10956, #10964, #10965, #10966, #10967, #10968, #10969, #10971, #10972, #11066, #11067, #11068, #11069, #11070, #11072, #11073, #11074, #11075, #11076, #11077, #11079, #11082, #11083, #11084, #11085, #11087, #11090, #11091, #11092, #11096, #11097, #11098, #11104, #11106, #11134, #11135, #11136, #11137, #11138, #11139, #11140, #11141, #11142, #11143, #11144, #11145, #11146, #11188, #11189, #11190, #11191, #11192, #11193, #11194, #11195, #11196, #11197, #11198, #11199, #11200, #11201, #11203, #11204, #11205, #11207, #11208, #11210, #11213, #11215, #11216, #11218, #11220, #11222 | condizione ridondante × 91 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #11013, #11065, #11094, #11095, #11219 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10914 `Si <- (ID<=13, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10903, #11105 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10905 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=0.8]` | #10915, #10918, #11080 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10916, #10919, #11064, #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10912, #10921, #11202 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10917 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #11055, #11110, #11113 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11209 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #10944 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #10946, #11059, #11164 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11014, #11016, #11057, #11063, #11125, #11165 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #10948 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #10951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10949 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10955, #11099, #11123, #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11081 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #10950, #10988, #10989, #11022, #11024, #11030, #11031, #11086, #11211, #11212 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10954, #11214 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10990 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #11040, #11089 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127, #11131, #11169 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11221 `Si <- (Ba<=0, ID<=15, K<=0, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #11158 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11226, #11230, #11231, #11232, #11246, #11247, #11252, #11253, #11254, #11255, #11256, #11290, #11291, #11292, #11293, #11294, #11295, #11297, #11298, #11299, #11300, #11301, #11302, #11303, #11306, #11307, #11308, #11310, #11318 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11225 `Si <- (Al<=0.1, ID<=15, Na<=0) [RHS<=0.7]` | #11248, #11250, #11304, #11309 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #11305 `Si <- (Al<=0.2, ID<=13, Mg<=0.2, Na<=0) [RHS<=0.7]` | #11275, #11289, #11311, #11317 | condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11322, #11326, #11327, #11328, #11339, #11348, #11349, #11366, #11370, #11371, #11372, #11375, #11376, #11379, #11380, #11381, #11383, #11386, #11389, #11391, #11397, #11398, #11404, #11405, #11406, #11408 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11356 `Si <- (Al<=0.5, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11333, #11335, #11357, #11360, #11387, #11388, #11393, #11407, #11410 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11340, #11343, #11345, #11346, #11347, #11350, #11354, #11355, #11365, #11367, #11390, #11392, #11396, #11402, #11409 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.6 | #11373 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #11374, #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11416 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #11411, #11412, #11427, #11428, #11429, #11430, #11431, #11432, #11433, #11488, #11489, #11490, #11491, #11492, #11493, #11497, #11498, #11499, #11500, #11501, #11502, #11503, #11510, #11511, #11512, #11513, #11514 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.5 | #11461 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.5]` | #11415, #11445, #11495 | condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450 | condizione ridondante × 1 |
| RHS=Si, soglia 0.4 | #11534 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #11516, #11517, #11518, #11521, #11535, #11536, #11537, #11538, #11539, #11540, #11541, #11544, #11545, #11546, #11547, #11548, #11549, #11550, #11551, #11552, #11553, #11554, #11562, #11563, #11564 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Si, soglia 0.3 | #11569 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #11570, #11578, #11579, #11580, #11581, #11582, #11583, #11584, #11585, #11586, #11589, #11590, #11591, #11592, #11593, #11594, #11595, #11596, #11600 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #11601 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #11603 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11679 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11609, #11677, #11678, #11682 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11625, #11628, #11629, #11642, #11664 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11612 `K <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11647, #11648, #11651 | sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11615 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11621 `K <- (Ba<=1, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11635 `K <- (Al<=0.8, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11631, #11644 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11646 `K <- (Al<=0.5, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11634, #11673 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11665 `K <- (Al<=0.4, Ba<=0, Na<=0.1) [RHS<=1.5]` | #11667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808, #11837, #11959, #11998, #12032 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11692, #11899, #11925, #12131, #12180, #12182 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11693, #11737, #11782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11712, #11717, #11794, #11861, #11870, #11961, #11972, #11980, #11983, #11993, #12171, #12177, #12187 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11996, #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11772, #11773, #11954, #12010, #12044, #12046 | condizione ridondante × 8 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11754, #11829, #11969, #11971, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11700, #11701, #11702, #11732, #11760, #11826, #12029, #12048, #12065, #12068, #12090, #12117 | condizione ridondante × 12 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12094 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.5) [RHS<=1.4]` | #11704, #11817, #11835, #12093, #12163, #12164, #12169 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #12062 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11708, #11771, #11823, #11866, #11920, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056, #12070, #12100, #12162 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973, #12018 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11827, #11846, #11881, #11960, #12005, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 15 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11919 `K <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #11721, #11756, #12019, #12022, #12135 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753, #11830, #11885, #12023, #12057, #12063, #12064, #12075, #12076, #12116 | condizione ridondante × 12 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867, #11938 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889, #12009 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12087 `K <- (Ca<=3, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11729, #11839 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11730 `K <- (Ba<=1, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11739, #11742, #11745, #11774, #11814, #11815, #11816, #11887, #12028, #12049, #12054, #12089, #12114, #12141, #12167 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11780, #11807, #11906 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11735 `K <- (Al<=0.3, Ba<=1, ID<=4, Na<=0.4) [RHS<=1.4]` | #12030 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11904 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11743, #11746, #11747, #11769, #11770, #12096, #12101, #12147, #12148, #12149, #12150 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12104, #12122, #12155 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11749, #11752, #11824, #12027, #12045, #12072 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11750 `K <- (Ca<=2, Mg<=0.4, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #11757, #11895, #12051 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #12088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11944, #11951, #12081, #12158, #12160 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #12082, #12152 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11892, #12050, #12157 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12151 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11775, #11997 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #11790, #11792, #12034, #12035, #12036 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11777 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.2, Type<=0) [RHS<=1.4]` | #11929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11890, #11903, #11930, #11931 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11779 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.3, Type<=0) [RHS<=1.4]` | #11805, #11848, #11868, #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.4 | #12183 `K <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.4]` | #11781, #11796, #11810, #11860, #11882, #11911, #11989, #12124, #12126 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11783 `K <- (Al<=1.1, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11788, #11902, #11934, #11935, #11962 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11785, #11842 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11856, #11879, #11912, #11978, #12083, #12170 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11871 `K <- (Al<=0.7, ID<=3, Mg<=1.5) [RHS<=1.4]` | #11795, #11800, #11869, #12000, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #11914, #12073, #12129, #12130 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798, #12181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11880 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12001 `K <- (Al<=0.3, Ca<=4, ID<=4) [RHS<=1.4]` | #11801, #11873 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11897 `K <- (Al<=0.6, Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11813, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12091 `K <- (Al<=0.4, Ca<=2, Mg<=1.4, Na<=0.9) [RHS<=1.4]` | #11819, #11822, #11886, #11941, #12060, #12079 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11896 `K <- (Al<=0.5, Ca<=2, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11821, #11894 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #11845, #12006, #12007, #12008, #12033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12078 `K <- (Al<=0.7, Mg<=0.7, Si<=1.2, Type<=3) [RHS<=1.4]` | #11832, #11833, #11834, #11946, #11947, #11949, #11953, #12053, #12077, #12080, #12115 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11974, #11976 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #11940 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #11872, #12132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12052 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11908 `K <- (Al<=0.6, Ca<=2, ID<=7, Na<=0.6) [RHS<=1.4]` | #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #11928, #12146, #12165 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12069 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936, #11937 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12067 `K <- (Al<=1, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=1.4]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12106 `K <- (Al<=0.6, Ca<=4, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12099, #12105, #12154, #12161 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12120, #12168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12189 `K <- (Ca<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12197 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12206 `K <- (Al<=0.5, Si<=0) [RHS<=1.3]` | #12190, #12198 | condizione ridondante × 2 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12247, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12209 `K <- (Al<=0.8, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12235, #12245 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12224, #12246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12217 `K <- (Al<=0.6, Ca<=3, Si<=0) [RHS<=1.2]` | #12212, #12216, #12221, #12223, #12244, #12266, #12267 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12254 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12220, #12240, #12271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12228 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1.3) [RHS<=1.2]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12257, #12273 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12337, #12365, #12367, #12375, #12377, #12384, #12414, #12415 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12282, #12290, #12299, #12300, #12307, #12331, #12334, #12335, #12358, #12361, #12369, #12385, #12392, #12395, #12416 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12292, #12294, #12296, #12310, #12324, #12440, #12446 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379, #12387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12328, #12330, #12396, #12426, #12437, #12439 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12421, #12452 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12305 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.1]` | #12301, #12306, #12374, #12393, #12410 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12391, #12394, #12397, #12398, #12417, #12433 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12405, #12406 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12314, #12341, #12441, #12450 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442, #12445 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12448 `K <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12318, #12443, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12320 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=1.1]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12323 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12332, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12342 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12408 `K <- (Al<=0.4, Ba<=2, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12343, #12344, #12409 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12356 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.5) [RHS<=1.1]` | #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12419 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #12359 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12519, #12522, #12559, #12560, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12457, #12469, #12470, #12476, #12485, #12513, #12554, #12614, #12615, #12673 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 1 | #12458 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=1.5, Si<=0.7, Type<=3) [RHS<=1]` | #12683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12623 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1.3, Type<=3) [RHS<=1]` | #12459, #12460, #12461, #12619, #12687, #12688 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12507, #12508, #12535 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12561, #12641, #12643, #12701 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12552, #12563, #12616, #12637 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12575 `K <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1]` | #12477, #12580, #12581, #12582, #12638, #12660, #12661, #12670, #12693, #12694, #12705 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12500, #12501, #12526, #12587, #12588, #12598, #12600, #12624, #12625, #12632, #12635 | condizione ridondante × 11 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12484, #12516, #12537, #12551, #12553, #12555, #12671, #12675, #12696 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12486, #12520, #12521, #12562, #12607, #12610, #12644, #12678, #12679, #12681 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12716 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12491 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12597 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Type<=1) [RHS<=1]` | #12493, #12633, #12651 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12569 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #12494, #12589, #12599, #12605 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12544, #12631, #12634, #12658 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12584 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12525, #12663, #12668, #12691, #12692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12528 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12538 `K <- (Al<=1.4, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #12539, #12540, #12543, #12656 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12545, #12547, #12620, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1 | #12697 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12565 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12568, #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12703 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12706, #12709 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12592, #12593, #12603, #12606 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12612, #12657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12685 `K <- (Al<=1.3, Ba<=0, Mg<=1.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #12629, #12630, #12686 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12680 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1.1, Si<=1.3) [RHS<=1]` | #12642, #12647, #12648, #12649, #12677 | sbilanciata × 5 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12659 `K <- (Ca<=0, Na<=1.4, Type<=1) [RHS<=1]` | #12674, #12720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12723 `K <- (Ca<=0, ID<=13, Na<=1.5) [RHS<=1]` | #12708, #12724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12922, #12927, #12928, #12930, #12965, #12970 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12751, #12755, #12759, #12772, #12801, #12802, #12804, #12809, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #13001, #13002, #13014, #13015, #13016 | condizione ridondante × 36; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12899 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #12729, #12895, #12933, #12975 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12731, #12797, #12799, #12800, #12819, #12821, #12827, #12829, #12830, #12831, #12832, #12871, #12897, #12974, #13017 | condizione ridondante × 15 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12918 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.9, Type<=3) [RHS<=0.9]` | #12733, #12778, #12917 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12889 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1.3, Na<=1.2) [RHS<=0.9]` | #12737, #12741, #12923, #12925, #12926, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #13009 `K <- (Ba<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #12738, #12765, #12766, #12769, #12773, #12774, #12941, #12942, #13005 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12776, #12794, #12826, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12740, #12770, #12771, #12825, #12852, #12911 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12752 `K <- (Ba<=2, Ca<=1, Na<=0.8, Type<=1) [RHS<=0.9]` | #12750, #12760, #12762, #12903 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12775, #12886, #12912, #13008 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12763 `K <- (Al<=0.5, Ca<=0, Si<=1.3) [RHS<=0.9]` | #12756, #12758, #12785, #12833, #12863, #12864, #12883, #12907, #12920, #12954, #12985, #12986, #13000 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12849 `K <- (Al<=1.2, Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12810, #12836, #12838, #12839, #12947, #12961, #12982, #12992, #12995, #12996 | sbilanciata × 7; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12764, #12779, #12869, #12989, #13012, #13013 | sbilanciata × 6 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12767, #12867, #12870, #12872, #12873, #12874, #12919 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12780, #12881, #12900, #12916 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12784, #12811, #12958 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12787, #12789, #12790, #12853, #12854 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12851 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=1.4) [RHS<=0.9]` | #12792, #12846, #12847, #12850, #12890, #12921, #12924, #12964, #12969 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12979 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12878, #12898, #12901, #12956, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12812, #12822, #12935, #12936, #12937, #12976 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12816 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.2, Type<=1) [RHS<=0.9]` | #12818, #12931 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12932 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962, #12997 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12944 `K <- (Ca<=1, Na<=1.5, Si<=0.5, Type<=1) [RHS<=0.9]` | #12841, #12955 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12842, #12994 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12892 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12868, #12893 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12943 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12910 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Type<=0) [RHS<=0.9]` | #12884, #12885, #12957 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #13018 `K <- (Ca<=0, Na<=0.8, Si<=1.3) [RHS<=0.9]` | #12902, #12938, #12953, #13019 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12977 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #12983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13007 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13244, #13246, #13250, #13428, #13452, #13453, #13484, #13485, #13495 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13252, #13253, #13258, #13259, #13338, #13426 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13066, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13423, #13424, #13493, #13494, #13524, #13525, #13559 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13243, #13247, #13257, #13290, #13337, #13425, #13483, #13545 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13134, #13211, #13222, #13272 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13497 `K <- (Al<=1.4, Ba<=0, Mg<=1.3, Na<=0.2, Si<=0.7, Type<=3) [RHS<=0.8]` | #13037, #13042, #13500 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13070, #13073, #13210, #13215, #13299, #13313, #13363 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13276 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #13039, #13091, #13128, #13300, #13315, #13383, #13499 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13404 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #13040, #13498 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13508 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.8]` | #13043, #13328, #13469 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13044, #13077, #13081, #13097, #13139, #13202, #13387, #13458, #13471, #13517 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13187, #13188, #13192, #13212, #13317, #13371, #13400, #13401, #13409, #13481, #13482 | condizione ridondante × 14 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13064, #13150, #13289, #13336, #13433, #13434, #13451 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13335 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13047, #13065 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13098 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #13058, #13059, #13265, #13443, #13446, #13447, #13454, #13520, #13521, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 14 |
| RHS=K, soglia 0.8 | #13060 `K <- (Ca<=1, ID<=13, Mg<=0.2, Na<=1.5) [RHS<=0.8]` | #13061, #13228, #13346, #13527, #13528, #13553 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13062, #13063, #13143, #13182, #13226, #13227, #13345, #13526, #13532 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13239 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #13067, #13142, #13196, #13237, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13071, #13078, #13234, #13294, #13376, #13475, #13505 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13072, #13214, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13082 `K <- (Ba<=2, Ca<=1, Na<=0.5, Type<=1) [RHS<=0.8]` | #13080 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13422, #13509, #13510, #13537 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13203, #13216, #13274, #13275, #13302, #13312, #13322, #13360, #13366, #13367, #13370, #13381, #13419, #13463, #13464, #13504 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13368, #13369, #13374, #13377, #13386, #13420, #13503 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13574 `K <- (Ba<=0, ID<=4, Na<=1.4, Si<=1.4) [RHS<=0.8]` | #13093, #13340, #13413 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13096, #13174, #13236, #13408 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13391 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13099, #13102, #13207, #13350, #13457, #13512 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13514 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13209 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.1, Type<=1) [RHS<=0.8]` | #13101, #13204 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13295 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13474 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13114, #13165, #13297, #13305, #13306, #13309, #13311, #13353, #13417 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13115, #13298, #13355 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13116 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #13496 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13140, #13141, #13351 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13118, #13125, #13127 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13560 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13120 `K <- (Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.4, Type<=1) [RHS<=0.8]` | #13219, #13221, #13459, #13462, #13501 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13347 `K <- (Ba<=0, Ca<=2, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13208, #13220, #13421, #13460, #13461 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13131, #13132, #13133, #13206, #13308, #13319, #13320, #13323, #13352, #13358, #13359 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13126, #13218, #13310, #13375, #13378, #13384 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13129, #13405 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13135, #13136, #13137, #13194, #13195, #13348 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13148 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #13145, #13157, #13437, #13488, #13489 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13448 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13582 `K <- (Ca<=1, ID<=7, Na<=1.5) [RHS<=0.8]` | #13163, #13200, #13285, #13583 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13177, #13178, #13438, #13440, #13490, #13492 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13476 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13172, #13518 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13427 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13179, #13180, #13245, #13251, #13334, #13344, #13435, #13439, #13487, #13491 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13190 `K <- (Al<=1.5, Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=0.8]` | #13307, #13406 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13536 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13372 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13217, #13303, #13304, #13379, #13382, #13567 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13269 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1) [RHS<=0.8]` | #13229, #13270, #13286, #13550, #13552 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266, #13430, #13542 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13282 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=1.1) [RHS<=0.8]` | #13267, #13431, #13449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13356 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13432, #13543 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13539 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13357 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13296, #13361 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318, #13568 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13354 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13321, #13325, #13385 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13362 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13398 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13349 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13365 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13570 `K <- (Ca<=0, Na<=0.5, Si<=1.4) [RHS<=0.8]` | #13392, #13467, #13473 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13511, #13515, #13533, #13534, #13563, #13564, #13565 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13478 `K <- (Al<=1.5, Ca<=2, Si<=0, Type<=4) [RHS<=0.8]` | #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13513, #13566, #13569 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13584, #13642, #13643, #13644, #13645, #13646, #13655, #13686, #13688, #13741, #13759, #13760, #13780, #13784, #13810, #13811, #13812, #13844, #13846, #13852, #13864, #13865, #13873, #13946, #13962, #13991, #14002, #14024, #14043, #14047, #14048, #14111, #14147, #14150, #14152, #14154, #14190, #14222, #14223, #14224, #14225, #14227, #14228, #14251, #14267, #14300, #14305, #14306, #14307, #14308, #14309, #14324, #14327 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13586, #14003, #14004, #14198 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13594, #13637, #13681, #13682, #13684, #13740, #13968, #14005, #14086, #14089, #14119, #14221, #14279, #14281 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13748, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13591 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=13, Si<=0.4) [RHS<=0.7]` | #13593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #14083, #14202 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891, #14127, #14132 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13608 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13611, #13725, #13731, #14059, #14269, #14283 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13943, #13947, #13989, #14041, #14243, #14270, #14286 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13752, #13770, #13772, #13939, #14112, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 19 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14022 `K <- (Ca<=1, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #13933, #14276 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13676, #13782, #13980, #14025, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13789, #13790, #13889, #13901, #13950, #14079, #14188, #14256 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13672, #13900, #13949, #13976, #14007, #14077 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13651, #13654, #13656, #13678, #13755, #13781, #13785, #13854, #13902, #13903, #13945, #13951, #13975, #14026, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14299 | condizione ridondante × 19; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #13745, #14232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13977 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13625, #13627, #13632, #13982, #13983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #13626, #14260 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13679, #13895, #13978, #13995, #14080, #14148, #14192, #14193, #14254, #14261 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13797 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13630, #13798, #13799, #13894, #13981, #14006 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14303 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #13923, #14258 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13648, #14121, #14231 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14317 `K <- (Ba<=0, ID<=2, Na<=1.1, Si<=1.4) [RHS<=0.7]` | #13649, #13680, #13788, #13816, #13953, #13979, #14027, #14049, #14123, #14187 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13650, #13817, #14255 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13658 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.4, Type<=1) [RHS<=0.7]` | #13909 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13660 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.7]` | #13904, #14102, #14293 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13966 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #13661, #13881, #13883, #13936, #13964, #14066, #14096, #14271, #14314, #14316 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13662, #13775, #13884, #13935, #14273, #14278 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14011 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #13665, #13870, #13931, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #13666, #14038, #14241 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14040, #14237, #14268 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13669 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #14037, #14238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13674, #14259, #14297 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13685, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13691, #13719, #13720, #13762, #13766, #13896 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13718 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13692, #13898, #13921, #14302 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14145, #14252 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #13694, #13696, #13823, #14304 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14253 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=15, Na<=0.6) [RHS<=0.7]` | #13695, #14146 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14094, #14109 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #14158, #14169 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #14072 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13749, #13753 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13848 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.7]` | #13764, #13765, #13767, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13879, #14295 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13932, #13960, #14019, #14023, #14275 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14294 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13773, #13774, #13912, #14042, #14099, #14101 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13845, #14065 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13783 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=1.5, Na<=0.9) [RHS<=0.7]` | #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13887 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13786, #13787, #13792, #14229 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13796, #13888, #14078 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13801, #13893, #13984, #13985, #13986 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13833, #13926, #13930, #14009, #14263, #14328 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14116 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13958, #13959, #14017, #14036, #14117, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13862, #13878, #13916, #14115 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13839, #13886, #14139, #14143 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13993 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #13842, #13914, #14138 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13843, #13941, #13942, #14056, #14068 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13973 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13855, #14149, #14185, #14189 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13859 `K <- (Al<=0.6, Ba<=0, Na<=1, Si<=0.2, Type<=2) [RHS<=0.7]` | #13857, #13906, #13908 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13913, #13934, #13988, #14290 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14287 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13877, #14236, #14284 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14113 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13905, #13907, #14069 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13915 `K <- (Al<=1.5, Ba<=0, Na<=0, Si<=1.5) [RHS<=0.7]` | #14105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13929, #13987 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #14291 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #13940, #14061, #14067 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13954, #13955, #14035, #14053, #14135, #14161, #14162, #14171, #14172, #14173, #14204, #14207, #14212, #14244, #14248, #14292 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13956, #13957, #14174, #14203 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14216 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13992, #14014, #14057, #14058, #14311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14010 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #14264 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14012 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #14034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14013 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #14142 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14313 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #14018, #14021, #14062, #14274 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #14064 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14031 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #14032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14088 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14196 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=0.7]` | #14081, #14082, #14084 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14104 `K <- (Al<=0, Ba<=0, Mg<=1.3) [RHS<=0.7]` | #14282, #14296 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14118 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #14155, #14165, #14177 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14136, #14167, #14176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #14137, #14160, #14206 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14179 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.3) [RHS<=0.7]` | #14170, #14180, #14181, #14211, #14213, #14214, #14215 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #15193 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14507 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #14333, #14348, #14423, #14424, #14428, #14431, #14432, #14435, #14443, #14444, #14445, #14470, #14471, #14484, #14524, #14525, #14526, #14557, #14559, #14580, #14592, #14610, #14611, #14713, #14756, #14799, #14856, #14857, #14859, #14860, #14861, #14863, #14866, #14919, #14920, #14921, #14978, #14979, #14989, #14990, #15026, #15032, #15048, #15049, #15055, #15112, #15114, #15115, #15118, #15127, #15128, #15131, #15132, #15138, #15159, #15230, #15231, #15253, #15258, #15270, #15271, #15273, #15277, #15279, #15379, #15380, #15382, #15384 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15330 `K <- (Ca<=1, Na<=0.4, Si<=0) [RHS<=0.6]` | #14336, #14491, #14493, #14494, #14504, #14518, #14621, #14627, #14732, #14782, #15143, #15149, #15154, #15223, #15233, #15236, #15329, #15337, #15346 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14633, #14701, #15076, #15339 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14340, #14500, #14626, #14628, #14729, #14787, #15155, #15202, #15357, #15359 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14620 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14345, #15208, #15256 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #14513, #15209, #15211 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14509 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #14347, #14515, #15210 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14685, #14844, #14854, #14867, #15174 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14353 `K <- (Al<=0.5, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655, #15124 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645, #15001 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14646, #15123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14414, #14481, #14599, #14647, #15173 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15003 `K <- (Ca<=2, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14836, #15002 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15250 `K <- (Ca<=1, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14362, #14831, #15000 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14482, #14653, #15004 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770, #14829, #15005 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14366, #14370, #14644, #14838, #14840 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14417 `K <- (Al<=0, Ba<=0, Mg<=1.3, Type<=3) [RHS<=0.6]` | #14371, #14560 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14373, #14454, #14458, #14624, #14695, #14777, #15033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14374, #14916, #15034, #15102 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14987 `K <- (Al<=0.2, Ca<=1, Na<=0) [RHS<=0.6]` | #14375, #14459, #14461, #14462, #14466, #14536, #14565, #14623, #14691, #14790, #14894, #14922, #14931, #15035, #15041, #15164, #15199, #15200, #15331 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15163 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #14378, #14702, #15065 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14521 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #14379, #14385, #14389, #14392, #14463, #15030, #15108, #15224 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14401, #14402, #14814, #14827 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14381 `K <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0) [RHS<=0.6]` | #14566, #14791, #15288 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14412, #14826, #15175, #15180, #15287 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14448, #14464, #14478, #14523, #14581, #14594, #15107, #15177 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14386, #14842, #14889 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14387, #14902, #15096, #15266, #15345, #15351 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #14712, #15098, #15252, #15376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14817 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #14390, #14393, #14396, #14407, #14408, #14409, #14410, #14411, #14413, #14819, #15047 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14394 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14404, #14406, #14816, #15009, #15010, #15012, #15021, #15044, #15046, #15225 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416, #14579, #14818 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15017 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Na<=1.1) [RHS<=0.6]` | #14397, #14399, #14825, #15016 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14398, #15018, #15228 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14400, #14822, #14823, #15019, #15028, #15116, #15117, #15119, #15169, #15178 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14405 `K <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #15045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14415 `K <- (Al<=1.3, Ba<=0, ID<=4, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #14717, #14719, #15086, #15133, #15137 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14723 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14425 `K <- (Ca<=1, ID<=1, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #15244, #15272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15245 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14426, #14427, #14429, #14675, #14766, #15232 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14671 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #14430, #15280 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14433, #14593, #14676, #15025, #15368 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15027 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14682 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14436, #14574, #14872 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #14587, #14918, #15011, #15023, #15267 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14438 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #14617, #14741, #14742, #14924, #15093, #15299 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14440 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #14439, #14543, #14567, #14793, #14795, #14892, #14926, #15063, #15064, #15066, #15067, #15068, #15069, #15070, #15092, #15140, #15141, #15142 | condizione ridondante × 13; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #14541, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14468, #14469, #14522, #14591, #14820, #14821, #14835, #15008, #15105, #15106, #15109, #15126, #15167, #15229 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15081 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14450 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #14451, #14692 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14980 `K <- (Al<=0, Ca<=2, Na<=0.4, Type<=4) [RHS<=0.6]` | #14452 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14460, #14637, #15386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812, #15024 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14846 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14485 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #14981, #15165, #15207 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14537, #14563, #14612, #14725, #14797, #14853, #14855, #14887, #14907, #15052, #15077, #15147, #15179, #15234, #15238, #15281, #15286, #15290, #15350 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #15237, #15264 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14912 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14489, #14490, #14519, #15058 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14913 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #14492, #14520, #14555, #14568, #14914, #15059, #15144, #15150, #15151, #15153, #15239, #15241, #15265, #15289 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14498, #14505, #14517, #15212, #15213, #15307, #15310 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14936, #14938, #14953, #15037 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15085, #15220 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14962, #15314 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14508 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #14928, #15094, #15296 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14735, #14737, #14738, #14743, #14755, #15184, #15185, #15187 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14512 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #14516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14528 `K <- (Al<=0, Ca<=1, Si<=0) [RHS<=0.6]` | #14561, #14801 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14530 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #14572, #15080, #15362 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #15082 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14533 `K <- (Ba<=1, ID<=7, Si<=0) [RHS<=0.6]` | #15097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14538, #15083, #15181, #15183, #15191 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15087 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Si<=1.5, Type<=0) [RHS<=0.6]` | #14539, #14558, #14714, #14715, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #15060 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14806 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #14544, #14807, #15148, #15240, #15283, #15285, #15336 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14890 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14545, #14754, #14966, #15198, #15216, #15318 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #15316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14607, #14736, #14943, #14946, #14947, #14948, #14950, #14984, #14986, #15038, #15039, #15101, #15186, #15189 | condizione ridondante × 15 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14661, #14663, #15217 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14746, #14749, #15222 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14709 `K <- (Ca<=2, ID<=15, Si<=0) [RHS<=0.6]` | #14573, #14852 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14578 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14583, #14849, #14862, #14865, #15095, #15226, #15269 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15295 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.5) [RHS<=0.6]` | #14596, #14598, #14757, #14847, #14991 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14600, #14767, #14769, #14993 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #14707, #15160, #15161, #15378, #15385 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14604, #14606, #14929, #14933, #14937, #15090, #15300, #15302, #15303 | sbilanciata × 9 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14605, #14939, #14952, #14971, #14972, #14973, #15040, #15088 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14619 `K <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14977, #14982 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14631 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0) [RHS<=0.6]` | #15344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14638, #14666, #14764, #14995, #15291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14997, #15292 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14640, #14998 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14667 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14641, #15206, #15248 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.3) [RHS<=0.6]` | #14643, #15031 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657, #14658 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14665, #14970, #15320 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14680 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14885, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #14874, #15006, #15176 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15014 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14689, #14828, #15121, #15171 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14700, #14957, #14959, #15192 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15057 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #14722, #14942, #15036, #15091, #15260 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14783 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #14745, #15214 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14747, #14778, #15194, #15218 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15315 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14748, #14963, #15195 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15072 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14753, #14967, #15196, #15197, #15319 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14760 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14759, #14992, #14994 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14761, #14763, #14765, #15247, #15293, #15294 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14762, #15227 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14779 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14786, #14788, #15219 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14800 `K <- (Al<=0, Ca<=1, Mg<=1.3, Si<=0.1) [RHS<=0.6]` | #14803, #14932, #15079, #15188 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14804, #15297, #15305, #15306 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14809, #15308, #15309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14941, #14949, #15089, #15259 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #15020, #15120, #15170 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15370 `K <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #14876, #14878, #15371 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14955, #14956, #14961 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14901 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.6]` | #15358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15352 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #14909, #15356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15113 `K <- (Al<=0, Ca<=1, ID<=13, Type<=0) [RHS<=0.6]` | #14917 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14944 `K <- (Al<=1.1, Ba<=0, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=0.6]` | #14985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14951 `K <- (Al<=1.5, Ba<=0, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14968 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #15328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15053 `K <- (Al<=0, Ca<=1, Mg<=1.5, Type<=3) [RHS<=0.6]` | #15146, #15257 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15103 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #15054, #15254 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15235 `K <- (Al<=0.8, Mg<=0.2, Si<=0, Type<=5) [RHS<=0.6]` | #15284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15326 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #15301, #15325 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15342 `K <- (Al<=0, Mg<=1.3, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #15323 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15442, #15663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15653 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15394, #15396, #15531, #15547, #15618, #15629, #15654 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15622, #15630, #15649 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15581 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0) [RHS<=0.5]` | #15403, #15467, #15578, #15602 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15446 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #15405, #15412, #15413, #15417, #15418, #15419, #15421, #15423, #15432, #15436, #15438, #15439, #15440, #15444, #15445, #15447, #15449, #15450, #15451, #15452, #15456, #15458, #15466, #15472, #15473, #15483, #15484, #15485, #15487, #15490, #15492, #15493, #15494, #15498, #15500, #15501, #15502, #15504, #15505, #15507, #15551, #15561, #15562, #15571, #15572, #15582, #15583, #15584, #15585, #15592, #15593, #15594, #15596, #15597, #15598, #15610, #15639, #15640, #15641, #15642, #15643, #15644, #15645, #15664, #15665, #15666 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15481 `K <- (Al<=0.1, Mg<=0, Si<=0) [RHS<=0.5]` | #15406, #15459, #15475, #15516, #15556, #15564, #15566, #15575, #15577, #15579, #15590, #15616, #15627, #15631, #15661, #15662 | condizione ridondante × 16 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15407, #15422, #15425, #15431, #15471, #15553, #15554, #15560 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #15667 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.5]` | #15409, #15511, #15524 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15441, #15443, #15488, #15489, #15537, #15621, #15647, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15416 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15433, #15495, #15611 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15428, #15429, #15612, #15615, #15624 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15430 `K <- (Ba<=0, Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #15437, #15474, #15496, #15552, #15613, #15614 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15434 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #15591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15453 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #15497, #15499, #15520, #15538 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15528, #15600, #15656 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15455 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #15491, #15510, #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15522, #15599 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15461 `K <- (Al<=0, Si<=0, Type<=2) [RHS<=0.5]` | #15482, #15535, #15563, #15565 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15462 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15465, #15570, #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15506 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15540 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0) [RHS<=0.5]` | #15549, #15617, #15651 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15672, #15673, #15674, #15676, #15677, #15689, #15692, #15693, #15694, #15700, #15702, #15703, #15704, #15705, #15706, #15717, #15718, #15719, #15726, #15727, #15728, #15729, #15730, #15731, #15732, #15733, #15734, #15753, #15754, #15761, #15762, #15763, #15764, #15765, #15771, #15773, #15774, #15818, #15842, #15843, #15857, #15867, #15868, #15869, #15870, #15871, #15882, #15883, #15884, #15885, #15886 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.4 | #15675 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #15681, #15722, #15723, #15770, #15789, #15791, #15824 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15699, #15736, #15737, #15805, #15806, #15809, #15810, #15811, #15820, #15821, #15822 | condizione ridondante × 11 |
| RHS=K, soglia 0.4 | #15817 `K <- (Al<=0.1, Mg<=0, Si<=0, Type<=1) [RHS<=0.4]` | #15679, #15683, #15684, #15710, #15711, #15713, #15714, #15715, #15755, #15767, #15780, #15781, #15784, #15786, #15816, #15832, #15858, #15860, #15861, #15862, #15863, #15874 | condizione ridondante × 22 |
| RHS=K, soglia 0.4 | #15701 `K <- (Al<=0.5, Ba<=0, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.4]` | #15690, #15691, #15725, #15757, #15766 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15738 `K <- (Al<=0, Si<=0, Type<=1) [RHS<=0.4]` | #15695, #15698, #15746, #15747, #15748, #15749, #15751, #15798, #15799, #15845 | condizione ridondante × 10 |
| RHS=K, soglia 0.4 | #15721 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15797, #15803, #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15768 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15724, #15826 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15873 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #15735 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15782 `K <- (Al<=0.1, Mg<=0, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.4]` | #15828 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16006 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #15887, #15890, #15902, #15905, #15906, #15923, #15924, #15925, #15946, #15948, #15959, #15960, #15961, #15962, #15988, #15996, #16002, #16017, #16018, #16019, #16036, #16037, #16038 | condizione ridondante × 23 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15921, #15947 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #16022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15903 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #15892, #15975, #15976, #15977, #15991, #15993, #15995, #15999, #16000, #16023, #16029, #16030 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #15894 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #15929 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15907 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15897, #15898, #15916, #15932, #16008 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15900 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15918, #15958, #16007, #16020, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #15901 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #15930, #15953, #15971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16016 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #15983, #16009, #16032 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16025 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.3]` | #15927 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15938 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #15931, #15974 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16039 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #16040, #16041, #16042, #16067, #16068, #16071, #16072, #16074, #16075, #16076, #16077, #16100, #16101, #16102, #16103, #16104, #16105, #16106, #16107, #16108, #16109, #16110, #16111, #16112, #16114, #16115, #16116, #16117, #16124, #16129, #16143, #16144, #16145, #16146, #16147, #16148, #16149, #16150, #16151, #16152, #16153, #16159, #16160, #16161, #16163, #16164, #16214, #16215, #16216, #16252, #16253, #16254, #16255, #16256, #16257, #16287, #16288, #16289, #16290, #16291 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #16213 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #16045, #16054, #16087, #16089, #16131, #16172, #16173, #16174, #16204, #16222, #16225, #16235 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16046 `K <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #16169, #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16047 `K <- (Al<=0, ID<=10, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #16066, #16178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16058, #16060, #16096, #16098, #16113, #16119, #16122, #16123, #16236 | condizione ridondante × 10 |
| RHS=K, soglia 0.2 | #16053 `K <- (Al<=0.8, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16099, #16238, #16245 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16242 `K <- (Ba<=0, ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.2]` | #16078, #16082, #16084, #16137, #16139 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16259, #16272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #16294 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #16295, #16319, #16320, #16321, #16322, #16353, #16354, #16355, #16356, #16357, #16413, #16414, #16415, #16416, #16417, #16418 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #16374 `K <- (Al<=0.2, ID<=9, Mg<=0, Si<=0) [RHS<=0.1]` | #16299, #16305, #16306, #16311, #16312, #16313, #16347, #16350, #16351, #16375, #16385, #16391, #16393 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #16422 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #16447, #16471, #16472, #16473, #16474 | condizione ridondante × 5 |
| RHS=Ca, soglia 11 | #16481 `Ca <- (RI<=1.5) [RHS<=11]` | #16479, #16480, #16482, #16483, #16484 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16496, #16497, #16499, #16503, #16505, #16507 | condizione ridondante × 8 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16508 `Ca <- (Al<=0.4) [RHS<=8]` | #16537, #16538 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512, #16513, #16515, #16528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16519, #16520, #16521, #16524, #16527, #16530 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16525 `Ca <- (K<=1.5, Na<=1.5) [RHS<=8]` | #16536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16602 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16573, #16574, #16577, #16584, #16586, #16608, #16614, #16628 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16549 `Ca <- (Ba<=1, K<=0.8, Si<=1.1) [RHS<=7]` | #16561 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16554, #16557, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16558 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Na<=0.7) [RHS<=7]` | #16559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16568 `Ca <- (Al<=0.8, Na<=0.3, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16572, #16578, #16612 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16594, #16597 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16617, #16625 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16629, #16680, #16758 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16632, #16633, #16674, #16754 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16771, #16810 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16760 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16640 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #16757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642, #16718 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16678, #16716, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16782, #16788 | condizione ridondante × 12 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16653, #16739, #16741, #16780 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16698 `Ca <- (Na<=0, Si<=1.5) [RHS<=6]` | #16655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656, #16663, #16764 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16657, #16658, #16661, #16723 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16662, #16694, #16770, #16776 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16664, #16777 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16667, #16775 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16749 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.1, Type<=0) [RHS<=6]` | #16673, #16748 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16676 `Ca <- (ID<=4, Na<=1.5) [RHS<=6]` | #16689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16729, #16730 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699, #16766, #16793 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16725, #16783 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708, #16709, #16710, #16711 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16717 `Ca <- (ID<=15, Mg<=1.5) [RHS<=6]` | #16712, #16786 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16737 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16751, #16752, #16763 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16750 `Ca <- (Al<=0.6, Na<=1.5, Si<=1.5, Type<=1) [RHS<=6]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16767 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #16800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16798 `Ca <- (Al<=0.3, K<=0.5, Si<=1.1, Type<=4) [RHS<=6]` | #16768, #16769, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16794 `Ca <- (Al<=0.7, K<=0.3, Si<=1.5, Type<=0) [RHS<=6]` | #16796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814, #17113 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16951 `Ca <- (Al<=0, ID<=15) [RHS<=5]` | #16815, #16825, #17045, #17114, #17194 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #16816, #16863, #17059, #17072, #17147, #17184 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16959, #16960 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17104, #17116, #17192 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16821, #17054, #17091 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16933, #17004, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16827 `Ca <- (Al<=0.7, Na<=1.4, Si<=0) [RHS<=5]` | #17006, #17007, #17020 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #16830, #16831, #16853, #16917, #16932, #16943, #16992, #17019, #17076 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16842, #16871, #16883, #16884, #16901, #16905, #16907, #16908, #16910, #16911, #16955, #16999, #17000, #17002, #17013, #17014, #17017, #17056, #17092, #17094, #17098, #17107, #17143, #17160, #17168, #17175, #17197, #17198, #17199 | condizione ridondante × 29; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16839 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Type<=4) [RHS<=5]` | #16881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16870, #16886, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #16921, #17031, #17154 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16851, #16852 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16974, #16976, #16981, #17128, #17131, #17132 | condizione ridondante × 8 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16865 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #16858 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869, #17109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17015 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.4) [RHS<=5]` | #16872, #17001, #17016, #17075 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17089, #17187 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16877 `Ca <- (Al<=0.7, ID<=13, K<=1.3, Na<=0.4, Si<=1.5) [RHS<=5]` | #16977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16879, #16880, #16882, #17200 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16887 `Ca <- (Al<=0.4, K<=0.5, Na<=1.1, Si<=0.7, Type<=0) [RHS<=5]` | #16890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #17052 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17088, #17171, #17173 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16930 `Ca <- (K<=1.3, Na<=0.1, Si<=0.7) [RHS<=5]` | #16899, #16994, #17156 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16998 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16903, #16947 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #17096, #17097, #17196 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #17024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16913 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.7, Type<=1) [RHS<=5]` | #17021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16914 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #17026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16915 `Ca <- (Al<=0.3, Na<=1.5, Si<=0.5, Type<=1) [RHS<=5]` | #17018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17030 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16923, #16929, #17033 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #16926, #16954, #17093, #17105, #17144, #17146, #17165, #17169, #17176 | sbilanciata × 9 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #17037, #17038 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17022, #17029 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16940 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #16938, #17035, #17036 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16939 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #17034 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #17039, #17120 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16946 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16964 `Ca <- (Al<=0, K<=0.4, Type<=0) [RHS<=5]` | #17148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16969 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #16970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16989 `Ca <- (Al<=0.4, ID<=11, Na<=0.6, Si<=1.5) [RHS<=5]` | #16979, #16980 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17193 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17086 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #16988 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112, #17151 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #17100, #17172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #17051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #17115 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17661 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #17202, #17210, #17225, #17251, #17365, #17431, #17535, #17540, #17595, #17628, #17674 | condizione ridondante × 11 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17439 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17526 `Ca <- (K<=0, Na<=0) [RHS<=4]` | #17206, #17220, #17364, #17409, #17442, #17539, #17577, #17607, #17659 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17370, #17429, #17533 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17536 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17366, #17432 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17457, #17558, #17565, #17617, #17619, #17649, #17667 | condizione ridondante × 12 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17548 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17217, #17254, #17422, #17471 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17606, #17645 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17594 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #17222 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17226, #17237 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17228 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Na<=1.5, Si<=0.5) [RHS<=4]` | #17229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17520 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #17230 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17238, #17368, #17369, #17371, #17475, #17478, #17480, #17486 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400, #17583 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17278, #17342, #17445, #17459, #17461, #17464, #17467, #17468, #17529, #17531 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17250, #17456, #17532 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17248, #17276, #17280, #17283, #17321, #17326, #17330, #17335, #17338, #17339, #17443, #17444, #17446, #17447, #17450, #17451, #17469, #17501, #17510, #17530, #17544, #17545, #17556, #17561, #17564, #17598, #17611, #17615, #17636, #17637, #17666, #17669, #17671, #17672 | condizione ridondante × 20; sbilanciata × 14 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17325, #17360, #17362, #17543, #17555, #17563, #17654 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17255 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=1.2, Type<=5) [RHS<=4]` | #17258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17472 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17259, #17394, #17395, #17626 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17260, #17396 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17402 `Ca <- (Al<=0.6, ID<=15, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #17269, #17270, #17272, #17401 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17271 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17653 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17279, #17473, #17562 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17363 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17352 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #17286, #17299 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17345 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17355, #17493 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17304 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17303 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17350 `Ca <- (Al<=0.3, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305, #17347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314, #17499 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17320 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #17318, #17427, #17602, #17620 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17357, #17652 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17329, #17580, #17581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17610 `Ca <- (Mg<=1.5, Na<=1.5, Si<=0) [RHS<=4]` | #17334 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17337 `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | #17358, #17668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17462 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17646 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17354 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17361, #17380, #17382, #17553, #17605, #17641, #17642, #17655, #17670 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17375 `Ca <- (Ba<=1, K<=0.2, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17376 `Ca <- (Ba<=1, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17603, #17644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17406 `Ca <- (Al<=0.1, ID<=15, Na<=0.4, Si<=1.1) [RHS<=4]` | #17408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17623 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17448, #17449, #17460, #17528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17569, #17588 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17527 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17503, #17629 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17587 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17508 `Ca <- (Al<=0.3, ID<=4, K<=0.2, Na<=1.4) [RHS<=4]` | #17634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17534 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #17512, #17591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17584 `Ca <- (ID<=14, K<=0.4, Na<=1.1, Si<=0.3) [RHS<=4]` | #17582, #17585 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17592 `Ca <- (Al<=0.1, Ba<=0, Na<=1.5, Si<=0.1) [RHS<=4]` | #17596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17678, #17679, #17680, #17698, #17720, #17752, #17779, #17790, #17955, #17999, #18356, #18398, #18401, #18474, #18573, #18602, #18634, #18639, #18723, #18853, #18856, #18877, #18969, #19011, #19082, #19109, #19135, #19136 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681, #17847, #18396, #18632, #19015 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17682, #19009 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17686, #17975, #17986, #17992, #18300, #18303, #18473, #18705, #18706, #18711 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17685, #17773, #17774, #17775, #18286, #18292, #18299, #18492, #18493, #18495, #18496, #18503, #18504, #18715, #18760, #18762, #18763, #18957 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #18753 `Ca <- (ID<=1, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17687, #17963, #18480, #18490, #18857, #19110 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #18334, #18338, #18773 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17689 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #17696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18316 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17690, #18012, #18213, #18938, #18939, #19042 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17691 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.3) [RHS<=3]` | #17699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17692 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17693, #18514 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18866 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #17694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #17695, #18257, #18452, #18453, #18688, #18981, #19080, #19081 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #18276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #17700, #17723, #17881, #17991, #18000, #18270, #18271, #18272, #18337, #18397, #18399, #18454, #18550, #18579, #18633, #18674, #18724, #18739, #18740, #18775, #18776, #18778, #18851, #18868, #18944, #18950, #18972, #19014, #19052, #19053, #19054, #19108 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #18210, #18349, #18793 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17703, #17721, #18216, #18344, #18410, #18546, #18780 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #18307, #18308, #18309, #18585, #18588, #18592, #18764 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18701, #18858 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17990 `Ca <- (Al<=1.2, ID<=13, Mg<=0.7, Na<=1) [RHS<=3]` | #17712, #17713, #18863 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #18138, #18180, #18595, #18808, #18973, #18993, #19074, #19091 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #17793, #17794, #18980, #18990, #18991 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #18077, #18173, #18184, #18983, #18989 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728, #18727, #19097 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17732 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Na<=0.8, Si<=0.3) [RHS<=3]` | #17729, #17731, #17733 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18665 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.7) [RHS<=3]` | #17730, #17740, #17741 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18311, #18728 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18668 `Ca <- (Al<=1, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #17737 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17738, #18671, #19102 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17742, #17743, #18313, #19101 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17852, #17854, #17856, #18155, #18371, #18385, #18388, #18389, #18871, #18881 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18162, #18164, #18364 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17753, #17754, #17850, #17851, #17853, #18383, #18384, #18880 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18007, #18374, #18488, #18889, #19029 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #17974, #19033, #19113 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17758 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #17764 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901, #18243 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17766, #17768, #17880, #17893, #17908, #17909 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17771 `Ca <- (ID<=15, K<=0.6, Mg<=1.5, Si<=1) [RHS<=3]` | #17769, #17770, #18293, #18301, #18304, #18696, #18707, #18712, #18716, #18718 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #17983, #18291, #18501, #18703, #18709 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17776 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17777, #18298, #18302, #18508, #18512 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18234, #18238, #18239 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17781, #17782, #17788, #18028, #18078, #18336, #18687, #18942, #18948, #18977, #19116, #19122, #19123 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18242 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17783, #18029, #18241, #18244, #18329, #18515 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18422 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #17784, #17996, #18231, #18994 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18521 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #17787, #18258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17795 `Ca <- (Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7, Type<=2) [RHS<=3]` | #17958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17796, #17797, #17798, #17806, #17807, #18682, #18683, #18893, #18895 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17929, #18031, #18113, #18114, #18819 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18192 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #17802, #17803, #18194, #18900, #18961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17804 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #17810, #18928 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #19040 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #18405, #18555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17924, #17930, #17945, #18086, #18093, #18527, #18541, #18543, #18551, #18552, #18554, #18919 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18833 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.1) [RHS<=3]` | #17813, #17815, #18139, #18146, #18178, #18179, #18253, #18836 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18174, #18248, #18440, #18463, #18464, #18830 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17816, #18137, #18240, #18250 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18648 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18426, #18427, #18428, #18438, #18820, #18924 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #17821, #18052, #18130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17822 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #18125, #18920 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18412 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #17824, #17952, #18549, #18557, #18566 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18104 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.5, Si<=1.2, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #18095, #18103, #18127, #18181, #18185 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17826 `Ca <- (Al<=0.5, Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5, Type<=3) [RHS<=3]` | #17827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #17828, #18039, #18043, #18073, #18102, #18802 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17830, #18115, #18424, #18425, #18432 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17833, #18135, #18136, #18142, #18172, #18441 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #17834, #17939, #18032, #18040, #18044, #18045, #18064, #18089, #18147, #18151, #18183, #18187, #18430, #18431, #18458, #18623, #18624, #19121 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #17835, #19020, #19021 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17848 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #17838, #17839, #17840, #18285, #18368, #18376, #18390, #19006 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17842 `Ca <- (Al<=0.9, ID<=11, K<=0.2, Na<=0.7, Si<=1.5) [RHS<=3]` | #18280 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17844, #17860 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18282, #18635, #18876 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17846, #18377, #18378, #19019 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17849, #18004, #18373 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18372 `Ca <- (Al<=0.7, ID<=15, Na<=1.3, Si<=0.1, Type<=0) [RHS<=3]` | #17855, #18284, #18386, #18387 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18219 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #17861 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18986 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #17862, #18015, #18056, #19075, #19133 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18235 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17866 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.9, Type<=0) [RHS<=3]` | #17898, #17900 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868, #18227 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18608 `Ca <- (K<=0.1, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18359 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17877 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17878 `Ca <- (Al<=0.6, K<=0.2, Na<=0.8, Si<=0.9, Type<=0) [RHS<=3]` | #17897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17879, #17888, #18611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17882, #17884 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934, #18655 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17886 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18610 `Ca <- (K<=0.3, Na<=1.4, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18615 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17903, #18236 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #18150, #18166, #18222, #18249, #18252, #18255, #18613, #18835, #18978, #18982, #18985, #18998, #19090 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17919, #17923, #17938, #17956, #18048, #18083, #18084, #18085, #18087, #18091, #18092, #18098, #18429, #18437, #18803, #18805 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17920 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=1.2) [RHS<=3]` | #17921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18279 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17925, #18112, #18433, #18460, #18921, #18926 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18059, #19130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18524 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.2, Si<=1.3) [RHS<=3]` | #17928, #18526, #18536, #18548, #18918 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17932 `Ca <- (Ba<=2, K<=1.5, Mg<=0.5, Na<=0.2, Si<=0.8) [RHS<=3]` | #18559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18143 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.3, Type<=1) [RHS<=3]` | #17935, #17936, #18134 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17937, #17940, #18030, #18053, #18054, #18055, #18063, #18109, #18126, #18153, #18436, #18810, #18828, #18840 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17941 `Ca <- (Ba<=0, K<=1.5, Mg<=1.2, Na<=1.5, Si<=0.6) [RHS<=3]` | #18553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17942 `Ca <- (Ba<=1, K<=1.5, Mg<=0.8, Na<=0.2, Si<=0.8) [RHS<=3]` | #17943, #18547, #18560 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17946 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=3]` | #17947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17951, #18058, #18116, #18140, #18444, #18846 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18732 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18417 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #17957, #18406, #18567, #18816 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17959, #17995, #18859, #18861, #19032, #19104, #19112 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17962 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18467 `Ca <- (ID<=5, Mg<=1.5, Na<=0.4, Si<=1.4) [RHS<=3]` | #17964, #18498 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985, #19002, #19005 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #19004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18697, #18698, #18714, #18869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18470 `Ca <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=3]` | #17969, #17971, #18305, #18468, #18471, #18584 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #17973, #18394 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17981, #17984, #18506, #18507, #18511, #18713 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18491, #18502, #18702, #18704 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17988 `Ca <- (Al<=1.2, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=3]` | #18509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18510 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.7) [RHS<=3]` | #17989, #18717, #18862 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17993, #18228, #18738, #18750, #18777, #18945 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18708 `Ca <- (Al<=0.6, ID<=15, K<=1.5, Mg<=0.9, Na<=1.3) [RHS<=3]` | #17994, #18700 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18005, #19023, #19026, #19028 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006, #18484 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18353, #18456, #19086 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18088, #18964 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18771 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.3, Na<=1.4, Type<=3) [RHS<=3]` | #18013, #18014, #18024, #18765, #18772, #18800, #18963, #18965, #18968 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18842 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18809, #18841, #19119, #19127 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18019 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18018, #18096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18071 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=1) [RHS<=3]` | #18021, #18041, #18094 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18027 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18022, #18792, #19120, #19134 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18023 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=3]` | #18035, #18768 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #18026, #18049, #18090, #18097, #18101, #18108, #18457, #18621, #18625, #18627 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18033 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.9, Si<=1.5) [RHS<=3]` | #18075, #19115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19129 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18680, #18914 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18176, #18743, #18789, #18821, #19125 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #18038, #18129, #18733, #18822, #19126 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #18046, #18435, #18684, #18689, #18910, #18917, #19037, #19132 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #18047, #18128 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #18057, #18118, #18124, #18182, #18829 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18443 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18529 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #18068, #18532 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18565 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19118 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=3]` | #18074, #19128, #19131 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18076 `Ca <- (Al<=1.4, K<=1.2, Mg<=0, Na<=0.7, Si<=1.5) [RHS<=3]` | #18531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18845 `Ca <- (K<=1.2, Mg<=1, Na<=0.1, Si<=1.4) [RHS<=3]` | #18079, #18121, #18122, #18992 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18952 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #18081, #18752, #18951, #18995 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #18111, #18528, #18530, #18542, #18731 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #18120, #18269, #18415, #18730, #18943, #18996 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18160 `Ca <- (ID<=15, K<=0.2, Na<=0.8, Si<=1, Type<=1) [RHS<=3]` | #18281 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #18163 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18188, #18676, #18787, #18932, #18956, #18976, #19114 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18190, #18626, #18686 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18206 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.3, Type<=3) [RHS<=3]` | #18191, #18204, #18958, #19048 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18784, #18959 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18195, #18214 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18196 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #18681, #18901, #18902, #18905, #18913 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18791 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18197, #18198, #18212, #18217, #18795 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18199 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.3, Type<=3) [RHS<=3]` | #18774, #18799, #18906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18201 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.3, Type<=1) [RHS<=3]` | #18200, #18904 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18355, #18533, #18534, #19049 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18203, #18908, #18966, #19047 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.6, Type<=4) [RHS<=3]` | #19063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18207 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=1, Type<=3) [RHS<=3]` | #19064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18209, #18790 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18794 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18211, #18796, #18798 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18215 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #19044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18594, #19072 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18223 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #18230, #18609 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19093 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.9, Si<=0.5) [RHS<=3]` | #18224, #18516, #19078 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18226, #18937, #19076 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18254, #18807 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18266 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #19058 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18500 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=0.2) [RHS<=3]` | #18288, #18289, #18710 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18297 `Ca <- (ID<=4, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=3]` | #18306, #18929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #18779, #19041 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18315, #18333, #18767, #19043 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18797, #19065 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #19046 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18326 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Na<=1) [RHS<=3]` | #19055, #19056 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18331, #18354, #18967, #19045, #19062 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18332 `Ca <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18340, #18342 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18345, #18745, #18748, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18348, #18935, #19083 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18351 `Ca <- (Al<=1, K<=0.1, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18352, #18744 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18369 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19069 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5, Type<=0) [RHS<=3]` | #18381, #19070 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #19013 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18562 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18404 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #18519, #19035 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18411 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18556 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18439 `Ca <- (Ba<=1, K<=1.5, Mg<=1, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #18915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18558, #19087, #19088 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18481, #18855, #18887, #18891 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18645, #18646, #18888 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18641, #18642, #18647, #18870, #18883 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18523 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18525 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=1.4, Si<=1.4) [RHS<=3]` | #18539, #18540, #18544 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18537, #19050 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18545 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.6) [RHS<=3]` | #18922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18925 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18568 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #18570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18572 `Ca <- (Al<=0.1, K<=0, Na<=1.2, Si<=0.5) [RHS<=3]` | #18576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18726 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #18582, #18636, #18695, #19012 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18586 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18587, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18590 `Ca <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=3]` | #18591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #18617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18653 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18874 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #18638, #19071 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18643 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=1.4) [RHS<=3]` | #19025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18652 `Ca <- (Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Type<=2) [RHS<=3]` | #18691, #18960 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #18669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #18678, #18693 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18949 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #18685, #18916, #18979, #19094 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18984 `Ca <- (Al<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18692 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18766 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18770 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18962 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18801 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.7, Type<=4) [RHS<=3]` | #19066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #18885 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18864 `Ca <- (Al<=1.2, ID<=15, Mg<=0.3, Na<=1.1, Type<=0) [RHS<=3]` | #18860, #18865 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18894 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.4, Type<=3) [RHS<=3]` | #18907, #18911, #18912 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18896 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=1.1, Si<=1, Type<=3) [RHS<=3]` | #18897, #18898, #18899, #18903 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19024 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Si<=0.3) [RHS<=3]` | #19027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19140, #19141, #19149, #19152, #19153, #19188, #19278, #19283, #19322, #19324, #19329, #19360, #19418, #19425, #19436, #19443, #19473, #19506, #19523, #19544, #19570, #19577, #19594, #19622, #19718, #19744, #19790, #19879, #19907, #19934, #20104, #20342, #20412, #20415, #20479, #20490, #20553, #20612, #20777, #20822, #20826, #20833, #20845, #20867, #20877, #20882, #20883, #20884, #20887, #20896, #20910, #20928, #20947, #20954, #20961, #21047, #21052, #21134, #21275, #21351, #21352, #21393, #21399, #21481, #21495, #21511 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19654, #20168, #20447, #21268, #21381, #21398 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #20606, #20957 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21411 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.7) [RHS<=2]` | #19148, #19429, #19720 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19151, #19404, #19439, #19446, #21470 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19154, #19403 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19416, #19437, #21402, #21404 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19209, #19659, #19660, #20417, #20419, #20989 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19920, #19967 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #21160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19181 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #19160, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #21420, #21522, #21561 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19162 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #19235, #20792 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #20470, #21419, #21424 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19626, #19717, #19730, #19732, #19735, #21521 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19167, #19168, #19311, #19313, #19315, #19664, #19678, #19681 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19169 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19314, #19680, #19690 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19170 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19312, #19316, #19670, #19685 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19644, #19663, #20816, #21040 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19642 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19176 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #19715, #20472, #21370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19295, #21016, #21164 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20523 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #19182, #20528, #21430 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19183 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #20570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #20330, #20671, #21348, #21444 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #21131 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19187 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.3) [RHS<=2]` | #20345, #20507, #21316, #21321, #21325 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20340, #21448 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19192, #19263, #19279, #19326, #19328, #19338, #19398, #19420, #19434, #19442, #19459, #19493, #19514, #19524, #19545, #19574, #19578, #19595, #19648, #19731, #19748, #19846, #19899, #19910, #19993, #20294, #20382, #20473, #20482, #20492, #20508, #20561, #20569, #20616, #20617, #20620, #20668, #20731, #20751, #20753, #20761, #20764, #20767, #20787, #20825, #20827, #20837, #20839, #20847, #20878, #20889, #20909, #20911, #20943, #20948, #20958, #20967, #21042, #21048, #21086, #21153, #21323, #21353, #21395, #21403, #21490, #21499 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19193 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19262, #21376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19196, #19726, #19728, #21173, #21329 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #20794, #21083 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #21423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19202, #19233, #19276, #19277 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19215 `Ca <- (ID<=12, K<=1.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19207, #19216, #19317, #20780, #20913, #21165 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19210 `Ca <- (ID<=15, K<=1.1, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #19214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19284, #19614, #19617, #19623, #19655, #19740, #19741, #19742, #20422, #20448, #20501, #20547, #20633, #20634, #20814, #20879, #20912, #20933, #20993, #21056, #21073, #21391, #21413, #21418, #21422, #21558, #21560, #21562 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20639, #20650, #20652, #21006, #21028, #21078 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19333 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #19213, #20635, #20636 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19217, #19290, #20998 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19226, #19227 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21024 `Ca <- (Al<=1.3, ID<=15, K<=0.4, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19219, #19305, #21090 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #21023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19222, #19300, #19688, #20427, #21034, #21298 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19223, #21035, #21077, #21094, #21303, #21330 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #19224, #20436 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19225, #19400, #19413, #19423, #19440, #19692, #19707, #19724, #20176, #20179, #20996, #21004, #21036, #21308 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #19228, #21025, #21093 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19257, #19258, #19259, #19260, #20454, #20460, #20463, #20465, #20466, #21295, #21306 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19242 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.8, Na<=1.5, Si<=1.5) [RHS<=2]` | #19237, #19241, #19244, #19245, #19246, #19247 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20449 `Ca <- (Ba<=1, ID<=15, Mg<=0, Na<=1.5, Si<=1.4) [RHS<=2]` | #19238, #20783, #21072, #21284 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19239 `Ca <- (Al<=0.3, Ba<=0, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19243, #19249 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19240 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20453 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.8) [RHS<=2]` | #19254, #20456, #20457 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20394 `Ca <- (Fe<=0, ID<=9, K<=1.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20443 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19273, #19274, #19568, #19657, #19761 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19339, #19589, #19658, #20854 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19285 `Ca <- (ID<=2, K<=1.2, Mg<=1.5, Na<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19286, #19666, #19667, #20170, #20180, #20437, #20438, #20781, #21000 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19288 `Ca <- (ID<=15, K<=0.5, Mg<=0.8, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19287, #19293, #19309, #19310 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19308 `Ca <- (ID<=14, K<=0.8, Mg<=0.6, Na<=1.5, Si<=1.4, Type<=0) [RHS<=2]` | #19289, #19291, #19292, #19294, #19307 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19298 `Ca <- (ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #19296, #19297, #19299, #19302 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19301 `Ca <- (ID<=11, K<=0.4, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19304, #20420, #20421, #20429, #20430, #20433 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19306 `Ca <- (ID<=15, K<=1.1, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19694, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19320 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19318, #19319 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19323, #19342, #19586, #20387, #20619, #21312, #21555 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585, #21508 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19327 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #19592, #19597, #20832 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19335 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #19656, #20934, #21264, #21415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19729 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19823, #20009, #20089, #20857 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20360 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #19341, #19343, #19504, #19584, #19590, #19767, #19768, #19775, #19807, #19877, #19878, #19883, #19928, #19930, #19931, #19940, #19994, #20128, #20288, #20361, #20362, #20375, #20831, #20840, #20842, #20846, #20865, #20875, #20876, #20969, #20971, #20973, #20984, #21149, #21361, #21367, #21491, #21525, #21553, #21554 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19772, #19788, #20225, #20232, #20233, #20234, #20235, #20860, #20982, #21192, #21529 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20365 `Ca <- (Al<=0, Na<=0.1, Si<=0.4, Type<=1) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19796, #19836, #19862, #19906, #20380, #20381, #20386, #20389, #21111, #21117, #21537, #21538 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20871, #20872, #20873 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348, #19351, #19352, #20708, #20723, #20724 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20766 `Ca <- (Al<=0, Ba<=0, Mg<=1.3, Si<=1) [RHS<=2]` | #19355, #20715, #20716 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21358 `Ca <- (Al<=0, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #19356, #19357, #19834, #19835, #19858, #19870, #19924, #19936, #19991, #19992, #20320, #20978, #21556 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20095 `Ca <- (Al<=0.4, Ba<=1, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.5) [RHS<=2]` | #19362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20052 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19364 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21182 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7, Type<=1) [RHS<=2]` | #19365, #19367, #21195, #21196, #21197, #21198, #21199, #21200 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19366, #20068, #20070, #21194, #21224, #21249 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20099 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19368, #19369, #19370, #19372 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20067 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19373, #20026 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #20059 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19378, #19538, #19556, #19559, #19561, #20084, #20588 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19863 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.5, Na<=1.1, Si<=0.2) [RHS<=2]` | #19380, #19384, #19769, #19819, #19820, #19821, #20077, #20200, #20204, #20222, #20223, #20226, #20286, #21189 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19771 `Ca <- (Al<=0.3, K<=0.8, Mg<=1, Na<=1.4, Si<=0.2) [RHS<=2]` | #19382, #19386, #19780, #20012, #20025, #20212, #20224, #21191, #21221 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #19383, #19387, #19822, #20079, #20290, #21187 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #20219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #20091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20092 `Ca <- (Al<=0.7, Ba<=0, K<=0.4, Mg<=0.3, Na<=1.3, Si<=1.4) [RHS<=2]` | #19389, #20586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20138 `Ca <- (K<=0.8, Mg<=0.4, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19390, #19950, #19952, #20309, #20589, #20594 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20075 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=1.4) [RHS<=2]` | #19391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21184 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.5, Si<=0.7, Type<=3) [RHS<=2]` | #19393 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19849, #19850, #20296, #20297, #20298, #20312 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #20172, #20529, #20960 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20880 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.2) [RHS<=2]` | #19399, #20941 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #19402, #19409, #19411, #21471 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19406 `Ca <- (Al<=0.2, ID<=9, K<=1.5, Na<=0.5, Si<=0.2) [RHS<=2]` | #20533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19408, #20532 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19412, #19424, #19671, #20428, #20435 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #21280 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #19616, #20838, #20886, #20888, #20890 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19421 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #20951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19422 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21272 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=2]` | #19427, #20949 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #21409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19432, #19719, #19722, #21039 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21263 `Ca <- (ID<=10, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #19433 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20173, #20416, #20609, #20940 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897, #20936 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441, #20891, #21412 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #20177, #20894, #20898, #21265, #21414 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20899 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.4) [RHS<=2]` | #19445, #20178 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19449 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19941, #20120 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21357 `Ca <- (Al<=0.6, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21355, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19921 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #20130 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19454 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21225, #21226, #21227, #21242, #21253 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19456 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #19496, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19457 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.7, Si<=1.3, Type<=2) [RHS<=2]` | #19462, #20334, #20336, #20575, #20727, #20920, #21201, #21222, #21339 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19469, #19499, #19500, #19521, #19522, #20019, #20022, #20023, #20045, #20103, #20583, #20709, #21203 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19476, #19477, #19479, #20338, #21251, #21252, #21254 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19463 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #19510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19464 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #20697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19480 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.4, Type<=3) [RHS<=2]` | #19467, #19554, #19890, #20259, #20579, #21236 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19980, #20146, #20327, #20917, #21136, #21313 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19960 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.3, Type<=0) [RHS<=2]` | #19478, #19956, #19961, #20150 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19481 `Ca <- (Ba<=0, Mg<=0.1, Na<=1, Si<=1.4, Type<=1) [RHS<=2]` | #20593, #20763, #21202 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #20737, #20739 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19483 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #20339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19486 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=0) [RHS<=2]` | #19979, #20160 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19491, #19513, #19557, #20591, #20743, #20756, #21233 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19563 `Ca <- (Ba<=0, K<=1, Mg<=0.6, Na<=0.3, Si<=1.1) [RHS<=2]` | #19490, #19527, #19528, #19529, #19553, #20720, #20722, #20749 | sbilanciata × 8 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19492, #19515, #19996, #20341, #20352, #20582, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19900 `Ca <- (Al<=0.9, K<=1, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=2]` | #19495, #19837 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19497 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20081 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19531, #20020, #20021, #20034 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19501, #19792, #20230, #21220 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #21500 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #19503, #20267, #20694, #21230 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19507 `Ca <- (Ba<=0, K<=0.5, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #20044, #20060, #20738 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19875 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19793, #19797, #20299, #20580, #20691 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19516 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0.2, Si<=1.4) [RHS<=2]` | #19533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19517, #21341, #21436 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19546, #20106, #20107, #20585, #20596 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #20559, #20703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19525, #19543, #19548, #20078, #20085, #20086, #20087, #20706, #20707, #20741, #20744, #20757, #21223, #21234, #21235 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19530 `Ca <- (Ba<=0, K<=0.4, Mg<=1.3, Na<=0.3, Si<=1.1) [RHS<=2]` | #20925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19558, #20700, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19536 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.5, Si<=1.4) [RHS<=2]` | #21449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19537 `Ca <- (Ba<=0, K<=0, Mg<=0.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #20587 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19737 `Ca <- (Al<=0, ID<=15, Na<=0.1, Type<=1) [RHS<=2]` | #19539, #19549, #19575, #19591, #19596, #19919, #20127, #20357, #20478, #20844, #21460, #21464, #21466, #21468, #21469, #21472, #21473 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19551, #20755 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19982 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=1.1, Type<=3) [RHS<=2]` | #19552, #19981 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19560 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19562, #20919, #21114, #21450 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20834 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #19565, #19588, #19593 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21530 `Ca <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #19569, #19781, #19828, #19865, #19866, #19867, #20302, #21540 | sbilanciata × 6; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581, #20830 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19601, #20139, #20141, #20319, #20849, #21116, #21129 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #19600, #20004, #20853, #21334, #21442 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19605 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19603, #19604, #19606, #19613, #20390 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19607, #19609, #19610, #19612 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19611, #21301 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19618, #20782 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #20988 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #20994, #21007, #21081 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20995 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #21003, #21013, #21020, #21162 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20483, #20790, #21507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19631 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.4) [RHS<=2]` | #20793 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19632, #21014, #21015, #21163, #21170 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #21011, #21161 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #21167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #21029, #21168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #19641, #21031, #21038, #21169, #21172 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20494 `Ca <- (Al<=0.1, ID<=4, Na<=1.2, Si<=0.5) [RHS<=2]` | #19650, #19743, #21397 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19651, #19673 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #21377 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20991 `Ca <- (Al<=1, ID<=15, K<=1.3, Mg<=0.7, Na<=0.1) [RHS<=2]` | #19661, #20474 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20665 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=2]` | #19662, #20986 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21017 `Ca <- (Al<=1.3, ID<=12, K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19665, #20985, #20997, #20999, #21085, #21087, #21179 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19668 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #19689, #19691, #21288, #21299 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19669, #19672, #19674, #20451, #21289, #21520 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20990 `Ca <- (Al<=0.8, ID<=15, K<=1.2, Mg<=0, Na<=1) [RHS<=2]` | #19675, #20987 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19676 `Ca <- (Al<=0.8, ID<=15, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19677, #19682, #19693, #19697, #19698, #19703, #21294, #21296, #21300 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #19701 `Ca <- (Al<=1, ID<=15, K<=0.8, Mg<=0.6, Na<=1.4, Si<=1.5) [RHS<=2]` | #19679, #19684, #19696, #19699, #19700, #19702, #21285, #21292, #21293 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #19687 `Ca <- (Al<=0.8, ID<=13, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19683, #19686, #21297 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19704, #20425, #21380 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19706 `Ca <- (Al<=0.8, ID<=2, K<=1.1, Mg<=1.5, Si<=0.4) [RHS<=2]` | #21563 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19709 `Ca <- (Al<=0.8, ID<=14, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=2]` | #19710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711, #21018 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713, #21022 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19714 `Ca <- (Al<=0.8, ID<=9, K<=1.5, Mg<=1.5, Si<=0.1) [RHS<=2]` | #21519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21385 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19721 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19723, #19736 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19727 `Ca <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19725, #21021 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20895 `Ca <- (Al<=0.1, ID<=8, K<=0, Na<=1.5) [RHS<=2]` | #19733 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21386 `Ca <- (Al<=0.1, ID<=13, Mg<=0.8, Si<=1.5) [RHS<=2]` | #19734, #21388 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19738 `Ca <- (Al<=0.4, Ba<=0, ID<=15, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #21174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #19746, #19747, #21514 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21097 `Ca <- (Al<=0.8, K<=1.3, Mg<=0, Na<=0.4, Type<=2) [RHS<=2]` | #19752, #19999, #20659 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19753 `Ca <- (Al<=0.6, K<=1.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=2]` | #19755, #20660 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21478 `Ca <- (Al<=0, Mg<=1.3, Na<=0.6, Si<=1.2) [RHS<=2]` | #19756, #21497 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19757, #20695 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #19911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19891 `Ca <- (Al<=0.7, K<=1, Mg<=0.3, Na<=0.6, Si<=1.3) [RHS<=2]` | #19759, #20260, #20261 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #20003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19762, #20850 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19801, #19803, #20236, #21190 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19856, #19859, #19882 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19861, #19874, #20010, #20066, #20201, #20202, #20205, #20300, #21193, #21205 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #19778, #20011, #20301 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19779 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19782, #20377, #21528 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19784, #19860, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19785 `Ca <- (Al<=0.3, K<=0.4, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20213, #21532, #21550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20384, #21207 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690, #20735 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19802 `Ca <- (Al<=1.1, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20656 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19808, #20658, #20758 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20218 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19810 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #20033 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #20262 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #21245 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19832 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.6, Si<=0.6) [RHS<=2]` | #19813, #19830 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #20198, #20258 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20197, #20199, #20273 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19885, #20209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19824 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19826, #20018 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20031, #20863, #21527 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19829, #21557 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19831 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #20042 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #19964, #20255 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19838, #20216, #20303, #21183, #21208 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19839 `Ca <- (Al<=0.4, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.5) [RHS<=2]` | #21246 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19841 `Ca <- (Al<=0.6, K<=0.4, Mg<=1.2, Na<=0.3, Si<=1.5) [RHS<=2]` | #19840, #19848, #20015, #20206 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19843 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.3, Si<=1.3) [RHS<=2]` | #20295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19903, #19904, #19927, #19966, #20306, #21186 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19854 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20207, #20208, #20210 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19857, #20220, #20228, #20229, #20231, #21188, #21216 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20268 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074, #20269 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19872 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Na<=0.4, Si<=0.4) [RHS<=2]` | #19897, #20046, #20276 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #19873, #20291, #20292, #20293, #20964 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19880 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=2]` | #19905, #19978, #20576 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19881 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.2, Si<=1.4) [RHS<=2]` | #20578 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20350, #21344 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19893, #20696, #20698 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19901, #20093, #20270, #20304 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20305 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #21135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21485 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.5) [RHS<=2]` | #19909 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19912 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19968, #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20143 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #19946, #19948, #20248, #20254, #20264, #20265 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19953, #19959, #20246, #20251, #21185 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19954 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20257, #20308 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #19984, #20307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19975 `Ca <- (Al<=0.6, Mg<=1.3, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19974 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20154 `Ca <- (K<=0.4, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19977, #20152 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #19997, #20186 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20000 `Ca <- (Al<=0.5, Ba<=1, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20981 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20005, #20678 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20006, #20013, #20869 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21071 `Ca <- (K<=1.3, Mg<=1.5, Na<=0, Type<=0) [RHS<=2]` | #20008, #20051, #20062, #20088, #20101, #20102, #20335, #20440, #20623, #21204, #21429 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20014 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #20061, #20859, #20868 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20028, #20036, #21209 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20029 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #20076, #21211, #21250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20050 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=2]` | #20035, #20049, #20072, #20082, #20083 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #20037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #20053 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20760 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=2]` | #20054 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20055 `Ca <- (Al<=0.5, Ba<=0, K<=1.5, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=2]` | #20080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20721 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=0.3, Si<=1) [RHS<=2]` | #20056, #20057, #20058 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20064, #20862, #20870, #20874 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #20069, #20681, #21455 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21453 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20073 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #21239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20677 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1) [RHS<=2]` | #20094, #20595, #20673, #20704, #21241 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20356 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #20096, #20109, #20442, #20624, #21322 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20584 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #20105, #21347 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20116, #20395, #20396, #20602, #21505 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20114, #20779 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20621, #20625, #20626, #20851, #21356, #21366, #21428, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20121 `Ca <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20123, #20126, #20188 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20148 `Ca <- (K<=0.5, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #20122, #20140, #20147, #20151, #20162, #20187, #20263, #20310, #20311, #20318 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20125 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #20124, #20159, #20189, #20190, #20191, #20243, #20244, #20314, #20315, #20574 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20131 `Ca <- (K<=0.2, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #21127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20192, #20193 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20145, #20156, #20266 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20149 `Ca <- (K<=0.4, Mg<=0.7, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20249, #20279, #20316, #20317 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20161 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #21130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #20163, #20313, #21126 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20164, #20165, #20169, #21274 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20530, #20543 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174, #20542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20237 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20238, #21332 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21524 `Ca <- (Al<=1.3, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20239, #20852 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20240, #20241, #20242, #20281 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20245 `Ca <- (Al<=0.4, K<=0.5, Mg<=0.8, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20247, #20277 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20278 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.7, Na<=1.3, Si<=1.3, Type<=0) [RHS<=2]` | #20252, #20253 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20274 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #20271, #20272, #20275 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20280 `Ca <- (Al<=0.6, K<=0.1, Mg<=1.5, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #20282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20285 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.6, Na<=1, Si<=0.3, Type<=1) [RHS<=2]` | #20283, #20284, #20287 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20333 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.6, Type<=2) [RHS<=2]` | #20326, #20662, #20916 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #21213, #21350, #21443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20331 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #21438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20332 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #20666, #20675, #20676, #21181 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #20337, #20701, #21343, #21437 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21132 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21456 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20347, #20670, #20672 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #20385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20391 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #20439, #20590, #20929 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #21457 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21440 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20592 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21335, #21445, #21447 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20418 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.3) [RHS<=2]` | #20426, #21027, #21030 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21096 `Ca <- (Ba<=0, ID<=13, K<=1.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20462, #20469, #20475, #20812, #20817, #20818, #21095 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #21541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20485 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #21375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #21282, #21512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #20500, #21390 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20504 `Ca <- (Al<=0, K<=0.1, Mg<=0.4, Na<=1.5) [RHS<=2]` | #20836, #21459 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20506, #21104, #21105, #21452 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20509, #21434 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21101, #21102, #21106 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21103, #21113 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #21318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20534, #20535, #20537 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21050 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #20538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20544 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.2, Type<=1) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20551, #20674, #20689, #20705, #20752, #21217, #21218, #21219 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21476 `Ca <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #20555, #21146 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #20726 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #20728, #20762 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20945 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #20607, #20946, #21178, #21290, #21309 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20955 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20608, #20956 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #20647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #20711, #20713, #20725, #20742, #21180, #21231 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #20684, #21480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20699 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #20680, #20682, #20693, #20759 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20685 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.4) [RHS<=2]` | #20702, #20754 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #21229 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #20730, #20733, #20734, #20745, #20966 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #21210, #21240 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20771 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #20856, #20906, #21005, #21148, #21387, #21446, #21493 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20802 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20804 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #20808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20819 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.3, Na<=1.3) [RHS<=2]` | #20805, #21291 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #21091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20807 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=1) [RHS<=2]` | #20811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #21092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21147 `Ca <- (K<=1, Mg<=1.5, Na<=0.5, Si<=0) [RHS<=2]` | #20861, #20907, #21258, #21489 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20864, #20979 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20900 `Ca <- (Al<=0.4, ID<=2, K<=0, Na<=1.5) [RHS<=2]` | #20935, #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #21340, #21342, #21345 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20923 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #21112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20924 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #20926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20944 `Ca <- (Ba<=0, ID<=7, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #20950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20963 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #21243, #21244, #21257 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #20977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20992 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #21009, #21010, #21075, #21084 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21037 `Ca <- (Al<=0.2, ID<=8, K<=1.5, Mg<=1.5, Na<=0.4) [RHS<=2]` | #21171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21045 `Ca <- (Al<=1.3, ID<=15, K<=0.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #21041, #21043, #21044, #21089 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #21068, #21122, #21138 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21128 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #21139 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21123, #21137, #21326 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21099, #21121 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #21124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #21336, #21433 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21119 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #21125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21120 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21212 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21237 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=0.2, Si<=1.3, Type<=3) [RHS<=2]` | #21238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21286 `Ca <- (Ba<=1, ID<=14, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21307 `Ca <- (Ba<=0, ID<=15, K<=0.9, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21304, #21305 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21324 `Ca <- (Al<=0, Mg<=1, Na<=1.5, Type<=0) [RHS<=2]` | #21365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21333 `Ca <- (Al<=1.2, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=2]` | #21337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21441 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21338 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21451 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #21346 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21548 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21564 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #21565, #21566, #21569, #21571, #21572, #21594, #21597, #21598, #21599, #21600, #21601, #21603, #21605, #21606, #21609, #21638, #21641, #21644, #21646, #21647, #21648, #21649, #21659, #21669, #21671, #21674, #21676, #21677, #21687, #21688, #21710, #21711, #21713, #21714, #21732, #21733, #21734, #21735, #21757, #21758, #21767, #21782, #21783, #21788, #21792, #21793, #21837, #21838, #21855, #21868, #21879, #21896, #21912, #21913, #21914, #21917, #21928, #21933, #21936, #21942, #21943, #21947, #21948, #21949, #21950, #21987, #22011, #22022, #22026, #22028, #22030, #22032, #22039, #22056, #22076, #22097, #22101, #22109, #22149, #22159, #22179, #22201, #22203, #22258, #22275, #22283, #22305, #22338, #22340, #22346, #22347, #22377, #22388, #22401, #22413, #22451, #22495, #22497, #22541, #22590, #22622, #22641, #22662, #22677, #22690, #22757, #22777, #22783, #22849, #22943, #22953, #22960, #22998, #23010, #23047, #23058, #23069, #23074, #23098, #23103, #23108, #23117, #23121, #23128, #23137, #23139, #23150, #23188, #23204, #23236, #23241, #23270, #23274, #23276, #23287, #23297, #23299, #23303, #23347, #23349, #23350, #23351, #23353, #23354, #23358, #23377, #23381, #23386, #23417, #23427, #23460, #23464, #23482, #23484, #23485, #23486, #23509, #23515, #23571, #23580, #23584, #23592, #23603, #23610, #23618, #23626, #23630, #23634, #23658, #23668, #23680, #23698, #23710, #23724, #23740, #23745, #23751, #23757, #23768, #23782, #23801, #23827 | condizione ridondante × 172; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21636, #21640, #21787, #21789, #21817, #21854, #21865, #21880, #21895, #21972, #22001, #22019, #22035, #22045, #22058, #22085, #22356, #22573, #22725, #22928, #23326, #23743, #23754 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23560 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23197, #23551, #23758 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21582, #21621, #21839, #22243, #23055 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21587, #21627, #21629, #21840, #21853, #22130, #22255 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21841, #21843, #22131 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21576 `Ca <- (Al<=0.2, ID<=3, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #21578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #23126 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23721 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #21579, #22065, #22308, #23048 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #22213 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #21850, #22066 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21618, #21844, #22093, #22162, #22187, #22215 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21708, #22242 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21848, #22188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #22142, #22277 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22991, #23059, #23113 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21595, #21604, #21607, #21846, #21847, #22075, #22980, #22981, #23042, #23111, #23114 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21608, #21612, #21620, #22062, #22167, #22234, #22241, #22959, #23041, #23043, #23045, #23095, #23159, #23429, #23444, #23488 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #21610, #22010, #22580, #22859, #22868, #22993, #23793 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21611, #22987, #23065, #23178, #23281, #23462 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #21835, #22174, #22180, #22190 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #21614, #23049 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23050 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21616, #21617, #23060 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #23030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22990, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23125 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #21623, #22194, #23061, #23135 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21624 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #23027, #23088, #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21625 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21626, #21628, #22191, #22985, #22986, #23004 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #22240, #22261, #22290 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23706 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #21631, #21916 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21919, #21964, #22286, #22291, #22335, #22344, #23424 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21634, #21962, #22345, #22371, #23512, #23715 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21637, #21905, #22343, #22352, #23490, #23511 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21639, #21904, #21946, #23711 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23726 `Ca <- (Al<=0.1, ID<=5, K<=0, Si<=1.5) [RHS<=1]` | #21642, #21955 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #23690 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21712, #21718, #23375 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21652 `Ca <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1]` | #21740, #21747 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21654, #21764, #21768, #23374 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21665, #21673, #23366, #23367 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21656 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.5) [RHS<=1]` | #21661, #21662 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675, #21685 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #21664, #21715 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #23368, #23370 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21668 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21670 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Mg<=1.5, Si<=0.9) [RHS<=1]` | #21716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21719, #21723, #21779 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #23696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23382 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #21679, #21689, #21794, #23089, #23273, #23286, #23356, #23463, #23688, #23693, #23694 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #21762, #21765, #23052, #23084, #23282, #23359 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21683, #21746, #21760 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #21774 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22262 `Ca <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=1]` | #21690, #22140, #22266, #23491, #23586, #23641 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21861 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #21691, #21906, #21910, #21911, #21927, #21930, #21932, #21940, #21958, #22134, #22315, #23037, #23423, #23572, #23590, #23640, #23702, #23729 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23187 `Ca <- (ID<=1, K<=1.3, Mg<=0.4, Na<=0.8) [RHS<=1]` | #21692, #21706, #21965, #21966, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23026, #23180, #23364, #23428, #23443, #23447, #23465, #23574, #23713, #23723, #23730, #23876, #23879, #23880, #23881 | condizione ridondante × 21; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #21693 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #22185, #23097 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #21828, #22171, #22984, #22995, #23587 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #21697, #21908, #22117, #22979, #23168 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21698, #21699, #23025 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21700 `Ca <- (ID<=5, K<=1.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #21832, #22976 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21701 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #21827, #23024 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23181 `Ca <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #22107, #23489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21703, #23011 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #22139, #23514 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21705 `Ca <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #21809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23483 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #21707, #22932, #22963, #22966, #23149, #23363, #23708 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21720, #21754 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21721 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #23598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21724 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=0.7, Si<=1.3) [RHS<=1]` | #21726, #21781, #23646 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21725, #23647, #23677 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21729 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=1]` | #21727, #21728, #21730 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21737, #21738, #21759, #22089 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #22063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21753, #21755, #21756, #21778 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23585 `Ca <- (ID<=2, K<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21744, #22060, #22077, #23063, #23075 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23280 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21745, #23283, #23360, #23458 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #21769 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23436 `Ca <- (Al<=0.5, ID<=5, K<=1.3, Mg<=0, Na<=0.2) [RHS<=1]` | #21751, #22161, #22164, #22173, #22189, #22193, #23156, #23748 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21771 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22087, #23669 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22594 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=1]` | #21785, #22593 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21797 `Ca <- (Ba<=1, ID<=2, Mg<=1.5, Na<=0) [RHS<=1]` | #21786, #21866, #21872, #21888, #21970, #21997, #22018, #22025, #22027, #22029, #22031, #22033, #22071, #22094, #22099, #22102, #22141, #22156, #22172, #22192, #22202, #22204, #22263, #22282, #22297, #22327, #22339, #22372, #22379, #22390, #22412, #22431, #22494, #22496, #22582, #22620, #22632, #22644, #22759, #22933, #22973, #23033, #23046, #23056, #23062, #23070, #23073, #23087, #23090, #23096, #23099, #23104, #23144, #23172, #23189, #23205, #23237, #23250, #23272, #23275, #23277, #23338, #23357, #23393, #23419, #23459, #23461, #23500, #23513, #23558, #23588, #23600, #23604, #23612, #23620, #23628, #23631, #23645, #23663, #23674, #23735, #23744, #23750, #23756, #23762, #23780, #23817, #23831 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #21790 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #21791, #23038 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23064 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21799 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #21934, #21935 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22972 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=1]` | #21800, #21801, #21802, #22970 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #21803, #22151, #22184, #22994 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21804 `Ca <- (ID<=15, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #21833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21808 `Ca <- (ID<=6, K<=0.7, Mg<=0.6, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21805, #21807, #21825, #21829, #23152 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #21806, #22182 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21810 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #21812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21818, #21823 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21815 `Ca <- (ID<=15, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22957, #23162, #23163 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21816, #21824, #22216 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22997 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21819, #21831 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21820 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #22223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21821 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21822 `Ca <- (ID<=15, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #21830, #22225 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21834 `Ca <- (ID<=11, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23161 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21842 `Ca <- (Al<=0.2, ID<=13, Mg<=1.5, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22068 `Ca <- (Ba<=1, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #21845, #22955 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23002 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #21852, #23016 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #22319, #22988, #22989, #23022, #23589, #23621, #23624 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21863 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #22332, #23169, #23623 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #22323, #22971, #23186, #23442, #23457 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22950 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #21870, #21875, #21898, #22392, #22394, #22396, #22397, #22410, #22430, #22432, #22440, #22465, #22477, #22502, #22513, #22521, #22523, #22525, #22527, #22539, #22572, #22578, #22586, #22588, #22604, #22951, #23316, #23348, #23402, #23477, #23479, #23480, #23636, #23776, #23777, #23797, #23810, #23838, #23859, #23866 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #21871 `Ca <- (Al<=1, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #22592, #22601, #23340 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23812 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=1]` | #21873, #21971, #22381, #22398, #22602, #22638, #22722, #23315 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #23312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21877, #21878, #21902, #23209 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22945 `Ca <- (Al<=0, K<=0.4, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21881, #22551 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21903 `Ca <- (Al<=0.1, Ba<=0, Na<=0, Type<=0) [RHS<=1]` | #21883, #21976, #22004, #22021, #22036, #22046, #22059, #22090, #22556, #22714, #22920, #23252, #23309 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #21885, #23737, #23872 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23619 `Ca <- (Al<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #21886, #21897, #22459, #22552, #22919, #22944, #23339, #23561 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22467 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #21889, #22473 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22462 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21890, #22005 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #22421, #22789 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #21892, #22618, #22791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21894 `Ca <- (Al<=0, Ba<=1, K<=0.6, Mg<=1.2, Si<=0.4) [RHS<=1]` | #21900, #22442, #22443, #22458, #22545, #22822 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22456 `Ca <- (Al<=0.3, K<=1, Mg<=0.7, Na<=1.4, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22474, #22706, #22850, #22889, #23861 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21907 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #21929, #21931, #22137, #22817, #23017, #23147 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #21909, #22053, #22136, #22774 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21915, #21918, #21921, #21959, #21960 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21920, #21922, #21938, #22143, #23036 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23709 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #21923, #21961, #21963, #22111, #22127, #22129, #22138, #22285, #22296, #22321, #23018, #23184, #23438, #23714 | condizione ridondante × 12; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21937 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23136 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #21939 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941, #22773, #23365, #23575, #23720 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21944, #23124, #23722 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23697 `Ca <- (Al<=0.1, ID<=3, K<=1.3, Si<=0.9) [RHS<=1]` | #21945, #22267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23140 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #21953 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23731 `Ca <- (Al<=0.7, ID<=1, K<=1.3, Si<=0.4) [RHS<=1]` | #21967 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23313 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=1]` | #21969, #22596, #22600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22645 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #21973, #21975 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22642 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22678, #22697, #22713 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #22002, #22691 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979, #22625, #22661 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980, #23328 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21983, #21988, #22704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21984 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #21994, #21996 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22664, #22689 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990, #22676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22624 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #21991 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999, #22000, #23210 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22540, #22886 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22720 `Ca <- (Al<=0.1, Ba<=1, K<=0.9, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22550, #22581 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22023 `Ca <- (Ba<=1, K<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22816, #22818 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22095 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #22024, #22038, #22054, #22061, #22092, #22557, #22724, #22924, #23325 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #22055, #22384, #22385 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22041 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #22380, #22389, #22425 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22043 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #22386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22044 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #22135, #22968, #23422, #23510, #23746 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22047 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1]` | #22387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22048 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.1, Type<=2) [RHS<=1]` | #22520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22052, #22257, #22633 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #22067, #22098, #23051, #23487 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #22069 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22070, #22254, #22279 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23582 `Ca <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=1]` | #22072, #22073, #22074, #23068 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22080, #22081, #22084, #22088, #23685, #23687 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22082, #22083, #23372, #23373 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23371 `Ca <- (Al<=0.6, Ba<=0, ID<=15, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22091, #23376 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #23456 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23134, #23285, #23581, #23803 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22113 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22324, #22325, #22369, #22370, #23882 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #22115, #22128, #22293, #22294 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22116, #22247, #22295 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22122 `Ca <- (ID<=15, K<=1.3, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22274 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22362, #22363 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22123 `Ca <- (ID<=5, K<=1.3, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22124, #23015 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22125 `Ca <- (ID<=7, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22152, #22248, #22329, #22365, #23649 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23012 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22133, #22177, #22214 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22251 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.8, Na<=0.4, Si<=1.5) [RHS<=1]` | #22146, #22250, #22252, #22253 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22160 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22148, #22175 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22157 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.1) [RHS<=1]` | #22154, #22155, #22158, #22364, #23678 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22237 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=1]` | #22163, #22239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22165 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23155 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22166, #22169, #22217 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22168 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #22178, #22196, #22222, #22238 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #22183, #22195, #23005 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22197 `Ca <- (Al<=0.6, ID<=6, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.8) [RHS<=1]` | #22200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #22198, #23013 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22205 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #22235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22206 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22207 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22331 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Si<=0.4) [RHS<=1]` | #22208, #22212 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23445 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #22210, #22312, #23435, #23441, #23446 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23006 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #22211 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22218, #23021 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22220 `Ca <- (Al<=1.5, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23650, #23673 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22221 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22228, #22230, #23154 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22226, #22233 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22231 `Ca <- (Al<=0.3, ID<=6, K<=1.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23431 `Ca <- (Al<=0.5, ID<=4, K<=0.5, Mg<=0, Na<=1) [RHS<=1]` | #22236, #22334 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22744 `Ca <- (K<=0, Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22244, #22967, #23032, #23418 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22245 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22956, #23158, #23644 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22246, #22292, #22309, #22348 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22265 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22249, #22287, #23035, #23426, #23439, #23440 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22330 `Ca <- (Al<=0.2, ID<=4, K<=1.3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22256 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22259 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22264, #22307, #23503 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22260 `Ca <- (Al<=1.5, ID<=15, K<=0.4, Mg<=0, Si<=0.1) [RHS<=1]` | #22314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22269 `Ca <- (Al<=0.1, ID<=9, K<=1.3, Mg<=0.9, Si<=1.1) [RHS<=1]` | #22270, #22304 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22272 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.9, Si<=1.3) [RHS<=1]` | #22271, #22281, #22333, #22336, #22337, #22349 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22322 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=1, Si<=0.1) [RHS<=1]` | #22280, #22303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22299 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #23504 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22313 `Ca <- (Al<=0.8, ID<=4, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #23493 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22350, #22355, #22357, #22358 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23498 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=0.9, Si<=1.2) [RHS<=1]` | #22354, #23496, #23497, #23499, #23501 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22361 `Ca <- (Al<=1, ID<=15, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #22360, #23873, #23874, #23877, #23878 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22461 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22373, #22493 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #22454, #23816 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383, #22599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22382, #22391, #22450, #22487, #22489, #22505, #22536 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22438, #22481, #22512, #22840, #22851, #22890, #22891, #23862 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22567 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #22411, #22543, #22565, #22589 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22480, #22790 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22532 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=1]` | #22420, #22503, #23860 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22509 `Ca <- (Al<=0.4, K<=0.1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22424, #22486, #22510, #22535, #22699, #23857, #23869, #23870 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23819 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.2, Si<=0.2, Type<=2) [RHS<=1]` | #22428, #22779, #22904 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22514 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=1, Si<=0.1) [RHS<=1]` | #22429, #22466 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22447, #22566, #22587, #22827 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22449 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22445, #22446, #22492, #22626, #22636, #22825, #22826, #22829 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22437, #23564, #23565 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22441, #22444, #22457, #22528, #22707, #22708, #22780, #22823, #22824, #22833, #23343, #23559, #23822 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22828 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #23234 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #22498, #23235, #23240 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22471 `Ca <- (Al<=0.7, K<=0.4, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #22482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22476 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22485 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #22488, #22506, #22507, #22511, #22853, #22854, #22894, #23811, #23813, #23825, #23858, #23871 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22531, #22537, #23251, #23254, #23563 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22534 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=1.3, Si<=0.1) [RHS<=1]` | #22533, #22888 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22544 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #22542, #22893 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22547 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #23809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898, #23818 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22922 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #22595, #22598, #22607, #22634, #22654, #22655, #22700, #22703, #22716, #22721, #22756, #22769, #22776, #22867, #22869, #22923, #22931, #23039, #23040, #23268, #23307, #23314, #23324, #23336, #23468, #23476 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23346 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1, Si<=0.3, Type<=3) [RHS<=1]` | #22597, #22715 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23119 `Ca <- (Al<=0, ID<=15, Na<=0.4, Si<=0.1, Type<=1) [RHS<=1]` | #22603, #22693, #22694, #22860, #22862, #23267 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22605 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22606 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22608 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #22613, #23335 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22616 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22646, #22695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22621 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22656, #22663, #22670, #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #22631, #22688, #23331, #23332, #23337 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22630 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=1]` | #23330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22647, #23245 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22929 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #22652, #22675, #22696, #22736, #23333 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23151 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #22653, #22673, #22683, #22692, #22705, #22762, #22778, #22810, #22855, #22905, #22965, #23009, #23034, #23044, #23071, #23072, #23076, #23100, #23101, #23102, #23107, #23115, #23118, #23127, #23130, #23138, #23146, #23203, #23224, #23239, #23289, #23298, #23301, #23308, #23352, #23355, #23369, #23380, #23383, #23387, #23448, #23454, #23492, #23556, #23573, #23583, #23591, #23601, #23605, #23617, #23622, #23643, #23660, #23671, #23689, #23705, #23717, #23725, #23733, #23763, #23781, #23799, #23804, #23830 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23227 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #22657, #23543 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22669 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22671 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22672, #22684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23116 `Ca <- (Al<=0, ID<=10, Na<=0.5, Si<=0.1, Type<=1) [RHS<=1]` | #22685, #22848 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22687 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.6, Na<=0.4, Si<=1.1) [RHS<=1]` | #23625, #23627 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22709 `Ca <- (Al<=0.3, Ba<=1, K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=1]` | #23334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22795, #22897, #22903, #23452, #23467 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22729, #22738, #22766, #22772, #22899, #22901, #22902 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22735 `Ca <- (K<=0.1, Mg<=1.4, Na<=0.1, Si<=0.2, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22742 `Ca <- (K<=0.1, Mg<=0.4, Na<=1.3, Si<=1.3, Type<=0) [RHS<=1]` | #22877, #22900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23848 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23863 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22754, #22881 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22755 `Ca <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22875 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22871, #22872, #22876 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22831 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22811 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22787 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22788 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22892 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22793, #22794, #22845, #22866 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22804, #22805, #22807, #22808, #22838, #23835, #23837, #23845 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23836 `Ca <- (Al<=0, K<=1.3, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22798, #22803, #23847 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22802 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.6, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809, #23832 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22813 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #22814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23852 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22820 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22885 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.1, Na<=1.5, Si<=0.7, Type<=0) [RHS<=1]` | #22830, #22843 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22836, #22841 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22842 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22844 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #22847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22873 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22882 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23220 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1]` | #22887, #23562 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23865 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22916 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.5, Type<=0) [RHS<=1]` | #23398, #23399, #23466, #23526, #23529 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22918, #23407, #23524, #23525, #23527, #23528, #23567 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #23341 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22958 `Ca <- (Ba<=1, ID<=5, K<=1.1, Mg<=0.9, Na<=1, Si<=1.1, Type<=0) [RHS<=1]` | #23164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22961 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.9) [RHS<=1]` | #22962, #23148, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22969 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #23031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #23001, #23003 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #22983, #22999, #23023, #23170, #23176, #23177 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #23014, #23616, #23875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23679 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #23053, #23684 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #23080, #23085 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #23867 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23129 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23192 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23193 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23194 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1]` | #23392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23198 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #23541 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23199 `Ca <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23212, #23321, #23322, #23323, #23536 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #23206, #23214, #23549 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #23211, #23216, #23217, #23218, #23232, #23243, #23246, #23412, #23548 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #23213, #23539 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23219 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #23215, #23318, #23533, #23537 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23221 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.1, Si<=0.9) [RHS<=1]` | #23244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23229, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23256 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #23821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #23540 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23279 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.3, Na<=1.5) [RHS<=1]` | #23271, #23278 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #23304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23319 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #23327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23401, #23409, #23535, #23550 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #23404, #23405, #23411, #23530, #23542 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #23434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23474 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23473, #23475 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23516 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23599, #23672 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23520 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23521 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23531, #23545 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23538 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23594 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #23597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #23596, #23655 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23606 `Ca <- (Ba<=0, ID<=15, K<=0.3, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #23615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23695 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23608, #23613 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23614 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23611, #23656 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23742 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #23629, #23741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #23632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23760 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23633, #23759 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23642 `Ca <- (Al<=0.9, Ba<=0, ID<=15, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23648 `Ca <- (Al<=1.5, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #23675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23654 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #23653, #23657 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23661 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.2, Mg<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23659, #23662, #23665, #23666 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23667 `Ca <- (Al<=0.3, Ba<=0, ID<=13, K<=0.2, Mg<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #23664, #23670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23734 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0, Na<=0.4) [RHS<=1]` | #23736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #23747 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23779 `Ca <- (Al<=0, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #23783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23823 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23841 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #23840, #23844, #23855 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23883 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #23884, #23885, #23886, #23887, #23888, #23889, #23891, #23892, #23895, #23908, #23909, #23910, #23911, #23912, #23913, #23914, #23917, #23918, #23919, #23920, #23921, #23922, #23923, #23924, #23930, #23931, #23934, #23935, #23936, #23937, #23938, #23939, #23943, #23944, #23945, #23947, #23948, #23949, #23950, #23952, #23954, #23955, #23956, #23957, #23960, #23961, #23962, #23963, #23964, #23965, #23966, #23967, #23968, #23974, #23975, #23976, #23978, #23979, #23980, #23981, #23982, #23983, #23984, #23985, #23986, #23987, #23988, #23989, #23990, #23991, #23992, #23993, #23994, #23995, #23996, #23998, #23999, #24000, #24002, #24003, #24005, #24012, #24013, #24014, #24017, #24021, #24022, #24023, #24024, #24030, #24031, #24033, #24034, #24036, #24038, #24042, #24043, #24044, #24045, #24046, #24047, #24048, #24049, #24051, #24052, #24065, #24068, #24078, #24085, #24090, #24092, #24093, #24094, #24095, #24096, #24097, #24099, #24100, #24101, #24102, #24105, #24106, #24107, #24108, #24109, #24110, #24111, #24112, #24113, #24114, #24121, #24129, #24132, #24156, #24164, #24166, #24168, #24184, #24187, #24192, #24194, #24196, #24202, #24208, #24211, #24225, #24230, #24234, #24239, #24241, #24245, #24247, #24253, #24256, #24261, #24269, #24270, #24271, #24272, #24273, #24274, #24275, #24281, #24283, #24292, #24295, #24305, #24314, #24320, #24325, #24327, #24330, #24334, #24336, #24338, #24340, #24344, #24349, #24351, #24370, #24372, #24388, #24390, #24401, #24421, #24484, #24487, #24490, #24494 | condizione ridondante × 186; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24104 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #23890, #23893, #23942, #24028 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #23896, #23901, #24075, #24222, #24313, #24492 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24103 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #23900, #24118, #24405, #24413, #24459 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #23973 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23925, #23951, #23953, #23958, #23959, #24004, #24006, #24067, #24098, #24169, #24178, #24248, #24268, #24352, #24353, #24361, #24383, #24464 | condizione ridondante × 18 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23940, #24027, #24039, #24155, #24180, #24290, #24443, #24471, #24473 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #23933 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #23969, #23970, #24134, #24135, #24142, #24157, #24158, #24175, #24176, #24177, #24179, #24198, #24214, #24226 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #24016, #24019, #24029, #24035, #24041, #24057, #24058, #24072, #24080, #24082, #24123, #24143, #24151, #24206, #24207, #24218, #24236, #24277, #24432 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23972 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #23997, #24011, #24018, #24025, #24026, #24050, #24056, #24059, #24060, #24061, #24062, #24071, #24077, #24117, #24205, #24213, #24215, #24276, #24279, #24411, #24445 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #24009 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #24020, #24040, #24053, #24055, #24063, #24076, #24079, #24116, #24124, #24125, #24127, #24128, #24130, #24136, #24137, #24138, #24160, #24161, #24162, #24171, #24183, #24189, #24197, #24200, #24204, #24220, #24223, #24237, #24278, #24287, #24297, #24311, #24316, #24402, #24403, #24407, #24408, #24410, #24423, #24433, #24437, #24438, #24440, #24441, #24496 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24280 `Ca <- (ID<=1, K<=0, Na<=1.4, Si<=0.1) [RHS<=0]` | #24032, #24054, #24066, #24069, #24081, #24087, #24091, #24120, #24122, #24131, #24152, #24163, #24165, #24167, #24182, #24186, #24190, #24193, #24195, #24201, #24203, #24210, #24219, #24229, #24231, #24238, #24240, #24242, #24246, #24249, #24254, #24257, #24265, #24282, #24284, #24293, #24296, #24307, #24319, #24324, #24326, #24328, #24332, #24335, #24337, #24339, #24341, #24348, #24350, #24354, #24355, #24356, #24358, #24359, #24360, #24362, #24364, #24365, #24366, #24369, #24371, #24373, #24374, #24375, #24376, #24378, #24380, #24381, #24382, #24385, #24386, #24387, #24389, #24396, #24420, #24424, #24425, #24426, #24427, #24429, #24439, #24446, #24447, #24448, #24449, #24450, #24453, #24454, #24455, #24456, #24457, #24458, #24466, #24467, #24470, #24472, #24474, #24475, #24476, #24477, #24478, #24479, #24482, #24485, #24488, #24493 | condizione ridondante × 88; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24088, #24115, #24251, #24255, #24258, #24266, #24288, #24294, #24298, #24308, #24363, #24367, #24391, #24393, #24400, #24480, #24481, #24495, #24498, #24499 | condizione ridondante × 20 |
| RHS=Ca, soglia 0 | #24119 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #24159, #24173, #24174 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24217 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24133, #24428 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24434 `Ca <- (ID<=3, K<=0.5, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #24139 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24140 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #24147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24141 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24430 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #24148 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24431 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #24149, #24150, #24404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24209 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #24224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24452 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #24235 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24289 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #24310, #24317 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24322 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #24323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24486 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #24329, #24379 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24343 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24357 `Ca <- (Ba<=0, ID<=4, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24392, #24500 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24510 `Ba <- (Type<=15) [RHS<=3]` | #24502, #24503, #24504, #24505, #24506, #24507, #24508 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24515, #24730, #24899 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24624, #24941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24523, #24529, #24530, #24531, #24533, #24534, #24635, #24678, #24706, #24790, #24843, #24848, #24898, #24931 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24870 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #24524, #24525, #24627, #24740, #24885, #24887, #24958 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891, #24956 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24538 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #24689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24547, #24636, #24680, #24732, #24739, #24857, #24909, #24930, #24933 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24544, #24640, #24641, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24561, #24613, #24692, #24693, #24696, #24833, #24906, #24907 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24550 `Ba <- (Ca<=3, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #24614, #24679, #24834, #24873, #24875, #24876, #24878, #24879, #24881 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24677, #24716, #24767, #24784, #24830, #24880 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24574, #24587, #24595, #24605, #24669, #24688, #24694, #24717, #24775, #24780, #24825, #24865, #24913 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24724, #24942, #24946 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24948 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628, #24652, #24654, #24657, #24783, #24849, #24947 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24559, #24658, #24723, #24815, #24867, #24917 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24565, #24643 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24612, #24662, #24701, #24705, #24746, #24792, #24847, #24861, #24903, #24929, #24935 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24568, #24578, #24590, #24664 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24569, #24608, #24639, #24645, #24647, #24656, #24675, #24703, #24714, #24769, #24773, #24799, #24800, #24801, #24832, #24921, #24945 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24572, #24581, #24661, #24683, #24710, #24791, #24794 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24571, #24580, #24589, #24670, #24793, #24795, #24796 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24819 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.5) [RHS<=2]` | #24573, #24690, #24691, #24712, #24731, #24789, #24837, #24868, #24886, #24897, #24908, #24910, #24911, #24934 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24646, #24702, #24768 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24700, #24715, #24735, #24770, #24772, #24855, #24915 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24583, #24649, #24671, #24742 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24585 `Ba <- (Al<=0.4, K<=0.8, Na<=1.4, Si<=1.5, Type<=3) [RHS<=2]` | #24584, #24615 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24829 `Ba <- (K<=0.9, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=2]` | #24588, #24629, #24630, #24631, #24698, #24711, #24765, #24766, #24776, #24828, #24831, #24836, #24864, #24882, #24959 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24757 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #24591, #24600, #24665, #24668, #24709, #24759, #24854 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24593, #24650, #24666, #24672, #24761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24596, #24597, #24609, #24771, #24777, #24949 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24602, #24728, #24774, #24786 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24610, #24638, #24782, #24798, #24803, #24920 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24616, #24674, #24741, #24748 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24619 `Ba <- (Al<=0.2, Ca<=2, Na<=1, Si<=0.2) [RHS<=2]` | #24743, #24747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753, #24927 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24872 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24644 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24937 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24651, #24863 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24659, #24722, #24821, #24845, #24866, #24895, #24938 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24859 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #24707, #24762 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24713 `Ba <- (Al<=1.3, Ca<=2, ID<=15, Si<=1.5) [RHS<=2]` | #24923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24738, #24749, #24750, #24844 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24884, #24926 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24736 `Ba <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842, #24892 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24785, #24818, #24852 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24812, #24943 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24827, #24874 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24853, #24862 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24890 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25713, #25740, #25802 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24965 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #25151, #25922 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226, #25228, #25232, #25829 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25788 `Ba <- (Ca<=1, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24967, #25125, #25636, #25725 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25016, #25119, #25174, #25179, #25627, #25702 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25471, #25476 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25239, #25483, #25881 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25118 `Ba <- (Al<=0.7, ID<=15, Mg<=0.9, Na<=0.1) [RHS<=1]` | #24972, #25487 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25112, #25115, #25248 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25294, #25716, #25739 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24979 `Ba <- (Al<=0.6, ID<=15, K<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24980, #25157, #25715 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #25275, #25288, #25289, #25314, #25331, #25374, #25375, #25376, #25576, #25606, #25607, #25683, #25734, #25836, #25911 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015, #25628, #25701 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25915 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24986 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #25322, #25577, #25913, #25914 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25018, #25463, #25553, #25588, #25591, #25761, #25763, #25819, #25821 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #24990, #25068, #25244, #25249, #25262, #25291, #25490, #25493, #25544, #25700, #25776 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #24991, #25555, #25806 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25104 `Ba <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #24992, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25543 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #24993, #24994, #25135, #25614, #25692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24996 `Ba <- (Ca<=2, ID<=15, Mg<=1.4, Na<=0.1) [RHS<=1]` | #25069, #25111, #25245, #25264, #25292, #25423, #25479, #25538, #25617, #25694, #25699, #25887 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25076, #25077, #25082, #25085, #25126, #25127, #25516, #25517, #25600, #25603, #25720, #25726, #25728 | condizione ridondante × 15 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25749, #25796, #25797, #25860, #25861, #25862, #25865 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25863 `Ba <- (Al<=0.1, Ca<=1, ID<=15, K<=0.2) [RHS<=1]` | #25004, #25242, #25680 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25529 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25688, #25808 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25616 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #25007, #25008, #25009, #25134, #25422, #25530, #25542, #25565, #25566, #25618, #25678, #25690, #25693, #25697, #25698 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25691 `Ba <- (Al<=0.8, ID<=15, K<=1.3, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25695 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25017 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #25094, #25777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25020 `Ba <- (Al<=0.1, K<=0.3, Na<=1.5, Type<=0) [RHS<=1]` | #25019, #25083, #25820, #25926 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25096 `Ba <- (K<=0.1, Na<=1.4, Type<=0) [RHS<=1]` | #25022, #25024, #25185, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25428 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25301 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25030, #25315, #25357, #25358, #25444, #25675 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25042, #25043, #25320, #25321, #25448, #25635, #25814 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25124, #25462, #25525, #25581, #25661, #25786, #25939, #25940 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25033, #25036, #25057, #25123, #25317, #25318, #25319, #25518, #25519, #25520, #25521, #25522, #25526, #25623, #25731, #25732, #25778, #25779, #25780, #25789, #25790, #25791, #25794, #25848, #25892, #25893, #25894, #25895 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25037, #25178 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25847 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25274, #25282, #25285, #25290, #25466, #25604, #25609, #25927, #25929, #25932, #25943 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25833 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25621 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25578, #25729 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25225, #25300 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25795 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #25050, #25161, #25527, #25897 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25051, #25052, #25075, #25087, #25093, #25166, #25176, #25335, #25523, #25574, #25810, #25898, #25901 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25053, #25056, #25324, #25465, #25573, #25752, #25753, #25754, #25918, #25938 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25054, #25086, #25091, #25092, #25160, #25162, #25354, #25524, #25582, #25587, #25589, #25793 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25575 `Ba <- (Al<=1.3, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25055, #25165, #25177 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25059, #25102, #25103, #25233, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25060, #25629, #25875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25061, #25062, #25063, #25246, #25263, #25475 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25251, #25515, #25839, #25871 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25136, #25424, #25809, #25873 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25152, #25261, #25505, #25531, #25869, #25870 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25287 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25304, #25305, #25306, #25930, #25935, #25936, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25089 `Ba <- (Al<=0.5, K<=0.3, Na<=1.3, Si<=0.1, Type<=4) [RHS<=1]` | #25088, #25418, #25433 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25090, #25172, #25192, #25326, #25464 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25500, #25705 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25234, #25254, #25569, #25877 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25852 `Ba <- (Al<=0.3, ID<=10, Mg<=1, Si<=1.5) [RHS<=1]` | #25100, #25503, #25878 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25469, #25494 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25241, #25484, #25613, #25679 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25110, #25482 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25250, #25491, #25888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25685 `Ba <- (Ca<=2, ID<=10, K<=1.3, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25141, #25155, #25156, #25268, #25501, #25514 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25279 `Ba <- (K<=0.6, Mg<=1.5, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25284, #25302, #25309, #25931, #25933, #25941 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25801 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25167 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #25902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25180 `Ba <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=1.3, Si<=0.1) [RHS<=1]` | #25168, #25903 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25169 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.5, Na<=1.4, Si<=0.1) [RHS<=1]` | #25904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25181 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #25183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25586 `Ba <- (Al<=1.2, K<=1.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25189, #25417 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25193 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #25365, #25419 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25194, #25328, #25445, #25446, #25572, #25631, #25762, #25834, #25845, #25906 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25371, #25373, #25545, #25570, #25883, #25885 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25243, #25247, #25370, #25372 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252, #25800 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25255 `Ba <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #25568, #25804 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25311 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25828 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25276 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #25316, #25325, #25736, #25737, #25912 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25803 `Ba <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25817, #25832 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25625 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25313, #25730, #25818 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25510, #25714, #25854, #25874 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25369, #25858, #25884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #25605, #25735 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25615 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25677 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #25459, #25867 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25502 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25473, #25706 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25474, #25480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25498, #25610, #25924 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25554 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25805 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25812 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25855 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25837 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #25950, #25967, #26114, #26121, #26178, #26254 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #26174 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #25951, #26055, #26058, #26061, #26159 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #25952 `Ba <- (Al<=0.3, ID<=5, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26028, #26029, #26034, #26060, #26102, #26103, #26105, #26158, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26032, #26106, #26231 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25954 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #25974, #26052, #26053, #26074, #26152, #26154, #26207, #26208, #26216, #26228, #26229, #26230 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25962, #25973, #25976, #26014, #26015, #26016, #26090, #26091, #26098, #26123, #26133, #26137, #26150, #26172, #26192, #26211, #26214, #26244, #26245, #26248 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #25961 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #26180 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #25965, #25972, #25979, #25997, #26002, #26019, #26031, #26042, #26043, #26046, #26047, #26048, #26049, #26050, #26069, #26080, #26081, #26128, #26145, #26149, #26176, #26181, #26267, #26271 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #25966, #26004, #26010, #26071, #26117, #26118, #26126, #26130, #26147, #26260, #26269 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26227 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #25995, #25996, #26020, #26021, #26022, #26024, #26035, #26036, #26037, #26038, #26039, #26063, #26064, #26066, #26067, #26108, #26109, #26110, #26111, #26161, #26162, #26163, #26164, #26165, #26166, #26168, #26169, #26170, #26171, #26184, #26185, #26186, #26187, #26188, #26189, #26221, #26222, #26223, #26259, #26261, #26265, #26266 | condizione ridondante × 42 |
| RHS=Ba, soglia 0 | #26023 `Ba <- (Al<=0, ID<=9, K<=1.3, Mg<=0.6, Na<=0.8) [RHS<=0]` | #26065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26030, #26040, #26059, #26099, #26100, #26157 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ba, soglia 0 | #26054 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0]` | #26057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26262 `Ba <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26115 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5) [RHS<=0]` | #26146 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #26249, #26251, #26264 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26278 `Fe <- (RI<=1.5) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26279, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26469, #26470 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26341 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #26284, #26423 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26588 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26441, #26611 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26302 `Fe <- (Al<=0.2, Ba<=0, K<=0.7, Si<=1.5, Type<=2) [RHS<=0]` | #26615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26303, #26309, #26310, #26406, #26419 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26338, #26460, #26513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26496 `Fe <- (ID<=7, K<=0.7, Mg<=1.5) [RHS<=0]` | #26305, #26391, #26461 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26459, #26462, #26551, #26552 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #26331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #26332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #26333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26320 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #26385 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26352 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26329, #26446, #26447, #26558 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26330 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #26589, #26592 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26335 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26473 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26339 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26539 `Fe <- (Ca<=2, Na<=1.1, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26556 `Fe <- (Ca<=1, ID<=9, Si<=1.5, Type<=0) [RHS<=0]` | #26346, #26471 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26557 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #26347, #26348, #26368, #26370, #26518, #26546, #26547, #26555 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26350 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #26580, #26582 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26488 `Fe <- (Al<=0.3, ID<=15, Si<=0.4) [RHS<=0]` | #26351 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26353 `Fe <- (Al<=0.5, Ca<=1, Na<=1.5, Si<=0.4) [RHS<=0]` | #26356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26367 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26617 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #26371 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26499 `Fe <- (ID<=15, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26372, #26455 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26373 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26568 `Fe <- (K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26376, #26505, #26506, #26507, #26572 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26377 `Fe <- (Al<=0.5, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26526 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26560 `Fe <- (Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=0]` | #26386, #26590, #26591 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26387, #26483, #26567 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26388 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Si<=1.5) [RHS<=0]` | #26390, #26416 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26389 `Fe <- (Al<=0.7, K<=0, Mg<=1.2, Si<=1.5) [RHS<=0]` | #26463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26466 `Fe <- (Al<=0.2, Ca<=1, Na<=1.2) [RHS<=0]` | #26414, #26417, #26523, #26561 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26562 `Fe <- (Ca<=2, Si<=0.1, Type<=1) [RHS<=0]` | #26415, #26593 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26421, #26573, #26576, #26577 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26431 `Fe <- (Al<=0.4, ID<=9, Na<=1.2, Si<=0.7) [RHS<=0]` | #26428, #26429 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26485 `Fe <- (Al<=0.3, ID<=7, Si<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26544 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #26432, #26542 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26433, #26511, #26543, #26545 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26520 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26450 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #26448, #26559, #26597 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26451, #26614 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548, #26575 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26553, #26581 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26458, #26579 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26566 `Fe <- (K<=0, Mg<=1.2, Si<=1.5) [RHS<=0]` | #26481, #26571 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26503, #26504, #26569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26487 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #26492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26498, #26516, #26613 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26532 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.5) [RHS<=0]` | #26525, #26530 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26564 `Fe <- (Mg<=0.7, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26603 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #26605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26626 `Type <- (Ba<=15) [RHS<=6]` | #26619, #26621, #26622, #26623, #26624, #26625 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #26633 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #26627, #26629, #26632, #26635, #26638, #26644 | condizione ridondante × 6 |
| RHS=Type, soglia 5 | #26639 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26628, #26630, #26637, #26640, #26642, #26643 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26636 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #26631, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #26647 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #26654, #26659, #26662 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 4 | #26655 `Type <- (K<=0, Na<=0.1, Si<=0) [RHS<=4]` | #26648, #26666 | condizione ridondante × 2 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #26671 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #26667 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26691, #26696, #26700, #26701, #26712, #26713, #26715, #26725, #26727, #26728, #26730, #26732, #26735, #26747, #26752, #26760, #26766, #26769, #26770, #26772 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26709 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #26684, #26685, #26704, #26740, #26757, #26771 | condizione ridondante × 6 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26764 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26780 `Type <- (Al<=1.5, ID<=3, Na<=0.8) [RHS<=1]` | #26774, #26775, #26939, #26961, #26968, #26995, #27075 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26778, #26965, #26972, #26981, #27007, #27072, #27099 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26982 `Type <- (Ba<=1, ID<=8, Na<=0.3) [RHS<=1]` | #26777, #26966, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26964 `Type <- (ID<=2, K<=1.3, Na<=1.4) [RHS<=1]` | #26779, #26980, #27071 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26861, #26904, #27038, #27060, #27082, #27084 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26785, #26864, #27083 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26880, #26881, #26947, #26948, #26949, #27012, #27026 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805, #26894, #27020, #27106 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26793, #26871, #26928, #26987, #27027, #27105 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26827 `Type <- (ID<=15, K<=0.1, Mg<=1.4, Na<=0.8) [RHS<=1]` | #26795, #26796, #26802, #26803, #26826, #26828, #26876, #26877, #26882, #26950, #27011, #27021, #27045 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26885 `Type <- (ID<=1, K<=1.3) [RHS<=1]` | #26797, #27050 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #27088 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26848, #26852, #26875, #26937, #26938, #26951, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27024, #27056, #27076, #27101, #27111 | condizione ridondante × 22 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26800, #27000 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26912 `Type <- (ID<=1, Mg<=1) [RHS<=1]` | #26804, #26850 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26853, #26859, #26924, #27085, #27086 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26808, #26809, #26811, #26825, #26833, #26887, #26927, #27046 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26810 `Type <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26817, #26822, #26831, #26856, #26931 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26940 `Type <- (Ca<=2, ID<=9, Mg<=1.4) [RHS<=1]` | #26812 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27015 `Type <- (Al<=0.8, ID<=15, Mg<=0.5) [RHS<=1]` | #26813, #26919, #26933 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26815, #26932, #26945, #27030 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26930, #26936 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #26818, #26893, #26997, #27003, #27029, #27079, #27087, #27108 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26832, #26837, #26843, #26844, #26855, #26858, #26911, #26920, #26929, #26935, #26954, #27016 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26838, #26943, #26957, #26971, #26983, #27006, #27033 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901, #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26900, #26944, #26975, #27005, #27040, #27081, #27092, #27093, #27102 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26865, #26879, #26896, #26958, #26970, #27031, #27037, #27039, #27043 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27018 `Type <- (Al<=1.5, ID<=3, Mg<=1.5) [RHS<=1]` | #26845, #26921 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26860, #26870, #27017 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26872, #26873, #26889, #26891, #26892, #26988, #26991, #26992, #26993 | condizione ridondante × 9 |
| RHS=Type, soglia 1 | #26914 `Type <- (Fe<=0, ID<=14, K<=0.1, Mg<=1.4) [RHS<=1]` | #26874, #26915, #27019, #27066 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26878 `Type <- (ID<=15, K<=0, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26883, #26922, #26923, #27048 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26963, #27049 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26890, #26989 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26895, #27042, #27063 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897, #26990, #27028, #27103 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26898 `Type <- (Al<=0.8, ID<=3, Si<=1.4) [RHS<=1]` | #26899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27023, #27025, #27067, #27069, #27070 | condizione ridondante × 9 |
| RHS=Type, soglia 1 | #26925 `Type <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1]` | #27064, #27104 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27080 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #26996, #27004 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27316, #27321, #27325, #27346, #27392, #27410, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27119, #27281, #27317, #27320, #27326, #27412, #27415, #27438, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27318, #27413, #27439 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27121 `Type <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #27287 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27434 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #27123 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27157, #27268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27156, #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27280 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #27133, #27141, #27147, #27148, #27269, #27276, #27311, #27391 | condizione ridondante × 8 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160, #27274 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27186, #27187, #27307, #27309, #27387, #27388, #27389 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27336 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #27152, #27253, #27313, #27402, #27423 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27154, #27155, #27176, #27228, #27230, #27254, #27255 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27158 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.5) [RHS<=0]` | #27159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27256 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #27165 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27227 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27428, #27430, #27431 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27420 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27299 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27334, #27429 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27353 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27379, #27380 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27425 `Type <- (Al<=0.8, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #27426, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16492 | `Ca <- (Na<=1.3) [RHS<=9]` | 1129 |
| 16504 | `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | 1025 |

Copertura: Cov(A→B) = 79.58%, Cov(B→A) = 85.19%; il minimo è 79.58%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 12951 regole riduce il termine quadratico di circa **4.5 volte** ((27445/12951)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7343 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_4/soglia_15/rfd_potate_glass_64_4_soglia_15.csv`
