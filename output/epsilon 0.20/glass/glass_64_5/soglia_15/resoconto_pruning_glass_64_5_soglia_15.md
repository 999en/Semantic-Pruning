# Potatura semantica delle RFD — glass_64_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_64_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 18414 |
| RFD rimosse | 9031 |
| Riduzione | 32.9% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 18414 |
| Cluster con più di una RFD | 2731 |
| Cluster da una sola RFD | 15683 |
| RFD con donor set vuoto (non fuse) | 14053 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.22x |

## Lettura del risultato

La riduzione è 32.9% (9031 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2731 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Al, soglia RHS=1.5. Cluster di 9 regole; rappresentante scelta: #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4614 | `Al <- (Ba<=0, Ca<=1, K<=0.6, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | 5 | 413 | 0.7608 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4620 | `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | 4 | 420 | 0.7712 | 0.0000 | **rappresentante** |
| 4623 | `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=1.5]` | 4 | 481 | 0.9840 | 0.1352 | sbilanciata (somma distanze 0.9840 contro 0.7712) |

La regola #4614 ha 5 attributi LHS contro 4 di #4620, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 16 regole; rappresentante scelta: #14816 `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.8) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14394 | `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | 5 | 14 | 1.2659 | 0.0769 | sbilanciata (somma distanze 1.2659 contro 0.5736) |
| 14816 | `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.8) [RHS<=0.6]` | 5 | 12 | 0.5736 | 0.0000 | **rappresentante** |
| 14817 | `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | 5 | 13 | 1.2048 | 0.0769 | sbilanciata (somma distanze 1.2048 contro 0.5736) |
| 14819 | `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | 5 | 15 | 2.8667 | 0.2000 | sbilanciata (somma distanze 2.8667 contro 0.5736) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #14816 ha la somma di distanze minima (0.5736). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #14819 (2.8667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #16 `Na <- (ID<=5, Si<=0.1) [RHS<=1.5]` | #218, #292 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #360 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Type<=0) [RHS<=1.5]` | #19, #37, #64, #69, #84, #86, #90, #118, #119, #126, #187, #190 | condizione ridondante × 12 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #20, #21, #27, #74, #117, #120, #192, #311 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #379, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #24, #28, #108, #110, #196, #197, #211, #377, #382 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #240 `Na <- (Al<=0.1, Ca<=0, Mg<=0.4, Type<=1) [RHS<=1.5]` | #29, #63, #79, #80, #195 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #237 `Na <- (Al<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #32, #38, #239, #321 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #33 `Na <- (Al<=0, Ca<=4, K<=0.4, Mg<=1.3, Type<=0) [RHS<=1.5]` | #380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #36, #88, #94 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #39, #43, #44, #138, #140 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #40 `Na <- (Ca<=2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.5]` | #136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #42, #137, #199 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #244, #273, #274, #284, #285 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #154 `Na <- (Al<=0.3, Ca<=0, ID<=15, Mg<=1.3, Si<=1.1) [RHS<=1.5]` | #47, #156, #171, #181, #262, #263, #271, #275, #279, #288 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #373 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #53 `Na <- (ID<=1, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #105, #352 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #57 `Na <- (Al<=0.3, Ca<=0, Mg<=1, Si<=1, Type<=1) [RHS<=1.5]` | #123 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #208 `Na <- (Al<=0.9, Ca<=0, Mg<=0.4, Si<=0.2) [RHS<=1.5]` | #58, #60, #107, #303 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #232 `Na <- (Ca<=0, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #59, #70, #72, #76, #78, #97, #121, #125, #127, #128, #129, #233 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #65 `Na <- (Al<=0.3, Ca<=0, Mg<=0.8, Si<=0.7, Type<=3) [RHS<=1.5]` | #66, #67 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #71, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #75 `Na <- (Al<=0.7, Ca<=0, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=1.5]` | #130 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #87 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.5]` | #231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #89, #147, #308 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #265, #267, #372 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #242, #243, #291 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #329, #358, #370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #210 `Na <- (Al<=0.7, Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=1.5]` | #106, #307 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #302 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #109, #124 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #132 `Na <- (Al<=0.7, Fe<=0, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #135 `Na <- (Al<=0.3, Ca<=2, ID<=15, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.5]` | #133, #134 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #172, #176, #203, #257, #272 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #269, #270, #277, #278 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #157 `Na <- (Al<=0.4, Ca<=1, ID<=15, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #276 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #177, #204, #245, #247, #249, #250 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259, #286 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200, #248 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #357 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #205, #206, #209 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #212 `Na <- (Al<=0, K<=0, Si<=1.4, Type<=1) [RHS<=1.5]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #221 `Na <- (ID<=3, K<=0, Si<=0.3) [RHS<=1.5]` | #223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #241, #356 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #264 `Na <- (Al<=0.9, Ca<=1, ID<=13, K<=0.7, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #290 `Na <- (Al<=0.4, ID<=8, Si<=0.1) [RHS<=1.5]` | #343 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #304 `Na <- (Al<=0.9, Ca<=0, K<=0.5, Mg<=1.3, Si<=0.6) [RHS<=1.5]` | #305, #309 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #327 `Na <- (Ca<=1, ID<=3, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #371 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553, #610, #661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #651 `Na <- (Al<=0.1, Ca<=0, ID<=13, Mg<=0.7) [RHS<=1.4]` | #387, #388, #389, #390, #394, #395, #401, #419, #420, #423, #435, #438, #478, #482, #484, #489, #491, #497, #500, #501, #580, #609, #616, #620, #652, #659, #677 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #625 `Na <- (Al<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #393, #422, #548, #621, #626, #628, #636, #653, #654 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #627 `Na <- (Al<=0, ID<=9, Mg<=1.4, Si<=1.5) [RHS<=1.4]` | #396, #418, #549, #556, #629, #681, #682, #683 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #483, #541, #551 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #398 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0) [RHS<=1.4]` | #427, #520 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #405, #605, #692 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #409 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.4]` | #407, #410, #476, #477, #488, #495, #496 | sbilanciata × 7 |
| RHS=Na, soglia 1.4 | #447 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0, Si<=1) [RHS<=1.4]` | #408 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #440, #492 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #622 `Na <- (Al<=0.8, Ca<=2, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #415, #561 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #425, #630, #656, #657 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510, #550, #552 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #430 `Na <- (Ca<=2, ID<=11, K<=0, Mg<=0, Type<=0) [RHS<=1.4]` | #443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #544 `Na <- (Al<=0.8, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #494 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #442, #474 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #448 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #446, #449 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #454 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=0.3, Si<=0.2) [RHS<=1.4]` | #461, #542, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #464 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=1, Type<=0) [RHS<=1.4]` | #466, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #468, #600, #601, #665, #666, #694 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #473, #526, #642, #684 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #475, #481 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #680 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696, #703 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #515 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #517, #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #531, #534 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #579 `Na <- (Al<=0.9, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #613 `Na <- (Ca<=2, ID<=11, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.4]` | #562 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #563, #612 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #565 `Na <- (Al<=0.6, Ca<=0, K<=0.3, Si<=0.1) [RHS<=1.4]` | #574, #578, #586 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #573, #670 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #576 `Na <- (Al<=0.5, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634, #635 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #674 `Na <- (Al<=0.1, K<=0, Si<=1, Type<=0) [RHS<=1.4]` | #688, #697 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #732, #797, #996 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #709, #846, #974 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #710, #747 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #727 `Na <- (Al<=0, Ca<=4, Mg<=0, Type<=0) [RHS<=1.3]` | #711, #712, #713, #728, #734, #735, #873, #891, #896, #918, #919, #923, #931, #933, #981, #1034 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #750 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.3]` | #720, #721, #722, #737, #739, #749 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #723 `Na <- (Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #947 `Na <- (Al<=0.8, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #729, #759, #762, #772, #805, #806, #811, #879, #881, #897, #940, #958, #984 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #745 `Na <- (Ca<=1, ID<=7, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.3]` | #736, #832 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #770, #787 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #748, #844 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #761, #1021 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #945 `Na <- (Al<=0.5, Ca<=2, ID<=15, Mg<=0, Si<=0.8) [RHS<=1.3]` | #774, #851 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #827 `Na <- (Al<=0.1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #779, #825, #869 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #793, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1030, #1039 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #795 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #928, #961, #968, #988, #1018 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #803 `Na <- (Al<=0.5, Ca<=0, K<=0.4, Mg<=1.4, Si<=0.7, Type<=1) [RHS<=1.3]` | #804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #807, #816, #877, #878, #887, #893, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #814, #819 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #812, #823 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #815 `Na <- (Al<=0.3, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #817 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #820 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867, #868 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #828, #833 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #830 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #831 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=0.3, Si<=0.6) [RHS<=1.3]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #835, #939, #1004 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #954 `Na <- (Al<=0.8, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #847, #938, #979, #1005 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #980 `Na <- (Ca<=2, ID<=10, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.3]` | #852 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #860 `Na <- (Al<=0, Ca<=3, K<=0, Si<=0.7) [RHS<=1.3]` | #934, #987, #994 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971, #1024 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #886 `Na <- (Al<=0.7, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #892, #894, #900, #908, #910, #965, #997, #998, #1003 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020, #1025 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #921, #950 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #936, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #929 `Na <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.3]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #932 `Na <- (Al<=0.1, K<=0, Mg<=0, Si<=0.9) [RHS<=1.3]` | #1012 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #941 `Na <- (Al<=0.4, Ca<=2, ID<=14, Mg<=0, Si<=1) [RHS<=1.3]` | #942, #943 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #955, #1007, #1027 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #989 `Na <- (Al<=0.1, K<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #1023, #1038 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1032 `Na <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=1.3]` | #1008, #1033 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1042, #1049, #1051, #1056, #1109, #1167, #1206, #1221, #1239, #1242, #1284, #1296, #1297, #1327, #1328 | condizione ridondante × 15 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1299 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1083, #1174, #1214, #1230, #1265 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1046 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1050 `Na <- (Al<=0, Ca<=4, ID<=15, K<=0.3, Mg<=1.3) [RHS<=1.2]` | #1052, #1066, #1067, #1154, #1155, #1189, #1190 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1271 `Na <- (Al<=0, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.2]` | #1053, #1057, #1058, #1068, #1160, #1163, #1274, #1289, #1292, #1342 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1054 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1131 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #1059 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1060 `Na <- (Al<=0.8, Ca<=3, ID<=3, K<=0, Mg<=0) [RHS<=1.2]` | #1071, #1146, #1165 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1061 `Na <- (Al<=0.8, Ca<=2, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #1070, #1149 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1152 `Na <- (Al<=0.8, ID<=15, K<=0, Mg<=0, Si<=0.6) [RHS<=1.2]` | #1062, #1063, #1124, #1126 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1244, #1257, #1344 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1072 `Na <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1147, #1166, #1293 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1073, #1156, #1298 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1312 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1074, #1104, #1157, #1184 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1185 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #1076, #1307 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1180 `Na <- (Ca<=2, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #1077, #1308 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1081 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1132, #1170 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1148 `Na <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1088, #1105, #1118, #1119, #1168, #1330, #1331 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1090, #1130, #1159, #1281, #1285, #1302, #1304 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1091 `Na <- (Al<=0.7, Ca<=2, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.2]` | #1332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1094 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #1093, #1125 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1099, #1182, #1254, #1261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1356 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1278 `Na <- (Ba<=0, K<=0, Mg<=0, Si<=0.1) [RHS<=1.2]` | #1108 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1161, #1171, #1283, #1300, #1305 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1127 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1208, #1235, #1318, #1320, #1338, #1353 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1219, #1267 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1213 `Na <- (Ca<=2, ID<=2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #1173, #1260 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1179 `Na <- (Al<=0, Ca<=3, K<=0, Si<=0.5) [RHS<=1.2]` | #1237, #1238, #1316, #1348 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1187 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.6) [RHS<=1.2]` | #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1317, #1333, #1336, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1205, #1207, #1352 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1212, #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1222 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #1224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1225 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #1248 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1232 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #1262 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322, #1337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1343 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1266 `Na <- (Al<=0.2, ID<=15, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1249 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1270 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=1) [RHS<=1.2]` | #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1347 `Na <- (Al<=0, K<=0.3, Mg<=0.3, Si<=0.6, Type<=1) [RHS<=1.2]` | #1349, #1350, #1351 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #1414 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1357, #1360 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1358 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.1]` | #1423, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1451 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #1361, #1363, #1410, #1421, #1422, #1459 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1362, #1364, #1407, #1443, #1450, #1453, #1454 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1369, #1447 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1377 `Na <- (Al<=0, K<=0, Si<=0.1) [RHS<=1.1]` | #1464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1397, #1426, #1431, #1445, #1478, #1482 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1385 `Na <- (Ca<=1, ID<=8, Si<=0) [RHS<=1.1]` | #1398, #1430, #1465, #1480, #1483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1391 `Na <- (Al<=0.3, Mg<=1.3, Si<=0, Type<=0) [RHS<=1.1]` | #1435, #1474 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1425 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #1428, #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #1446 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1537 `Na <- (Al<=0.6, ID<=14, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1496, #1497, #1501, #1514, #1522, #1531, #1533, #1538 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1494, #1525, #1529, #1530, #1536, #1539, #1542, #1547 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1502 `Na <- (Ca<=2, ID<=5, K<=0, Si<=0.1) [RHS<=1]` | #1495, #1541 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1527, #1528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1556, #1558, #1560, #1564, #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1578, #1579, #1592, #1594, #1608 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1611 `Na <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=0.9]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1621, #1631, #1646, #1651 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1677, #1680 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1703 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1752 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #1717 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1718, #1726, #1744, #1746 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #1750 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #1723, #1736, #1738, #1743 | condizione ridondante × 4 |
| RHS=Na, soglia 0.6 | #1733 `Na <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1784 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #1762, #1764, #1768, #1770, #1775, #1778, #1781, #1793, #1794, #1796 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1766 `Na <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #1769 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #1767 `Na <- (Al<=0.1, ID<=6, K<=1.3, Mg<=0, Si<=0.1) [RHS<=0.5]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1826, #1887, #1890, #1893, #2071 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2124 `Mg <- (Al<=0.1, ID<=13, K<=0, Si<=0.2) [RHS<=1.5]` | #1828, #1874 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #2052, #2127 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1989 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.8, Type<=2) [RHS<=1.5]` | #1831, #1834, #1990 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1965, #1972, #1994, #2030, #2082, #2088, #2095, #2109, #2137 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1833, #1877, #1880, #1883, #1905, #1971, #1988, #2023, #2027, #2028, #2029, #2035, #2054, #2055, #2056, #2059 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1843 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1859, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1857 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1864, #1870, #1889, #1891 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2002 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #1866, #2047, #2119, #2123 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1871, #1881, #1960, #1961, #1969, #1992, #2105, #2106, #2107, #2108, #2115, #2141, #2142, #2144 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #2031, #2079, #2080, #2081, #2089, #2090, #2091, #2092, #2093, #2134 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1900, #1901, #1953, #1955, #1959, #1968, #2000, #2021, #2086, #2087, #2138, #2139, #2146 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #2136 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1916 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #2009, #2012, #2100 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1938 `Mg <- (Ca<=1, ID<=3, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2103 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1940 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1950 `Mg <- (Al<=0.7, Ba<=0, Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1.5]` | #1987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1956 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1954, #1984, #2058 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1962 `Mg <- (Al<=0.1, Na<=0, Si<=1.5, Type<=1) [RHS<=1.5]` | #1996 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1970 `Mg <- (Al<=0.1, Ca<=2, K<=0, Na<=1, Si<=0.1) [RHS<=1.5]` | #2075, #2135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #2014, #2070 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2076 `Mg <- (Al<=0.6, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.5]` | #2114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2101 `Mg <- (Al<=1, Ba<=0, Ca<=1, ID<=4, Si<=0.1) [RHS<=1.5]` | #2116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2140 `Mg <- (Al<=0.1, Ca<=2, Fe<=0, K<=0.4, Na<=0, Si<=0.9) [RHS<=1.5]` | #2143, #2145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2148, #2173, #2218, #2221, #2284 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.4 | #2276 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0) [RHS<=1.4]` | #2150, #2207, #2208, #2263, #2265, #2297 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2154, #2213 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2252, #2280 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2199 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2205 `Mg <- (Al<=1, Ca<=0, K<=0.2, Na<=0.1, Si<=0.6) [RHS<=1.4]` | #2238, #2294 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2215 `Mg <- (Al<=0.3, ID<=2, K<=0) [RHS<=1.4]` | #2222 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2262 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2393, #2481, #2494, #2496, #2534, #2535, #2551, #2552 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2300, #2301, #2302, #2305, #2358, #2409, #2434, #2435, #2436, #2440, #2465, #2513, #2514, #2516, #2538, #2540, #2541, #2568, #2572, #2599, #2626 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2303 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.8, Si<=0.9, Type<=4) [RHS<=1.3]` | #2306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2431, #2562, #2564, #2571, #2573, #2600, #2627 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2308, #2309, #2312, #2406, #2447, #2449, #2453, #2458, #2459, #2472, #2473, #2517, #2518, #2519, #2520, #2547, #2549, #2588 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2333, #2405, #2560, #2561, #2567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507, #2622 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2317 `Mg <- (Al<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2337, #2355, #2359, #2421, #2452, #2475, #2523, #2544 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2325, #2329, #2500 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2326 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2340, #2433 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2335, #2357, #2366, #2411, #2420, #2422, #2439, #2463, #2470, #2478, #2524, #2548, #2566, #2604, #2605 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.3 | #2528 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2338 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2370, #2410, #2437, #2461, #2598 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2354 `Mg <- (Al<=0, Ca<=1, Na<=0.4, Si<=0.5) [RHS<=1.3]` | #2438, #2445, #2462 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2363 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.1) [RHS<=1.3]` | #2423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2426, #2539 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2379 `Mg <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.1, Si<=1.1) [RHS<=1.3]` | #2550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2385 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2485 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2412 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.2) [RHS<=1.3]` | #2464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2424 `Mg <- (Al<=0.1, Na<=0, Si<=0.3, Type<=2) [RHS<=1.3]` | #2448, #2629, #2630 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2428 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.5) [RHS<=1.3]` | #2429, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2623 `Mg <- (Ca<=4, ID<=1, Na<=0.4) [RHS<=1.3]` | #2479, #2487, #2493, #2557 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2533 `Mg <- (K<=0, Na<=0, Si<=0.4, Type<=2) [RHS<=1.3]` | #2501 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2610, #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2536 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2624 `Mg <- (Ca<=4, ID<=2, Na<=0.1) [RHS<=1.3]` | #2616 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2680, #2684, #2685, #2716, #2717, #2741 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2637, #2679, #2692, #2700, #2701, #2702, #2706, #2708, #2713, #2714, #2719, #2740 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2660, #2676, #2687, #2689, #2722, #2729 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.1 | #2759 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #2765, #2791, #2840, #2841 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2763 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2764, #2783, #2786, #2798, #2826, #2827, #2828 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2808 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3091, #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2885 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #2989 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2980, #3015 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2910 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #3054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2918 `Mg <- (Al<=0.2, Ca<=0, Na<=0.8, Si<=0.1) [RHS<=1]` | #2941 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2946 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #2953, #2954, #2958, #2990, #2991, #3005, #3006, #3007, #3033, #3039, #3042, #3043, #3044, #3045, #3047, #3049, #3069, #3070, #3116 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3020 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2977, #2981, #2993, #2995, #3055 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #3017 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3129 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #3125, #3179, #3293, #3393, #3396, #3466 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3139 `Mg <- (Al<=0, Na<=0, Type<=0) [RHS<=0.9]` | #3131, #3294, #3297 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3152 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3385 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3156 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3176, #3469, #3470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3167 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3307 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3173 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3386 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3174 `Mg <- (Al<=0.3, ID<=11, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3221 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228, #3236 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3460 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3342, #3345, #3471 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3409 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3404 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3674, #3680 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3561, #3584, #3679 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3525 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #3526, #3537, #3560, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3737 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #3557, #3742 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3675 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #3566, #3579, #3580, #3716 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3683 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #3605, #3709 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3647 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3656 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3761 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.4) [RHS<=0.7]` | #3869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3803 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3797, #3887, #3888, #3897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3849, #3895 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3872 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #3858 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3906 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.4) [RHS<=0.7]` | #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3974 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4062, #4118, #4126, #4128, #4143, #4192 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4237 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #4063, #4174, #4180, #4193 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4211 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #4067, #4069, #4091, #4113, #4121, #4122, #4125, #4127, #4200, #4203, #4232 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4112, #4123, #4220, #4229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4221 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #4288 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4280, #4289, #4290, #4291, #4305 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #4285 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4299 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4313, #4339 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4340, #4373, #4377, #4378, #4380, #4381, #4382, #4383, #4384, #4385, #4392 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4389 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #4403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4447 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4448, #4473, #4474, #4475, #4481 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4621, #4622, #4650, #4659, #4686, #4710, #4711, #4724, #4740, #4753, #4754, #4756, #4765, #4766, #4790, #4798, #4823, #4825 | condizione ridondante × 20 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4675, #4693, #4739 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4654 `Al <- (Ca<=3, ID<=6, Mg<=0.6) [RHS<=1.5]` | #4598, #4716 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4799 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4599, #4628, #4642, #4661, #4735, #4778 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4603, #4615, #4667, #4713, #4714, #4769 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4680, #4719, #4729, #4732, #4734, #4736, #4741, #4747, #4748, #4813 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4663 `Al <- (Ba<=0, Si<=1, Type<=0) [RHS<=1.5]` | #4610, #4677, #4678, #4694, #4761, #4807 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4613, #4636, #4637 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4623, #4682, #4683, #4720, #4726, #4730, #4814 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4618, #4624, #4626, #4658, #4691, #4695, #4722, #4723, #4752, #4755, #4816, #4819 | condizione ridondante × 12 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4619, #4725, #4794, #4800, #4828 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4738, #4782 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702, #4703, #4705 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634, #4827 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4639, #4641, #4676, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4668 `Al <- (Ca<=3, K<=0.1, Type<=0) [RHS<=1.5]` | #4731, #4749 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4797 `Al <- (Ca<=1, ID<=8, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4697 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4808 `Al <- (Ba<=0, Ca<=0, K<=0.5, Type<=3) [RHS<=1.5]` | #4815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4831 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #4833 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4840 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.3, Type<=4) [RHS<=1.4]` | #4860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4841 `Al <- (Ba<=0, Ca<=1, K<=0.6, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #4941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4843, #4849, #4880, #4881, #4917, #4919, #4946, #4947 | condizione ridondante × 9 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4890, #4895, #4899, #4921, #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4845, #4847, #4859, #4905 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4924 `Al <- (Ba<=1, Na<=0.2, Si<=0.1, Type<=5) [RHS<=1.4]` | #4850, #4864, #4867, #4902, #4931 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4927 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4853, #4877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4871 `Al <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4912 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.8) [RHS<=1.4]` | #4943 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4992, #5053, #5075, #5077 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4963 `Al <- (Ba<=1, Mg<=0.2, Na<=0, Type<=4) [RHS<=1.3]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #5007, #5042 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5013 `Al <- (Ca<=2, K<=0.9, Na<=0, Type<=3) [RHS<=1.3]` | #4967, #4975, #4976, #4977, #4987, #4988, #5045, #5078, #5088, #5092 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5033 `Al <- (Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.3]` | #4978, #4993, #5016, #5031, #5089 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4980, #5015, #5018, #5020 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4983 `Al <- (Ba<=0, K<=0.9, Na<=0, Si<=1.5) [RHS<=1.3]` | #5047, #5055, #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5061 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4990 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=1.3]` | #5065, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5017, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5038 `Al <- (Ca<=2, Na<=0, Si<=0.4, Type<=4) [RHS<=1.3]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5120, #5144 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5107, #5200 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5202 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5110, #5111 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5159 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #5116, #5135, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5247, #5249 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5124 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.2]` | #5125, #5143 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5199, #5217 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5134, #5157, #5190, #5238, #5241 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189, #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5133 `Al <- (Ba<=0, Ca<=3, ID<=15, Na<=0.2) [RHS<=1.2]` | #5191, #5239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5153, #5225, #5229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5154, #5162, #5185 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5192, #5193 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5195, #5209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5161 `Al <- (Ba<=0, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1.2]` | #5233, #5234 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5188 `Al <- (Ba<=0, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5163, #5164, #5203, #5206, #5208, #5237 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5465 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5513 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5254, #5307, #5325, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5354, #5457 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5413, #5454, #5510 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5336 `Al <- (Ba<=0, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5258, #5347, #5423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5485 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.1]` | #5261, #5444 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5283, #5387, #5389, #5405 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5263, #5269, #5272, #5276, #5281, #5282, #5338, #5406, #5428 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5434 `Al <- (ID<=15, K<=0.7, Si<=0.6, Type<=0) [RHS<=1.1]` | #5265, #5319, #5331, #5355, #5370, #5371, #5373, #5407, #5439, #5469, #5470 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5489, #5515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5482, #5483, #5490 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5450 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5288, #5358 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5346, #5377, #5379, #5422, #5462 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5381, #5392, #5486, #5487, #5491, #5493 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5420, #5429 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5426, #5432, #5449, #5499 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5303 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #5375, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5411 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5310, #5509 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5321 `Al <- (Ca<=1, ID<=11, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5326, #5330 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5332, #5334, #5524 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5363, #5419, #5421, #5452, #5453, #5475 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5521 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #5383, #5528 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5386 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.1]` | #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5410, #5442, #5456, #5459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415, #5517 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5502 `Al <- (Mg<=1.5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #5417, #5478, #5481 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5443 `Al <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5514 `Al <- (ID<=10, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5464, #5468 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5530, #5800, #5808, #5842 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5600 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #5531, #5532, #5653, #5685, #5723, #5818, #5841, #5843, #5862 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5534 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5650 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5536, #5683, #5857 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5538, #5656, #5784, #5891, #5893 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5681 `Al <- (Ca<=2, ID<=12, K<=0.7, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5619, #5665, #5673, #5674, #5680, #5682, #5690, #5760, #5797, #5798, #5801, #5825 | sbilanciata × 11; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5546, #5578, #5614, #5620, #5621, #5644, #5736, #5836 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5552, #5593, #5610, #5679, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5781, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5587, #5772 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5628 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5580 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=1]` | #5748, #5749 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5589 `Al <- (Ca<=1, K<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5595, #5693, #5694, #5752, #5762 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5599 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #5675, #5722, #5811, #5861 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5601, #5678, #5726, #5757, #5799, #5824 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5604, #5869 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5651, #5652, #5695, #5731, #5769, #5789, #5790, #5865 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5615 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5826, #5827 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5625 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5627, #5849 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5786 `Al <- (Ba<=0, ID<=15, K<=0.5, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5637, #5640, #5655, #5780 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5647, #5658, #5872 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5657 `Al <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5) [RHS<=1]` | #5662, #5783 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5659 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5666, #5667, #5668, #5670, #5671, #5672, #5735, #5737, #5738, #5739, #5740, #5747, #5775, #5805, #5807, #5838, #5859, #5881 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5696 `Al <- (Ca<=2, ID<=13, K<=0.4, Na<=0.2, Si<=0.7) [RHS<=1]` | #5770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5766 `Al <- (Ba<=0, ID<=13, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5765, #5767 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768, #5788 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5785 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5845 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Si<=0.1) [RHS<=1]` | #5856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #5895, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #6310 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6259 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5900, #5930 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6376 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6363 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6070, #6096, #6300 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6126 `Al <- (ID<=9, Mg<=0.2, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #5906, #6131, #6138 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #5907, #5911, #6241, #6343, #6368 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6268 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #5910, #6142, #6271, #6366, #6381 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6221, #6350 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #5914, #5915, #5987 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6164 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5916, #5989, #6231 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5931, #5990, #6184 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5980 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6267 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5922, #5923, #6113, #6195 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5929 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6232, #6233 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #6168, #6175, #6234 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5999, #6222 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5937 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6060, #6180, #6185, #6224 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6192, #6320 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5946 `Al <- (Ca<=1, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #6100, #6194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5951 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6292, #6294 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6295 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5960, #5994, #6038, #6102, #6263, #6296 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5963 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #5985 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5964 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5986, #6048, #6076, #6112, #6244 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #5967, #6013, #6019, #6020, #6069, #6073, #6171, #6201, #6239, #6242, #6318, #6344 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5971, #6349 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5972, #6016, #6017, #6018, #6122, #6162, #6189, #6217, #6317 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #6335 `Al <- (Ca<=1, ID<=15, Mg<=0, Si<=0.1) [RHS<=0.9]` | #5975 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5983 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5996 `Al <- (ID<=15, K<=0, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #6223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5997 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5998, #6187, #6225 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6374 `Al <- (ID<=2, Na<=0.2, Si<=1.4) [RHS<=0.9]` | #6002, #6261, #6262, #6266, #6269, #6342 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #6010, #6285, #6287, #6354 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6014 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #6015, #6166, #6312, #6313 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6379 `Al <- (ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #6023, #6105, #6206 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #6037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6056, #6057, #6059 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6165 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6068, #6074, #6367, #6369 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6072 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6080, #6170, #6255, #6258 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6081 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.9]` | #6253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6082 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6256, #6260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6083 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6108 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6114 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #6359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6245, #6388 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6137 `Al <- (ID<=9, K<=0.7, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6371 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203, #6208 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6181 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6150, #6182 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6348 `Al <- (Mg<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6163 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6167, #6218, #6372, #6387 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #6236 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6188 `Al <- (Ca<=1, ID<=15, Mg<=0.3, Na<=0.6, Si<=0.1) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230, #6355 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6365, #6375 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6284, #6286 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6301 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6302, #6303 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6393 `Al <- (ID<=15, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #6537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6394 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6536, #6605 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6395, #6538 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6400, #6624, #6647 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6670 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6399, #6402, #6581 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6401, #6403, #6415, #6450, #6473, #6474, #6502, #6503, #6504, #6524, #6549, #6565, #6567, #6616, #6622, #6639, #6657, #6677, #6678, #6701, #6731, #6737, #6742 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6464, #6587, #6611 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6554, #6610, #6615 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6468, #6533 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6534 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6429, #6470, #6644 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6451, #6454, #6561, #6694 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6636, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418, #6643 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6682 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #6424, #6479, #6525, #6543, #6544, #6588, #6630, #6683, #6721, #6728 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6447, #6619, #6709 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6437 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6492, #6511, #6710 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6491, #6566, #6620, #6623, #6698 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6691 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6452 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6453, #6519, #6520, #6521, #6522 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6648 `Al <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6455, #6629 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6572, #6652 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6477, #6585, #6617, #6672, #6693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6688, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6680, #6686, #6690, #6735 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6500, #6556, #6673 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6497, #6515, #6667, #6695, #6697, #6702 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6498 `Al <- (K<=0.4, Mg<=1.5, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6508 `Al <- (K<=0.3, Mg<=1.5, Si<=0, Type<=0) [RHS<=0.8]` | #6621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6535, #6555, #6614 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6539 `Al <- (Ca<=2, ID<=13, K<=0, Mg<=0.1, Na<=0.2) [RHS<=0.8]` | #6660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6541 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6705 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6550 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #6551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6569, #6640 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6580, #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6578 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #6583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6586 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #6707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6736 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6637 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6658, #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6782, #6868, #6916, #7102, #7124 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #6753, #6757, #6983 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7056 `Al <- (ID<=3, K<=1.3, Na<=0) [RHS<=0.7]` | #6756, #6821, #6869, #7009, #7072, #7126, #7136 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769, #6849, #6850, #6987, #7033, #7107 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6773, #7004 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6772, #6775 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6761, #6768, #6770, #6992, #6994 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7023, #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6766 `Al <- (ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #7034, #7036 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6825, #6900, #6913, #6929, #7119 | condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #6898 `Al <- (ID<=7, K<=0, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6777 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6789 `Al <- (Ba<=0, Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6790, #6792, #6873, #7061 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7030 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6791 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6794, #6795, #6814, #6817, #6831, #6872, #6884, #6885, #6945 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6942 `Al <- (Ba<=0, ID<=13, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6888, #6889 | condizione ridondante × 10 |
| RHS=Al, soglia 0.7 | #6833 `Al <- (Ca<=2, ID<=15, Na<=0, Si<=0.7) [RHS<=0.7]` | #6803, #6847, #6851, #6852, #6940, #7011, #7104, #7127 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6810 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6815, #6879, #6970, #6971, #7042 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6968, #7013, #7031, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6921 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6811 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6930 `Al <- (Ba<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6813 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6965, #7018, #7076 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6843, #6928, #6993, #7055, #7080, #7095, #7129, #7138 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7131 `Al <- (Ba<=1, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6835, #7071, #7085 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6838, #7082, #7086, #7090, #7132 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7073, #7083, #7084 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #7077 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6854, #6963 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6880 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6937 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6886, #6941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6892, #6915, #6920, #6980, #6982, #6986, #7075 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6896 `Al <- (ID<=8, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6899 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #7000, #7006 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6912, #7001, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6924 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6979, #7021, #7025 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7027, #7029 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7100 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #7101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7144, #7145, #7153, #7409 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7214 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7154 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7245 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #7160, #7276, #7476 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7248 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7161, #7236 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7208, #7362, #7519 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7210, #7324, #7361, #7465 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7174, #7364 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7209 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #7179, #7220, #7249, #7253, #7256, #7383, #7388, #7473, #7506, #7527, #7550, #7554 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7187, #7356, #7452, #7479, #7481 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7186 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.6]` | #7223, #7244, #7352, #7480, #7555 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7323 `Al <- (ID<=2, K<=1.3, Na<=0) [RHS<=0.6]` | #7190, #7225, #7226, #7247, #7328, #7338, #7353, #7358, #7459, #7486, #7524, #7545, #7557 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7202, #7454, #7462, #7466, #7483, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7193 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #7520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7261 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7224 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #7263, #7270 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7327, #7360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7382, #7406, #7539 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7372 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7240, #7410 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7241, #7292, #7298, #7378, #7379, #7403, #7426, #7434, #7496 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7436 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7257 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7258, #7274, #7297, #7302, #7303, #7330, #7432, #7503, #7509, #7517 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7294, #7431 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7296, #7331, #7430, #7505, #7507 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7301, #7440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7307 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #7373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7309 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #7537 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7369, #7541 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7374 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #7412 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7435 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7668 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7568, #7790 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7670 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.1, Si<=1) [RHS<=0.5]` | #7577, #7683, #7711, #7878, #7882 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7588 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #7596, #7616, #7755, #7810 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7595, #7615, #7641, #7823, #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7716 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #7590, #7597, #7617, #7628, #7642, #7651, #7742, #7754, #7756, #7762, #7811, #7814, #7818, #7820, #7828, #7857, #7859 | condizione ridondante × 17 |
| RHS=Al, soglia 0.5 | #7592 `Al <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7629, #7807, #7860 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7618, #7806, #7812, #7839, #7841 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #7627 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #7648, #7650, #7663, #7741, #7858, #7892 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7645 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.5]` | #7673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7646 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.5]` | #7674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7743 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #7652 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7654 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0.5]` | #7662, #7714, #7744, #7746, #7803 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7708 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #7765, #7779, #7783, #7838, #7887 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7759, #7822 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7747 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7849 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #7770 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7793, #7850, #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7813 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8007, #8035, #8059, #8068 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7929 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #7913, #7932, #7974, #8041, #8043, #8053, #8054 | condizione ridondante × 7 |
| RHS=Al, soglia 0.4 | #7926 `Al <- (ID<=14, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #7946, #7947 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8253 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=1.1, Type<=0) [RHS<=1.5]` | #8264, #8267, #8274, #8276, #8305, #8307, #8559 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8258, #8260, #8500 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8433 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=1) [RHS<=1.5]` | #8259, #8591, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8262, #8298, #8299, #8300, #8303, #8379, #8426, #8428, #8469, #8529, #8553, #8610 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8532, #8561 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8280 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8364 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8282, #8414, #8447, #8452, #8454, #8478, #8479, #8484, #8494 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8283, #8628 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8284 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8602 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=3, Mg<=0) [RHS<=1.5]` | #8285, #8443, #8580 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8286, #8603 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8633 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0) [RHS<=1.5]` | #8288, #8488 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8409, #8635, #8637 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574, #8575, #8577, #8583 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8639 `Si <- (Ca<=1, K<=0, Mg<=0.2, Type<=3) [RHS<=1.5]` | #8295, #8319, #8324, #8327, #8328, #8333, #8337, #8338, #8374, #8375, #8376, #8377, #8424, #8427, #8503, #8518, #8519, #8525, #8527 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8641, #8642 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8297, #8344, #8346, #8387 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8304, #8439, #8451, #8483, #8497, #8600, #8621, #8629, #8631, #8647 | condizione ridondante × 10 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8399, #8464, #8467, #8517, #8555 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8317 `Si <- (Al<=1.3, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #8318, #8513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8614 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8430, #8466 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8323 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0, Na<=1.3) [RHS<=1.5]` | #8389, #8473, #8638 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8509 `Si <- (Ca<=1, K<=0.7, Mg<=0.4, Na<=0.4, Type<=2) [RHS<=1.5]` | #8331, #8508 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8550, #8551 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8345 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8582, #8588 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8356, #8607 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8361, #8398, #8400, #8499, #8505, #8554, #8556 | condizione ridondante × 7 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8370 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.4, Type<=3) [RHS<=1.5]` | #8371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8395, #8396, #8402 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8444, #8601, #8623 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8537, #8573, #8622 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8460 `Si <- (Al<=0.2, Ba<=2, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1.5]` | #8461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8655 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8482, #8653, #8654 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8492 `Si <- (Al<=0.3, ID<=3, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8596 `Si <- (Al<=0, Ba<=0, Ca<=1, Mg<=0.2) [RHS<=1.5]` | #8526 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530, #8531, #8549 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8535 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8538 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #8567, #8568 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8566, #8624, #8626 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8659 `Si <- (Al<=0.5, Ca<=0, Fe<=0, Na<=0.4, Type<=0) [RHS<=1.5]` | #8569 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8649 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8579, #8581 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8668, #8671, #8826 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8710 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.4]` | #8675, #8709, #8736 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8684, #8685, #8815, #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8811, #8895, #8897 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8797 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8688, #8900 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8692, #8715, #8734 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8876 `Si <- (Al<=0, Ca<=1, K<=0, Type<=0) [RHS<=1.4]` | #8694, #8842 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8696 `Si <- (Ba<=0, Ca<=1, K<=0, Mg<=1, Na<=0.6, Type<=3) [RHS<=1.4]` | #8857, #8861 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8698, #8701, #8702, #8728, #8749, #8753, #8770, #8828, #8852, #8853, #8892 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8705, #8713, #8732, #8752 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8836, #8845 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8712, #8727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729, #8789, #8872 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8733 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1, Na<=0.9) [RHS<=1.4]` | #8735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8740, #8837 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8741, #8890 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8744 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=1.5, Na<=0.7, Type<=0) [RHS<=1.4]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8758 `Si <- (Al<=0, Ca<=2, K<=0, Mg<=0.6) [RHS<=1.4]` | #8759, #8760, #8785, #8849 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8868 `Si <- (Al<=0, Mg<=0.3, Na<=1.1, Type<=0) [RHS<=1.4]` | #8765, #8807 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772, #8873 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8877 `Si <- (Al<=0.2, Ba<=2, Ca<=4, ID<=2, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8813, #8901, #8903, #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8870, #8871 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8917 `Si <- (Al<=0, ID<=15, Na<=0.3) [RHS<=1.3]` | #8976, #9269 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9285 `Si <- (Al<=0.4, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #8927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8928 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=0.5, Type<=0) [RHS<=1.3]` | #8949, #8973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8929, #8975, #9027, #9078, #9107, #9134, #9284, #9286 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9108, #9267, #9291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9113 `Si <- (ID<=4, K<=0.5, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9020, #9104, #9105, #9115, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9103, #9116 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8985, #8993, #9186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #8943 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.8, Type<=0) [RHS<=1.3]` | #8950, #9033 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8946 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Type<=0) [RHS<=1.3]` | #9198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #9174, #9190 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8952 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002, #9098 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8956 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #8957, #8958, #8959, #8960, #8962, #8970, #8971, #8972, #8974, #9013, #9060, #9066, #9068, #9112, #9146, #9167, #9302 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967, #9314 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8977, #8983, #8984, #9005, #9240, #9248, #9279, #9280 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #8998 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #8980, #9127, #9177, #9250 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #8994, #9009, #9010, #9031, #9052, #9129, #9187, #9222, #9226 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8996 `Si <- (Al<=0, Ca<=1, K<=0, Mg<=1.1, Na<=0.8) [RHS<=1.3]` | #9007, #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9000 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=1.3]` | #9180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9290 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9015 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.5) [RHS<=1.3]` | #9016, #9298 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9019 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=1.5) [RHS<=1.3]` | #9300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9073 `Si <- (Al<=1.1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9024, #9054, #9184, #9191 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9135 `Si <- (Ca<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=1.3]` | #9025, #9292 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9212 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9172 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9037 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9041, #9043, #9044, #9283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9224, #9304 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9142 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9055, #9059, #9063, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9076 `Si <- (Al<=0.2, K<=0.4, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9193, #9201, #9275 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209, #9313 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9080, #9149, #9188, #9315 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094, #9234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095, #9276 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9277 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.2) [RHS<=1.3]` | #9096, #9236, #9237, #9257 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9097, #9122, #9123, #9133, #9252 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #9114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9120 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9243 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9238, #9239, #9294 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9141, #9272, #9273, #9274 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9235 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9281 `Si <- (Al<=0.3, Ca<=0, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9183 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9192 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9194 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9264 `Si <- (Al<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9197 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9227, #9271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9324 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #9325, #9369, #9370, #9371, #9430, #9472, #9502, #9522, #9538 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9329 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428, #9629 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9700 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9728 `Si <- (Al<=0.6, Ca<=0, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9332, #9391, #9537 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9506 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9334, #9456, #9503, #9509, #9514, #9553, #9561, #9694, #9696, #9747 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9458, #9548 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9641 `Si <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9336, #9409, #9515 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9403 `Si <- (Al<=1.1, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9337, #9512 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9513 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9410, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9635 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9365, #9385, #9650, #9651, #9652, #9719 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9342 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.2]` | #9348, #9427 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9429 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9533, #9552, #9560, #9562, #9563, #9581, #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9352, #9397, #9400, #9493, #9510 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9363, #9586 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9387, #9682, #9725 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383, #9598 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9364 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470, #9542 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9593 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=1) [RHS<=1.2]` | #9373, #9680 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9374, #9375 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9382 `Si <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9684 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9600 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.2]` | #9390, #9601 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9478 `Si <- (Al<=0, K<=0, Mg<=0.2, Na<=0.8) [RHS<=1.2]` | #9394, #9615 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9580 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9527, #9660 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9408, #9741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9406 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.1) [RHS<=1.2]` | #9740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9738 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #9407, #9491, #9742, #9744, #9745 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9412, #9467, #9468, #9607 | sbilanciata × 4 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9473 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9431, #9432, #9474, #9620 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9443, #9662 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9613, #9737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9454, #9549 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9698 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466, #9476, #9541, #9599 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9490 `Si <- (Al<=0, Ca<=1, ID<=5, Na<=0.7) [RHS<=1.2]` | #9688 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9677 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.1, Na<=1.1) [RHS<=1.2]` | #9495, #9679, #9692 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508, #9557 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9597 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9517, #9604, #9609, #9672, #9674, #9734, #9735, #9768 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9584 `Si <- (Al<=0.2, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9526, #9528, #9583 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9529 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9534 `Si <- (Al<=0.7, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1.2]` | #9673 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9540 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #9596 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9555 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #9638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9556 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #9639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9564, #9756 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565, #9585 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9575 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9608 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9621 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #9627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626, #9706 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9750 `Si <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0, Na<=0.5) [RHS<=1.2]` | #9657, #9707 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #10045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9783, #9785, #9875, #9884, #10037, #10041 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9911, #9954, #9964, #10028, #10081 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #10034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9791, #9882, #9953, #9959, #10009, #10060, #10061 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9792 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0, Type<=1) [RHS<=1.1]` | #10029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9793, #9852, #10012, #10014, #10036, #10040 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9794 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #9940, #10016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9867, #9936 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937, #9979 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869, #9947 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9811, #9885 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9816 `Si <- (Al<=0, Ca<=1, K<=0.3, Na<=0.5, Type<=0) [RHS<=1.1]` | #9881 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9818 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9821, #9988, #9993 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9865, #9949, #10093 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9832, #9907, #9914, #10039 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #10052, #10084, #10085, #10086 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #10046 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #9838, #9839 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9842 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9851, #9872, #9873, #10006, #10062, #10063 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9908 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9854, #9855, #9909, #9913, #10033, #10049 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9856 `Si <- (Al<=0.3, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.1]` | #10003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9859 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #9945 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10090 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #9860, #10087 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9941, #9995, #10021, #10024, #10105 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9868 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.8) [RHS<=1.1]` | #9946, #9952, #9990, #9991, #9994 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #9896, #9966 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9939, #10015 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9874 `Si <- (Al<=0.2, Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880, #9998, #10030 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9894 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9895, #9950, #9965, #10022, #10092 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10057, #10076, #10077, #10103 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9912 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9951, #9957, #9996 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9917 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.7) [RHS<=1.1]` | #9973 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981, #9987 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9982, #10043 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9938 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10023 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9980 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #9948, #10044 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #10002 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9967 `Si <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0, Type<=1) [RHS<=1.1]` | #10008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #10082 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10198 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10194, #10257, #10275, #10403, #10422, #10496 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10404, #10415 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10112, #10243, #10265, #10298, #10337, #10340, #10342, #10416, #10447, #10449 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10119 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10437 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10173, #10292, #10531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165, #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10166, #10177, #10200, #10201, #10281, #10322, #10332 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175, #10190, #10208, #10463, #10464, #10465, #10488 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10134, #10147, #10179, #10254, #10392, #10409, #10440, #10564 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10185, #10191, #10196, #10253, #10271, #10272, #10273, #10274, #10333, #10374, #10385, #10386, #10397, #10402, #10407, #10408, #10431, #10491, #10492, #10495, #10555, #10558 | condizione ridondante × 22 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10138, #10168, #10268, #10350, #10369, #10406, #10456 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10364 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #10140, #10267, #10455 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10142, #10143, #10144, #10180, #10270, #10454 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #10145 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #10269, #10519 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10158 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10155, #10170, #10383, #10563 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10186 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10354, #10516 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10553 `Si <- (Al<=0, K<=0, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10189, #10401 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10234, #10293, #10327, #10329 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10565 `Si <- (Al<=0.1, Ca<=1, ID<=1, Na<=0.7) [RHS<=1]` | #10205, #10209, #10210, #10348, #10358, #10370, #10375, #10380 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Si, soglia 1 | #10206 `Si <- (Al<=0, Ba<=0, ID<=7, Mg<=0.2, Na<=1.1) [RHS<=1]` | #10330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10484 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10365 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #10213, #10335 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10372 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.7) [RHS<=1]` | #10245, #10246, #10247, #10324, #10326, #10328, #10396 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #10249 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #10305, #10467, #10468, #10469 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10260 `Si <- (Ca<=0, Mg<=0.1, Na<=0.3, Type<=1) [RHS<=1]` | #10255, #10299, #10316, #10338, #10470, #10501, #10506 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10276 `Si <- (Al<=1.1, Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1]` | #10290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10278 `Si <- (Al<=0, Ca<=1, ID<=15, K<=0.3, Na<=0.6) [RHS<=1]` | #10544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10541 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10381 `Si <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.7) [RHS<=1]` | #10382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10387 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10388, #10457, #10545, #10546, #10560 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10410 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10418 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.5, Type<=1) [RHS<=1]` | #10423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10604 `Si <- (ID<=2, K<=1.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10593, #10605, #10762, #10769, #10874 | sbilanciata × 6 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602, #10607, #10620, #10659, #10698, #10728, #10767, #10780, #10820 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10683 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10595, #10599, #10606, #10741, #10752, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10611, #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10597 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10610, #10763 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10608 `Si <- (ID<=3, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10621, #10694, #10732 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10609 `Si <- (ID<=1, K<=0.3, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #10774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10617, #10626, #10666, #10687, #10689, #10725, #10740, #10778, #10785, #10821 | condizione ridondante × 10 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10718 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.7) [RHS<=0.9]` | #10638, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10675 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #10652, #10719 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10772 `Si <- (Al<=0, ID<=5, Mg<=0.2, Na<=0.8) [RHS<=0.9]` | #10660, #10729 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661, #10723 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10768 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10662, #10714 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10830 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10671, #10781 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10679 `Si <- (Al<=0, Ca<=1, ID<=4, K<=0.3, Na<=0.7) [RHS<=0.9]` | #10685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10693 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0, Na<=0.3) [RHS<=0.9]` | #10720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10867 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10711, #10757, #10782, #10794, #10796, #10812 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10717 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #10735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10721 `Si <- (Al<=0, ID<=8, K<=0.4, Mg<=0.6, Na<=0.5) [RHS<=0.9]` | #10738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10722, #10776 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10747 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #10748, #10801 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10754 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #10791 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10755 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #10792 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10764, #10872 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10775 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=1.1) [RHS<=0.9]` | #10873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10837 `Si <- (Al<=0.3, Ba<=0, Ca<=1, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #10838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10887, #10903, #10904, #10914, #10972, #11067, #11105 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #10947 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10905, #10912, #10915, #10921, #11080, #11202 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10917 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10993 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #10925, #11027, #11088 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11209 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #10944 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11085 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #10945, #10952, #10953, #10956, #10970, #11056, #11060, #11061, #11062, #11107, #11108, #11109, #11110, #11112, #11114, #11118, #11119, #11120, #11121, #11126, #11128, #11129, #11130, #11132, #11138, #11158, #11159, #11160, #11162, #11171, #11173, #11180 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10946 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10948, #10949, #11013, #11059, #11099, #11164 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11031 `Si <- (Al<=0.1, ID<=4, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #10950, #10989, #11024 | sbilanciata × 3 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11123, #11168 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10954 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #11065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #11016, #11216 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11087 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.6) [RHS<=0.8]` | #10979, #10986, #10987, #11208, #11210, #11213 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10980 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #11000, #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #11025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10997 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #10998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11165 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11017, #11028, #11070, #11072 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11075 `Si <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=0.8]` | #11018, #11020, #11026, #11032, #11079, #11082, #11083, #11084 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #11074 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #11019, #11076 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11022, #11030, #11081, #11211 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11221 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11058 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11157 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11063 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11201, #11206 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11124 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11225 `Si <- (Al<=0.1, ID<=15, Na<=0) [RHS<=0.7]` | #11248, #11250, #11275, #11289, #11304, #11305, #11309, #11311, #11317 | condizione ridondante × 9 |
| RHS=Si, soglia 0.7 | #11226 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11228, #11233, #11236, #11237, #11238, #11239, #11240, #11241, #11242, #11243, #11245, #11249, #11258, #11259, #11262, #11266, #11267, #11273, #11274, #11276, #11279, #11280, #11285, #11286, #11288, #11290, #11297, #11299, #11312, #11313, #11314, #11315, #11316 | condizione ridondante × 33 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11302 `Si <- (Al<=0, ID<=1, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #11307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11325, #11330, #11331, #11337, #11352, #11360, #11364, #11370, #11371, #11373, #11384, #11395 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11333, #11335, #11340, #11343, #11345, #11346, #11347, #11350, #11354, #11355, #11356, #11363, #11365, #11367, #11376, #11387, #11388, #11390, #11392, #11393, #11396, #11398, #11402, #11407, #11409, #11410 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11427 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0) [RHS<=0.5]` | #11415, #11429, #11445, #11460, #11461, #11469, #11470, #11481, #11488, #11492, #11493, #11495 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #11441 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #11423, #11425, #11426, #11435, #11437, #11442, #11450, #11453, #11455, #11456, #11457, #11463, #11464, #11467, #11471, #11472, #11474, #11475, #11482, #11483, #11497, #11507, #11509 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11473 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.5]` | #11479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11655 `K <- (Al<=1.5, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11609, #11621, #11677 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11658 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11648 `K <- (Al<=1.3, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.5]` | #11612, #11647 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11627, #11662, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664, #11667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11626 `K <- (Al<=0.6, Na<=0, Type<=4) [RHS<=1.5]` | #11668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11629 `K <- (Al<=0.8, Ba<=0, Na<=0.1, Type<=5) [RHS<=1.5]` | #11642 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11635 `K <- (Al<=0.8, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11631, #11633, #11644 | sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11646, #11673 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11656 `K <- (Al<=0.2, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11676 `K <- (Ca<=2, Na<=0.3, Type<=1) [RHS<=1.5]` | #11660 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11693 `K <- (Al<=0.6, ID<=7, Na<=0.1) [RHS<=1.4]` | #11737, #11782, #12175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11717, #11794, #11870, #11961, #11972, #11980, #11993, #12171, #12177, #12187 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #11900 `K <- (Al<=1, ID<=1) [RHS<=1.4]` | #11695, #11711, #11841, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11696, #12185 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11750, #11752, #11772, #11773, #11774, #11830, #11834, #11954, #12010, #12044, #12045, #12046, #12053, #12115, #12116 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12068 `K <- (Al<=0.6, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=1.4]` | #11700, #11701 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11702, #11760, #12029, #12048, #12067, #12117, #12119 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703, #11730, #11942 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11704 `K <- (Al<=0.5, Ca<=3, Mg<=1.3, Na<=0.5, Type<=5) [RHS<=1.4]` | #12169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12062 `K <- (Al<=0.2, Mg<=0.7, Na<=1, Type<=4) [RHS<=1.4]` | #11705 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11866 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11926, #12014 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11715 `K <- (Ca<=2, ID<=15, Mg<=1.4, Na<=1.5) [RHS<=1.4]` | #11775, #12005 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11865 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #12110 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12076 `K <- (Al<=0.7, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753, #12057, #12063, #12064, #12075, #12078, #12080 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867, #11938 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889, #12009 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12059 `K <- (Al<=1.1, Mg<=0.7, Na<=0.3, Type<=3) [RHS<=1.4]` | #11728, #11948, #12113, #12165 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11731, #11786, #11881, #11960, #12073, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 10 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11732, #11826, #12090 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12141 `K <- (Ca<=2, Na<=0.7, Si<=1) [RHS<=1.4]` | #11733, #11887, #12089 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11780, #11807, #11906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11904 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11739, #11742, #11815, #11816, #11824 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11743 `K <- (Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #12149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11744 `K <- (Ca<=8, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11745 `K <- (Ca<=2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=1.4]` | #11749, #12054, #12072 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11746 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11747, #12150 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12098, #12104, #12155 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11985 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12088 `K <- (Ba<=1, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11756, #11758, #11919 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11895, #12071, #12136 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11766, #12050, #12082, #12152 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #11855, #11940, #12159 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12151 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12024 `K <- (Ca<=3, Na<=0.1, Si<=1, Type<=3) [RHS<=1.4]` | #11771, #12121 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11840 `K <- (Ca<=2, ID<=11, Na<=0.9, Si<=1.5) [RHS<=1.4]` | #11776, #11828, #11843, #12033, #12034, #12035 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11777 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.2, Type<=0) [RHS<=1.4]` | #11929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11778, #11806, #11851, #11890, #11903, #11930, #11931 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11779, #11805, #11848, #11868, #11932 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11810, #11911, #12124, #12126 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11934 `K <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11783, #11784, #11788, #11902, #11933, #11935, #11962 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #12181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11879, #11912, #11978, #11992, #12036, #12083, #12170 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11791 `K <- (Al<=0.9, ID<=15, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11869, #11871, #12000, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #12129, #12130 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11880 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11801 `K <- (Al<=0.3, ID<=4, Type<=0) [RHS<=1.4]` | #11873, #12001 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11814, #11896, #12167 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11821 `K <- (Al<=0.4, Ca<=2, Na<=1.2, Si<=0.8) [RHS<=1.4]` | #11819, #11886 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11941 `K <- (Al<=0.4, Ca<=1, Na<=1.4, Type<=3) [RHS<=1.4]` | #11822, #12079 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11823, #12031 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11845 `K <- (Ca<=2, ID<=13, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11846, #11907, #11997, #12008 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11832, #11833, #11885 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #11835, #12106, #12154, #12161 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11959, #11998, #12032 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #12087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847, #12030 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11893, #11974, #11976, #12077 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11882, #12183 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11884, #11991 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11916 `K <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12051, #12052 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #11892 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11909 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=1.4) [RHS<=1.4]` | #12133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11918 `K <- (Na<=0, Si<=1.5, Type<=3) [RHS<=1.4]` | #11925, #11950, #11957, #11964, #11968, #12013, #12056, #12070, #12100 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #12158 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #12069 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11936 `K <- (Al<=0.6, Ba<=1, Ca<=2, ID<=10, Type<=0) [RHS<=1.4]` | #11937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11944 `K <- (Al<=0.1, Ca<=2, Na<=1, Type<=3) [RHS<=1.4]` | #11951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11953 `K <- (Al<=0.8, Ca<=1, Na<=0.7, Type<=3) [RHS<=1.4]` | #11946, #11947, #11949 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11958 `K <- (Al<=0.8, Ca<=1, Na<=0.1) [RHS<=1.4]` | #12166 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #12049, #12114 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #12132 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #12125 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12006 `K <- (Al<=1.4, Ba<=1, Ca<=2, ID<=12, Si<=1.4) [RHS<=1.4]` | #12007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12022 `K <- (Al<=1.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=1.4]` | #12019, #12135 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12028 `K <- (Ca<=2, Na<=0.9, Si<=1.1, Type<=2) [RHS<=1.4]` | #12023, #12027 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12025 `K <- (Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1.4]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12058 `K <- (Al<=0.5, Mg<=1.3, Na<=0.2, Type<=5) [RHS<=1.4]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12066 `K <- (Al<=1.1, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=1.4]` | #12122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12163 `K <- (Al<=0.4, Mg<=0.7, Na<=0.5, Si<=1.5) [RHS<=1.4]` | #12093, #12094 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12105 `K <- (Al<=0.5, Ca<=6, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12196 `K <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12197, #12204 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12260, #12263, #12277 | condizione ridondante × 5 |
| RHS=K, soglia 1.2 | #12209 `K <- (Al<=0.8, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12235, #12245 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12248 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12244 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12234, #12265 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12223, #12261, #12266, #12267 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12225 `K <- (Al<=1.1, Ba<=0, ID<=3, Mg<=1.5) [RHS<=1.2]` | #12239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12230, #12231 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #12274 `K <- (Al<=0.8, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=1.2]` | #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12385 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=4) [RHS<=1.1]` | #12281 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12392 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12292, #12310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12328, #12378, #12426, #12437 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12291 `K <- (Ca<=2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320, #12418 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12295, #12296, #12323, #12324, #12348, #12440 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12301 `K <- (Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.4, Type<=1) [RHS<=1.1]` | #12300, #12305, #12306, #12307, #12374, #12393, #12410 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12302 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1.4, Type<=2) [RHS<=1.1]` | #12309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12303, #12338, #12391, #12394, #12397 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12311, #12312, #12329, #12384 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12363 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12441 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12317 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12326, #12421, #12447, #12452 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12330 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12331, #12334, #12335, #12358, #12361, #12369, #12395 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12433 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #12336 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12337 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=4) [RHS<=1.1]` | #12377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12342 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12344, #12407, #12409 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12345, #12382 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12375 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Na<=0.9) [RHS<=1.1]` | #12415 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12398 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6, Type<=5) [RHS<=1.1]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12445 `K <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #12442, #12444 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12519, #12522, #12560, #12609, #12639, #12689, #12698, #12699 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12471, #12474, #12485, #12513, #12516, #12563, #12614, #12615, #12616 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12508, #12535, #12599, #12605, #12683 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12459, #12460, #12465, #12507, #12526, #12586, #12623, #12624 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12461, #12500, #12632 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12715 `K <- (Ba<=0, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12714 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12518 `K <- (Ba<=1, Ca<=1, ID<=15, Si<=1.4) [RHS<=1]` | #12466, #12523, #12641, #12643, #12701 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12612, #12657 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12475 `K <- (Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=1]` | #12505, #12664, #12665, #12713 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12671 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=4) [RHS<=1]` | #12476, #12484, #12537, #12553, #12555, #12673, #12675 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12490, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12669, #12670, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 18 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12486, #12607 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12528 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12703, #12704 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12501 `K <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1]` | #12493, #12545, #12587, #12588, #12593, #12597, #12598, #12600, #12606, #12619, #12620, #12625, #12633, #12635, #12651, #12653, #12654, #12684 | sbilanciata × 12; condizione ridondante × 6 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12524, #12562, #12678, #12679, #12681 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12529 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12690 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.4) [RHS<=1]` | #12536, #12662 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12538 `K <- (Al<=1.4, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #12688 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12539 `K <- (Al<=1.4, Ba<=0, Ca<=1, Na<=1.5, Si<=1.2) [RHS<=1]` | #12540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12547, #12652, #12655 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12695 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12551 `K <- (Al<=0.6, Ca<=1, Na<=0.8, Si<=1.5, Type<=4) [RHS<=1]` | #12552, #12554 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12697 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12565 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12618 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12559, #12577, #12578, #12608, #12676 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12707 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #12561, #12700, #12710 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12696 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12621 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12592 `K <- (Al<=1.5, Ba<=0, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=1]` | #12603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12706 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=13) [RHS<=1]` | #12640, #12646, #12650, #12682 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12642 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=11, Na<=1) [RHS<=1]` | #12644, #12677, #12680 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12647, #12648, #12649 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12668 `K <- (Al<=0.3, Ca<=1, Si<=1.5, Type<=4) [RHS<=1]` | #12691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12712 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12970 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12948 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #12727, #12743, #12835, #12837, #12903, #12952, #12990, #13001 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12748, #12749, #12750, #12751, #12752, #12755, #12810, #12834, #12843, #12844, #12845, #12904, #12905, #12908, #12945, #12946, #12950, #12995, #13002 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12899 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #12729, #12933 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12881 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=1) [RHS<=0.9]` | #12731, #12871, #12879, #12916, #12974 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12778, #12867, #12872, #12873, #12918, #12919 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12814 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734, #12806, #12876, #12896 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12737 `K <- (Al<=0.4, Ba<=0, ID<=14, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12741, #12889, #12925, #12926, #12971 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12941 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12794 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12742 `K <- (Al<=1.5, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #13006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12885 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12782, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12985, #12986, #13000 | condizione ridondante × 14 |
| RHS=K, soglia 0.9 | #12757 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12803, #12807, #12808, #12836, #12838, #12839, #12841, #12849, #12944, #12947, #12955, #12958, #12961, #12977, #12982, #12992, #12996 | sbilanciata × 10; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12759 `K <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=0.9]` | #12801, #12804, #12813, #12993, #13015, #13016 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12988 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.9, Type<=2) [RHS<=0.9]` | #12760, #12762, #12772, #12802, #12809, #12991, #13014 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12989, #13012, #13013 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12869 `K <- (Al<=1.2, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.9]` | #12764, #12779 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12886 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=1, Type<=0) [RHS<=0.9]` | #12765, #12773, #12775 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #13009 `K <- (Ba<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #12766, #12774, #12942, #13005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12938 `K <- (Ca<=0, Na<=0.8, Type<=3) [RHS<=0.9]` | #12770, #12771, #12911, #12939, #12954, #13004, #13018 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12998 `K <- (Ca<=1, ID<=14, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12776, #12826, #12887, #12888, #12963, #12968 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12780 `K <- (Al<=0.4, Ba<=0, Ca<=1, Mg<=1.5, Si<=1) [RHS<=0.9]` | #12800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12909, #13010 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12969 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Si<=1.1) [RHS<=0.9]` | #12792, #12846, #12847, #12924, #12964, #12965 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12797, #12799, #12827, #12829, #13017 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12865, #12866, #12901, #12979 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12816 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.2, Type<=1) [RHS<=0.9]` | #12818, #12931 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12870, #12932 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12819 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #12820, #12821, #12897 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12822, #12935, #12936, #12937 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12830 `K <- (Al<=0.4, Ca<=1, Na<=1.1, Si<=1.3, Type<=4) [RHS<=0.9]` | #12831, #12832 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12962 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12951, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12842, #12994 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12981 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=1) [RHS<=0.9]` | #12848, #12956, #12959, #12980 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12851 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=1.4) [RHS<=0.9]` | #12850, #12890, #12921, #12922 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12868, #12892, #12943 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12917 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12910 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Type<=0) [RHS<=0.9]` | #12884, #12957 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12895 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #12975 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12912 `K <- (Ca<=1, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=0.9]` | #13008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13007, #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13147, #13452, #13453, #13495 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13253, #13259 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13050, #13052, #13086, #13144 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13027 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.3) [RHS<=0.8]` | #13051 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13152 `K <- (Al<=0.8, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13028, #13053, #13085, #13254, #13339, #13423, #13493, #13524, #13525 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13029 `K <- (Ba<=0, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13056, #13066, #13232, #13255, #13256, #13342, #13424, #13494, #13559 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13151, #13257, #13258, #13337, #13425 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13076, #13134, #13211, #13222, #13272 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13300 `K <- (Al<=1.4, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=0.8]` | #13037, #13039, #13042, #13383, #13497, #13499, #13500 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13276 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13070, #13073, #13091, #13128, #13210, #13215, #13299, #13313, #13363 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13355, #13469 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13216, #13275, #13312, #13367, #13370, #13458 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13192 `K <- (Al<=1.1, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.8]` | #13045, #13186, #13212, #13371 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13150 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.8]` | #13046, #13336, #13450, #13451 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13047, #13064, #13065, #13289, #13335 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13054, #13135, #13136, #13137, #13194, #13195, #13348 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13228, #13346, #13527 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13062, #13063, #13182 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13365, #13465 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13422, #13509, #13510, #13537 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13305, #13321, #13353, #13354, #13362, #13368, #13369, #13377, #13420, #13503 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13093, #13112, #13161, #13413, #13548, #13574 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13096, #13318, #13568 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13512 `K <- (Ca<=1, Mg<=0.5, Na<=1.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #13099, #13102, #13511, #13563, #13564 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13513, #13514, #13535, #13566, #13569 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13101, #13249, #13567 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13295 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13233, #13235, #13292, #13476, #13507 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13114 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #13116, #13297, #13306, #13417, #13496 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13140 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.4, Type<=0) [RHS<=0.8]` | #13117, #13118, #13141, #13351 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13120 `K <- (Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.4, Type<=1) [RHS<=0.8]` | #13132, #13219, #13221, #13308, #13459, #13462, #13501 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13126 `K <- (Ba<=0, Mg<=0.2, Na<=1.2, Si<=1, Type<=2) [RHS<=0.8]` | #13121, #13208, #13220, #13310, #13347, #13384, #13421, #13460, #13461 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13125 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=1, Type<=0) [RHS<=0.8]` | #13127, #13349 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13131 `K <- (Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3, Type<=2) [RHS<=0.8]` | #13323, #13352 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13142, #13239, #13402, #13411 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13143, #13227, #13345, #13532 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13146 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.5) [RHS<=0.8]` | #13160, #13436, #13483, #13545 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13340 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13247 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #13157, #13164, #13243, #13290, #13437 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13159 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #13179, #13180, #13245, #13251, #13334, #13344, #13427, #13435, #13439, #13487, #13491 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13163, #13285, #13444, #13523, #13582, #13583 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13165, #13326 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13327 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=1.3) [RHS<=0.8]` | #13166 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13236 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13174 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #13408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13269, #13429 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13486 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13244 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Type<=0) [RHS<=0.8]` | #13177, #13178, #13250, #13252, #13338, #13426, #13428, #13438, #13440, #13490, #13492 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13187, #13188, #13190, #13307, #13317 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13196 `K <- (Ba<=0, Ca<=2, Mg<=1.3, Si<=0.1, Type<=3) [RHS<=0.8]` | #13415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13381 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13203, #13322, #13464, #13504 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13204 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=0.8]` | #13209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13309 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1, Si<=1) [RHS<=0.8]` | #13207, #13311, #13350, #13385, #13386, #13457 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13213 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #13214, #13314, #13372 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13217 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #13382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13378, #13380 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13226 `K <- (Ca<=1, ID<=13, Na<=0.9, Type<=0) [RHS<=0.8]` | #13270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13234, #13475 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13484 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Si<=1) [RHS<=0.8]` | #13246, #13485 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13268, #13281, #13283 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13302, #13360, #13366, #13419, #13463 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13277 `K <- (Ba<=1, Mg<=0.1, Na<=1.1, Si<=0) [RHS<=0.8]` | #13474, #13478, #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #13286 `K <- (Al<=0.4, Ca<=1, ID<=13, Si<=1.1) [RHS<=0.8]` | #13550, #13552 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13538, #13539 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13296 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13303, #13304 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13325 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1, Si<=1.3) [RHS<=0.8]` | #13374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13330 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=1.5) [RHS<=0.8]` | #13468 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13375 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13376 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13391, #13515, #13534, #13565 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13482 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13401 `K <- (Al<=1.2, Ba<=0, Na<=0.1, Si<=0.8, Type<=3) [RHS<=0.8]` | #13400, #13406, #13409 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13431 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=1.1) [RHS<=0.8]` | #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13543 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=12) [RHS<=0.8]` | #13432 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13544 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #13434 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13845 `K <- (Al<=0.1, Ca<=0, Na<=0.8, Type<=4) [RHS<=0.7]` | #13584, #14043, #14047, #14068, #14223, #14225 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13585, #13587, #13588, #13684, #13685, #13742, #14076, #14119, #14198 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13586 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #14199 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13683, #13748, #14075, #14090, #14120, #14194, #14250 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #13739, #14004, #14218 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13594 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=4, Si<=1.5) [RHS<=0.7]` | #13740, #14003, #14005, #14221 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13990, #14200 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #13598, #14202 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13599 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=9, Si<=1.5) [RHS<=0.7]` | #14201 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13608 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13703, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #14269 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5, Type<=3) [RHS<=0.7]` | #13611 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #14041, #14139 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13728 `K <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.1, Si<=1.4) [RHS<=0.7]` | #13613, #13618 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13963 `K <- (Al<=0.1, Ba<=0, Mg<=1.3, Na<=1.5) [RHS<=0.7]` | #13614, #13726 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14245 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=1.5, Type<=3) [RHS<=0.7]` | #13615, #13752, #14240 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13729 `K <- (Al<=0.2, Ba<=1, Ca<=1, Na<=0.8, Si<=1.4) [RHS<=0.7]` | #13616 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13730 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.4) [RHS<=0.7]` | #13617, #13771 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #14176 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13676, #14025, #14298 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13674, #13789, #13790, #14189 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13622, #13631, #13787, #13792, #14077, #14229 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13654, #13678, #13785, #13806, #14026, #14249, #14299, #14318 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13627 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #13625, #13632, #13977, #13982, #13983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13895, #13978, #13995, #14080, #14192 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13797 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13630, #13799 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #14260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14303 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #13923, #14258 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #13648, #14121, #14122, #14125, #14319 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13816 `K <- (Ba<=0, ID<=2, Si<=1.4, Type<=0) [RHS<=0.7]` | #13649, #13788, #13953, #13979, #14049, #14123, #14187, #14317 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13650, #13782, #13980, #14098, #14153, #14255 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13651 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13660 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.7]` | #13955, #14102, #14293 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14013 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13884, #13936, #14096, #14271, #14273, #14278 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13665 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=1.3, Si<=0.3, Type<=3) [RHS<=0.7]` | #14144, #14265, #14266 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14040, #14237, #14268 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13791, #13974, #14184 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14259, #14297 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14081, #14082, #14084, #14148, #14193 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14086 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=1.4, Si<=1.4) [RHS<=0.7]` | #13681, #13682, #13968, #14089, #14279, #14281 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747, #13783, #14217 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13881, #13988 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13921 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #13692, #13718, #13898, #14302 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #13693, #14145 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13694 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711, #14094, #14109 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13766 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14289 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #13725 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13727, #13770, #13772, #13939, #14112 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13731, #13875, #14059 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #13733, #14158 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13918 `K <- (Al<=0.4, Ba<=0, Na<=0.2, Si<=0.2) [RHS<=0.7]` | #13734 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13737, #13839, #13886, #13989, #14243, #14270 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13872 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #13746, #13831, #14326 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13749, #13753 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13781 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #13755, #13854, #13945, #13951, #13975, #14126, #14186, #14230 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #14042, #14101, #14294, #14295 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14023 `K <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13769 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13773, #13911 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13774 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13912, #14099 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #13778, #13843, #13867, #13941, #13942, #14030, #14056, #14065, #14116 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13786 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13887, #13949, #14256 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13796, #13888, #14078 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13798 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13801 `K <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13800, #13893, #13984, #13985, #13986 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13809, #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13817 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #13900, #13902, #13903, #14007, #14110, #14124, #14151 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13822 `K <- (Al<=0, Ca<=1, ID<=13, Si<=1.5) [RHS<=0.7]` | #14262 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13833, #13926, #13930, #14009, #14263, #14328 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13879, #13937, #13943, #14286 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13935, #13938, #14291 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13909, #14036, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #14285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #14236 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13993 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #13842, #13914, #13934, #14138 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14185 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.3, Na<=1.1) [RHS<=0.7]` | #13855, #13889, #13950, #13973, #13976, #14079, #14188 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13857, #13859 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13858 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #13862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13913, #13964 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14028, #14287 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13987 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13870, #13928, #13929, #14011 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13876 `K <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13877, #14113 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13901 `K <- (Ba<=0, Ca<=2, ID<=6, Si<=0.8, Type<=0) [RHS<=0.7]` | #14149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14161 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.7]` | #13904, #14035, #14053, #14162, #14170, #14171, #14173, #14211, #14244 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14165 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13905, #13907, #14155, #14177 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14137 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13906, #13908, #14160, #14206 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #14008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13932, #13960, #14019, #14118, #14275 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14022 `K <- (Ca<=1, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13933, #14276 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13954, #13961, #14292 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13966 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #14142, #14314, #14316 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14195 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #13967, #14280 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13997, #14046, #14272 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13981 `K <- (Al<=0.5, Ba<=0, ID<=13, Mg<=1.3, Na<=1.5, Si<=0.4) [RHS<=0.7]` | #14006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14010 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #14264 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #14241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14104 `K <- (Al<=0, Ba<=0, Mg<=1.3) [RHS<=0.7]` | #14282, #14296 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14127 `K <- (Ba<=1, ID<=13, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #14132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14130 `K <- (Ba<=1, ID<=6, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #14133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14181, #14215 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #14167 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14208 `K <- (Al<=0.2, Ba<=0, Ca<=2, Mg<=1.5, Na<=1.1) [RHS<=0.7]` | #14157, #14209, #14210 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14204 `K <- (Ba<=0, Ca<=5, Mg<=0.2, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #14172, #14179, #14207, #14213 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14174 `K <- (Al<=1.5, Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #14203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14180 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.3) [RHS<=0.7]` | #14212, #14214, #14248 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14955, #14956, #15193 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449, #14575, #15372 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14491, #14492, #14493, #14494, #14537, #14547, #14621, #14627, #14631, #14782, #14797, #14901, #14902, #15077, #15154, #15223, #15329, #15330, #15337, #15344, #15345, #15346, #15350, #15358 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14337 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14344, #14374, #14635, #14692, #15034, #15201, #15323, #15342, #15355 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14501, #14625, #14726, #14976, #15343 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14729 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14554, #14796, #14798, #15156 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15209 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9, Type<=0) [RHS<=0.6]` | #14346, #15211 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14515 `K <- (Al<=1, Ca<=1, Mg<=0.1, Si<=1.5, Type<=0) [RHS<=0.6]` | #14347, #14509, #15210 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15048 `K <- (Ca<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=0.6]` | #14348, #14557, #14559, #15055 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #15174 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14351 `K <- (Al<=0.8, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14844, #14854, #14867 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14352 `K <- (Al<=0.2, ID<=8, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14353 `K <- (Al<=0.5, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14481, #14482 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14354 `K <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14356 `K <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14369, #14599, #14647, #14653 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15003 `K <- (Ca<=2, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14836 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14362 `K <- (Al<=0.8, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14831, #15000 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14364 `K <- (Al<=0.5, ID<=12, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14365, #14644, #14651 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14366 `K <- (Al<=0.5, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14414 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14838, #14840 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14371 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5) [RHS<=0.6]` | #14417, #14452, #14455, #14560, #15053, #15145, #15146, #15257 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #15033 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14375 `K <- (Al<=1.4, Ba<=0, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14459, #14466, #14691, #14894, #14931, #15035, #15164, #15199, #15200 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14377 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14465, #14898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #15163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14379 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14385, #14389, #14392, #14463, #14521, #15030, #15108, #15224 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14400, #14402, #14412, #14582, #14585, #14822, #14823, #14827, #15011, #15019, #15169, #15178 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14826, #15175, #15287 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14383, #14710 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14448, #14464, #14478, #14523, #14581, #14594, #15107, #15177 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #14712, #15098, #15252, #15376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14396 `K <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14390, #14411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14839 `K <- (Ba<=0, ID<=13, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14841 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14816 `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #14394, #14404, #14406, #14407, #14409, #14410, #14817, #14819, #15009, #15010, #15012, #15044, #15046, #15047, #15225 | condizione ridondante × 8; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14397 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=1.5) [RHS<=0.6]` | #14398, #14399, #14401, #14814, #14825, #15016, #15017, #15018, #15228 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14818 `K <- (Ba<=0, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #14405, #15045 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15021 `K <- (Al<=1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #14408, #14413 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #14415, #14771 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14416 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.1, Na<=1.2, Si<=1.5) [RHS<=0.6]` | #14579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14717 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15091 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14422, #15386 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14425 `K <- (Ca<=1, ID<=1, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #15244, #15272 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14427 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.5) [RHS<=0.6]` | #14426, #14766, #15232, #15245 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14429 `K <- (Ca<=1, ID<=4, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14638, #14675, #15291 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14473, #14593, #14705, #15025, #15027, #15110, #15368 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15383 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #14436, #14682 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15023 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=1.3, Na<=1.1) [RHS<=0.6]` | #14437, #14918, #15028, #15117 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14439, #14440, #14543, #14566, #14567, #14791, #14795, #15051, #15063, #15064, #15067, #15068, #15069, #15070, #15092, #15140, #15141, #15142, #15288 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14541 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14469, #15008, #15105, #15167 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15367 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #14453 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14454 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=0.6]` | #14456, #14458 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14460, #14842 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14467, #14590 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14468, #15116, #15119, #15126 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14472 `K <- (Al<=0.5, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.6]` | #14812, #15024 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14706, #14846 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14488, #14518, #14520, #14544, #14555, #14563, #14568, #14725, #14732, #14907, #14913, #15052, #15059, #15143, #15144, #15147, #15149, #15150, #15151, #15153, #15233, #15234, #15235, #15236, #15237, #15238, #15239, #15240, #15241, #15264, #15265, #15281, #15283, #15284, #15285, #15289, #15290 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14489, #14519, #15054, #15058, #15103, #15254 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14517, #14607, #15038, #15039, #15101, #15212, #15213, #15310 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14951, #14983, #15307 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15155 `K <- (Ca<=2, Na<=0.1, Si<=0.4, Type<=4) [RHS<=0.6]` | #14500, #14626, #14787 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14503, #14906, #15338 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14505 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.9) [RHS<=0.6]` | #14985 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14508, #14804, #15296, #15297, #15305, #15306 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14510 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15326 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14511, #14755, #15301, #15325 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15303 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=0.6]` | #14512, #14516, #15302 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14514 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #15221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14820, #14821, #14835, #15106, #15109, #15229 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #15082 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #15061, #15062, #15071 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14719 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14538, #15133, #15137, #15183, #15191 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14539, #15134, #15135 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14786, #15216, #15219 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #15316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14550 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #14736, #14943, #14946, #14947, #14948, #14950, #14984, #14986, #15186, #15189 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14556 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14749, #14779, #15215, #15222 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15087 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Si<=1.5, Type<=0) [RHS<=0.6]` | #14558, #15182, #15190 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14574 `K <- (Al<=0.5, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14583, #14849, #14917, #15226, #15269 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14587, #15267 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14991 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #14596, #14598, #14757, #14847, #15295 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14600, #14767, #14769, #14993 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14707 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=4, Si<=1.5) [RHS<=0.6]` | #14601, #14602, #14609, #14703, #15160, #15161, #15378, #15385 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14604, #14606, #14929, #15090 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14939 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14605, #14737, #14738, #14934, #14972, #15040, #15088, #15184, #15187 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14660 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15041 `K <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14623, #15331 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14624, #14695, #14777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15359 `K <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14968, #15204, #15322 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14633 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14701, #15076, #15339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14997, #15292 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657, #14658 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14666, #14764, #14995, #15247 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14667 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #15206, #15248 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14998 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15173 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14996, #15001 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #15176 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15014 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14689, #14828, #15121, #15171 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15166 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #14697 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14700, #14959 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14702 `K <- (Al<=0.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1.5) [RHS<=0.6]` | #15065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14714 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #15136 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14941 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.6]` | #14720, #14949, #15089 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14971 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.6]` | #14735, #15185 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14747 `K <- (Al<=0.6, Ca<=3, Mg<=0.7, Na<=0.2, Si<=0.3, Type<=4) [RHS<=0.6]` | #14745, #15194 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14781 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14746 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14748 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=5) [RHS<=0.6]` | #15195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14753, #15196, #15197 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14754, #14963, #15198, #15315, #15318 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14759 `K <- (Al<=0.5, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14761, #14762, #14763, #14765, #15227, #15275, #15293, #15294 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14778, #15214, #15218 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #15192 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14783 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #15074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14784 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #15324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15298 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14807 `K <- (Al<=0.2, Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #15336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #15308 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #14896, #14944, #15309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #15259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #15020, #15120, #15170 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14885 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #15180 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14892 `K <- (Ba<=0, Mg<=1, Na<=1.1, Si<=0) [RHS<=0.6]` | #14926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14938, #14953, #15037 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #15050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14923 `K <- (Al<=0.3, Ba<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14930 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14927 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14928, #15094 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14933 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14967 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #15319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14970, #15320 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14992 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15057 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #15260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15083 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #15086, #15181 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15102 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #15113 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15300 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #15304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15414, #15415, #15488, #15489, #15520, #15537, #15538, #15647, #15648, #15663 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15654 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15394 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15624 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15396, #15428, #15434, #15495, #15591, #15612 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15630 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #15622 `K <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15398, #15533 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15558, #15588, #15604, #15608, #15634 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15412 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #15407, #15408, #15409, #15411, #15422, #15451, #15467, #15471, #15486, #15511, #15512, #15560, #15576, #15581, #15667, #15669 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15433, #15457, #15611, #15615, #15625 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15429, #15522, #15599 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15464 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #15580, #15605, #15633 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15503 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=8, Na<=0.2) [RHS<=0.5]` | #15526, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15556, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15650 `K <- (Al<=0.1, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #15528, #15600 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15618, #15629, #15653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15656 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15736 `K <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15737, #15768, #15770 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15740 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #15776, #15813, #15833, #15847, #15851, #15854, #15855 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.3 | #16016 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15891, #15900, #15918, #16007 | condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15894, #15899 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15905 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=0, Type<=0) [RHS<=0.3]` | #15924, #15937, #15941 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #16009, #16032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245, #16259, #16272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16209 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #16130, #16133, #16170, #16175, #16176, #16202, #16205, #16224, #16232 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #16484 `Ca <- (Type<=15) [RHS<=11]` | #16479, #16480, #16481, #16482, #16483 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16490 `Ca <- (Type<=4) [RHS<=10]` | #16485, #16486, #16489 | sbilanciata × 3 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16491, #16494, #16496, #16498, #16499, #16503, #16505, #16507 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16530 `Ca <- (Na<=1.5, Type<=2) [RHS<=8]` | #16516, #16520, #16533, #16537, #16538 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16525 `Ca <- (K<=1.5, Na<=1.5) [RHS<=8]` | #16532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16594 `Ca <- (ID<=13, K<=0.5, Na<=0.7) [RHS<=7]` | #16539, #16558 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16544 `Ca <- (Al<=1.5, Mg<=1.5, Na<=1.5) [RHS<=7]` | #16584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16559, #16563, #16575, #16576, #16593, #16596, #16597, #16598, #16618, #16620 | condizione ridondante × 10 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16676 `Ca <- (ID<=4, Na<=1.5) [RHS<=6]` | #16689, #16790 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16695, #16721, #16726, #16732, #16744, #16782 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16756 `Ca <- (Al<=0.1, K<=0.3, Na<=1.1) [RHS<=6]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16817, #16959, #16960, #17115 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17104, #17116 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16821 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16901, #16910, #16911, #16955, #17056, #17092, #17094, #17098, #17143, #17175, #17197, #17198, #17199 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16879 `Ca <- (Al<=0.2, Ba<=2, K<=1.2, Mg<=1.4) [RHS<=5]` | #16839, #16880, #16881, #16882, #17200 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16898, #16997, #17125 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16963 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #16858 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16864, #16996 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16902 `Ca <- (Al<=1.5, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #17121, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16998 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16903, #16947 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16927 `Ca <- (Al<=1.5, ID<=10, Mg<=1.5) [RHS<=5]` | #16958, #17099, #17101, #17103 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #17095, #17145 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16950 `Ca <- (Al<=0.4, ID<=2) [RHS<=5]` | #17062, #17102 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17144 `Ca <- (Al<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17093, #17146 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #17054 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055, #17117 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17120 `Ca <- (K<=0.2, Mg<=1.5, Type<=3) [RHS<=5]` | #17149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17183 `Ca <- (Al<=0.1, Na<=0.1) [RHS<=5]` | #17153 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17201 `Ca <- (Al<=0.1, ID<=11, Na<=0.1) [RHS<=4]` | #17503, #17504, #17507, #17509 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17442 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0) [RHS<=4]` | #17206, #17577 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17548 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17309, #17571, #17656 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17310 `Ca <- (Al<=1.3, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=4]` | #17453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17602 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17341, #17380, #17382, #17553, #17605, #17641, #17642, #17646 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17543 `Ca <- (K<=0.9, Mg<=1.5, Na<=1, Type<=2) [RHS<=4]` | #17342, #17510, #17544, #17545, #17555, #17598, #17601 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17379, #17385, #17546 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386, #17574 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17603, #17644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17550 `Ca <- (K<=1.3, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #17551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17570 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #17573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17675 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #17676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #17996 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18339, #18773 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #18213, #18316, #18336, #18938, #18939, #18948, #19042 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18269, #18353, #18730, #18943 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #18216, #18276, #18742, #18780 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17699 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #18210, #18793 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17701, #18209, #18790 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #18349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17712 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #17713, #18649, #18650, #18859, #18860, #18861, #18862, #18863, #18864 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18851 `Ca <- (ID<=15, K<=0, Na<=0.1) [RHS<=3]` | #17759, #17763, #18273, #18279, #18332, #18343, #18497, #18628, #18733, #18741, #18747 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #17978, #18630, #18632, #18644, #18854, #19069, #19070 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17963, #18490 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17965 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #18581, #18646 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17969, #17973, #18498, #18584 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #18500 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17974, #18511, #18703 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17992 `Ca <- (Al<=0.8, ID<=14, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17975, #17980, #17981, #17984, #17986, #17990, #18495, #18503, #18506, #18588, #18591, #18696, #18700, #18705, #18706, #18708, #18711, #18713, #18762 | condizione ridondante × 10; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17983, #18586, #18587, #18709 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17982 `Ca <- (Al<=1.4, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=3]` | #18710 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18491, #18502, #18589, #18701, #18702, #18704 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17988 `Ca <- (Al<=1.2, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=3]` | #17989, #18509, #18590, #18717 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18456, #18866 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18932, #18954, #18955 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18207 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=1, Type<=3) [RHS<=3]` | #18190, #18200, #18201, #18792, #19046, #19064 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18191, #18199, #18204, #18206, #18354, #18765, #18771, #18772, #18799, #18800, #18958, #18963, #18965, #18967, #18968, #19045, #19048, #19051, #19062 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18192 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #18194, #18961 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18652, #18784, #18959, #18960 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18195 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #18798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18196, #18768 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18198 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18197, #18212, #18217, #18791, #18795 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18732 `Ca <- (K<=1.5, Mg<=0, Na<=1.3, Type<=0) [RHS<=3]` | #18202, #19049 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18203, #18964, #18966, #19047, #19050 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18205, #18317, #19043 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18211 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18214, #19063 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18215 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #19044, #19065 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18351 `Ca <- (Al<=1, K<=0.1, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18275, #18352, #18744 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18340 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18277, #18745, #18781 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18278, #18342 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #18779, #19041 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18947 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.9, Type<=4) [RHS<=3]` | #18318, #18949 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18321 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18326, #19055, #19056, #19057 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18329 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.3, Na<=1.5) [RHS<=3]` | #19137 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18331 `Ca <- (Al<=0.3, K<=1.1, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18774 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18345, #18748, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18935 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18801, #19066 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18492 `Ca <- (ID<=13, K<=0.9, Mg<=1, Na<=1.3) [RHS<=3]` | #18493, #18496, #18504, #18585, #18592, #18707, #18712, #18715, #18716, #18718, #18760, #18763, #18764 | condizione ridondante × 10; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18494, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18510 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.7) [RHS<=3]` | #18512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #19067, #19068 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18643 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=1.4) [RHS<=3]` | #18645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18734 `Ca <- (K<=1.5, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=3]` | #18940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18751, #18769, #18788, #18789 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18767 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.7, Type<=2) [RHS<=3]` | #18770, #18962 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18941 `Ca <- (Al<=1.2, Mg<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #18786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #19184, #20330, #21348, #21444 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #21131 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19187, #20345, #20507, #21316, #21321, #21324, #21325 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19190, #19645, #19649, #20642 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #20349, #21141, #21142, #21143 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #20341, #20352, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19207 `Ca <- (ID<=11, K<=1.3, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19215, #19216, #20780, #20913, #21165 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #20369, #20838, #20885, #20886, #20888, #20890, #20892, #21018, #21021, #21461, #21462, #21463, #21467, #21470 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #19214, #19221, #21126 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19617, #19623, #20547, #20633, #20634, #20814, #20879, #20912, #20993, #21073 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #20640, #20652, #20811, #21006, #21027, #21032, #21078, #21168 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19226, #19227, #21160, #21161 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21024 `Ca <- (Al<=1.3, ID<=15, K<=0.4, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19219, #21090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19224, #21023, #21079 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19222, #19638, #20643, #20650, #20807, #20815, #21002, #21028, #21034, #21167 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19228 `Ca <- (ID<=15, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #21082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19618 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #19619, #19621, #20326, #20333, #20346, #20527, #20631, #20782, #20783, #20987, #20989, #20990, #21072, #21455 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #21005, #21460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20784, #20994, #21007, #21074, #21081 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20785, #20995 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #20798, #21013 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19644, #19646, #20630, #20801, #20816, #20985, #20997, #20998, #20999, #21017, #21040, #21085, #21087, #21179 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20790 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20641, #20651, #21088, #21164, #21171 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19634, #19635, #20797, #20799, #20800, #21012, #21015, #21016 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20791, #20796, #20817, #21011, #21041, #21096 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19637, #21039, #21166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #19640, #20804, #20808, #20809, #21029, #21030 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #19641, #20802, #20810, #21031, #21038, #21169, #21172 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #20637, #20645, #20789, #20819, #20897, #20898 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21099 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #20328, #21121 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #20331, #21350, #21438, #21443 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20334, #20350, #21118 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #20336, #21339, #21344, #21437 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #20337, #21343 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21122 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #20338, #21138 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21123, #21137 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20340, #20514, #21318, #21448 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21132, #21449 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20347 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #21456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #20351 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20410, #20413, #21457 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20408, #21434, #21435 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21113, #21338, #21440, #21441 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20414, #20502, #20517, #20837, #20878, #20880, #21004, #21036, #21116, #21129, #21135, #21335, #21442, #21445, #21447 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20506, #21104, #21105, #21452 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20510, #21103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #20781, #20893, #21000, #21001, #21178, #21465, #21471 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20805 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20806, #21091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20649 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #21008, #21080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20795 `Ca <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Na<=1) [RHS<=2]` | #20788, #20992, #21009, #21010, #21075, #21076, #21084 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20803 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21019, #21022, #21037 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20812 `Ca <- (Al<=1, Ba<=0, ID<=15, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20818, #21043, #21044, #21045, #21089, #21095 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #21033, #21092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #21337, #21341, #21436 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #21340, #21342, #21345 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21102 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #20924, #21106, #21119 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20925, #21332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20926 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #21125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21003 `Ca <- (Al<=0.2, ID<=15, K<=0.3, Mg<=1.5, Na<=1) [RHS<=2]` | #21020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21163 `Ca <- (Al<=0.5, ID<=13, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=2]` | #21014, #21170 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #21025, #21093 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #21101 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21128 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21065 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=2]` | #21333 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #21139 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #21110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #21433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21127 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.7, Na<=1, Type<=0) [RHS<=2]` | #21120, #21130 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21124 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #21140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21346 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.3, Na<=1, Type<=2) [RHS<=2]` | #21347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23633, #23759, #23760 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23470, #23758 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #23187, #23273, #23286, #23356, #23428, #23443, #23447, #23463, #23465 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #21701 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #23176, #23177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23181, #23489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21703 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #23359 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #21704, #21705, #23453, #23467 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22106, #22108, #23170, #23280, #23282, #23285, #23445, #23446, #23458 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23284, #23487 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22916 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.5, Type<=0) [RHS<=1]` | #23466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #23473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23420, #23421, #23516 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #23432, #23434 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #23183, #23435, #23437, #23441 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #23415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23283 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #23360 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #23304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #23475, #23629, #23632, #23741, #23742, #23752, #23755 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #23747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24510 `Ba <- (Type<=15) [RHS<=3]` | #24502, #24504, #24506, #24507, #24508 | sbilanciata × 5 |
| RHS=Ba, soglia 3 | #24503 `Ba <- (Na<=1.5) [RHS<=3]` | #24505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24564 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24513, #24546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24514 `Ba <- (Al<=0.5, Na<=1, Si<=0) [RHS<=2]` | #24559, #24658, #24758 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24515, #24730, #24899 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24542, #24543, #24547, #24565, #24636, #24643, #24680, #24704, #24732, #24739, #24857, #24888, #24909, #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24624, #24722, #24941 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24627, #24678, #24690, #24691, #24740, #24789, #24819, #24843, #24848, #24868, #24870, #24885, #24887, #24898, #24910, #24931, #24934 | condizione ridondante × 19; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891, #24954 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24660, #24689 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637, #24932 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24719, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24692 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24549, #24613, #24833, #24907 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24588, #24614, #24629, #24631, #24661, #24675, #24677, #24679, #24683, #24714, #24716, #24766, #24767, #24776, #24784, #24829, #24830, #24834, #24836, #24864, #24873, #24875, #24878, #24880, #24881 | condizione ridondante × 27 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24605, #24669, #24688, #24693, #24694, #24696, #24717, #24775, #24780, #24825, #24865, #24906, #24913 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24946 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24557, #24558, #24571, #24628, #24670, #24783, #24827, #24849, #24947 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24861 `Ba <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=4) [RHS<=2]` | #24567, #24579, #24612, #24616, #24662, #24674, #24701, #24705, #24741, #24745, #24746, #24748, #24792, #24846, #24847, #24903, #24929, #24935 | sbilanciata × 10; condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24768 `Ba <- (K<=0.7, Na<=1.5, Si<=0.6, Type<=4) [RHS<=2]` | #24568, #24575, #24576, #24578, #24590, #24607, #24646, #24664, #24702, #24708, #24778, #24826, #24874 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24569, #24608, #24639, #24645, #24647, #24656, #24703, #24769, #24773, #24799, #24800, #24801, #24828, #24831, #24832, #24853, #24862, #24876, #24879, #24882, #24916, #24921, #24945, #24959 | condizione ridondante × 17; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24570, #24572, #24581, #24630, #24698, #24711, #24765, #24791, #24794, #24860 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24837 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.5) [RHS<=2]` | #24573, #24635, #24706, #24712, #24731, #24790, #24869, #24886, #24897, #24908, #24911, #24958 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24700, #24715, #24735, #24770, #24772, #24855, #24915 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24583, #24589, #24793, #24795, #24796 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24585 `Ba <- (Al<=0.4, K<=0.8, Na<=1.4, Si<=1.5, Type<=3) [RHS<=2]` | #24584, #24615 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24600, #24609, #24665, #24668, #24707, #24709, #24757, #24759, #24762, #24771, #24777, #24802, #24854, #24859, #24863 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24593, #24666, #24755 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24920 `Ba <- (K<=0.8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24599, #24610, #24638, #24644, #24673, #24725, #24760, #24782, #24798 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24728 `Ba <- (Al<=0.7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24774, #24786 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24672, #24761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24685, #24872 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24654, #24948 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24659 `Ba <- (Ca<=2, K<=1.3, Na<=0) [RHS<=2]` | #24866, #24938 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24687, #24785, #24818, #24852, #24924 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24812 `Ba <- (Al<=0.8, ID<=15, Si<=1.5) [RHS<=2]` | #24713, #24811, #24923, #24943 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24734, #24738, #24749, #24750, #24844, #24884, #24926 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842, #24892 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24803 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24821, #24845, #24895 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24889, #24890 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25150, #25497, #25612, #25712 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #24964, #25713, #25802 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #24967, #24997, #25023, #25076, #25077, #25082, #25084, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788, #25816 | condizione ridondante × 23 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25254, #25471, #25476, #25569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25483 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #24971, #25060 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25264 `Ba <- (Ca<=2, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1]` | #24972, #24996, #25069, #25111, #25118, #25245, #25292, #25423, #25479, #25487, #25538, #25617, #25694, #25699, #25887 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25491 `Ba <- (Al<=0.8, ID<=7, Na<=0.4, Si<=1.3) [RHS<=1]` | #24974, #25115, #25116, #25248, #25250, #25488, #25888 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24976, #24978, #25294, #25716 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24980 `Ba <- (Al<=0.7, ID<=15, K<=0.5, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #25715 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25374, #25375 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25915 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25328, #25463, #25553, #25588, #25591, #25834 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25544 `Ba <- (Ca<=2, ID<=11, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25244, #25262, #25291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25696, #25700 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24995, #25554, #25803 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #24999, #25000, #25001, #25002, #25033, #25036, #25057, #25120, #25123, #25153, #25196, #25197, #25198, #25199, #25200, #25203, #25209, #25212, #25213, #25214, #25215, #25218, #25220, #25224, #25237, #25238, #25265, #25266, #25267, #25296, #25297, #25317, #25318, #25319, #25332, #25333, #25334, #25338, #25339, #25340, #25341, #25347, #25350, #25351, #25352, #25353, #25355, #25356, #25360, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25394, #25395, #25396, #25397, #25398, #25399, #25400, #25401, #25403, #25405, #25406, #25408, #25410, #25411, #25412, #25413, #25414, #25415, #25429, #25430, #25431, #25434, #25436, #25437, #25441, #25449, #25451, #25507, #25508, #25509, #25518, #25519, #25520, #25521, #25522, #25526, #25535, #25562, #25595, #25623, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25655, #25656, #25657, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25670, #25671, #25674, #25732, #25766, #25767, #25768, #25773, #25778, #25779, #25783, #25789, #25790, #25791, #25794, #25798, #25813, #25822, #25841, #25844, #25848, #25856, #25866, #25893, #25894, #25925 | condizione ridondante × 148; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25456, #25457, #25540, #25619, #25620, #25681, #25797, #25860, #25862, #25865 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25858 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.5) [RHS<=1]` | #25004, #25369, #25513, #25863, #25884 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25529 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25688 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=1, Na<=0.6) [RHS<=1]` | #25006, #25565, #25566 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25618 `Ba <- (Al<=1.3, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25007, #25008, #25009, #25134, #25422, #25530, #25542, #25616, #25678, #25690, #25693, #25697, #25698 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25175, #25308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25017 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #25094, #25777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25018 `Ba <- (Al<=0, Na<=0.4, Type<=0) [RHS<=1]` | #25819 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25019, #25020, #25083, #25817, #25820, #25832, #25926 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25313, #25625, #25724, #25730, #25818 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25096 `Ba <- (K<=0.1, Na<=1.4, Type<=0) [RHS<=1]` | #25022, #25024, #25185, #25733, #25774, #25824, #25825, #25827 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25428, #25853 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25028 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #25050, #25161, #25527, #25795, #25897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25030, #25086, #25091, #25092, #25160, #25162, #25315, #25357, #25358, #25365, #25419, #25444, #25524, #25583, #25675, #25792, #25793 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25088, #25089, #25124, #25167, #25168, #25180, #25417, #25418, #25433, #25462, #25525, #25581, #25661, #25786, #25902, #25903, #25939, #25940 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25448 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25035, #25042, #25043, #25320, #25321, #25814 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25847 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25274, #25282, #25285, #25290, #25466, #25604, #25609, #25927, #25929, #25932, #25943 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25226, #25227, #25461, #25833 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25621, #25729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25174, #25225, #25300, #25354, #25582, #25587, #25589 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25052 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #25051, #25075, #25087, #25093, #25166, #25176, #25181, #25183, #25335, #25432, #25523, #25571, #25574, #25590, #25810, #25898, #25901 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25177, #25754 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25165, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25059, #25102, #25103, #25233, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25061, #25063, #25141 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25475 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25251, #25871 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25136, #25872 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25152, #25261, #25505, #25531, #25869, #25870 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25935 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25287, #25304, #25305, #25306, #25930, #25936, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25090, #25169, #25172, #25192, #25326, #25464, #25585, #25904 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25500, #25705 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #25099, #25100, #25234, #25239, #25877, #25878, #25881 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25494, #25495, #25496 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25490 `Ba <- (Al<=0.5, ID<=11, Na<=0.2, Si<=1.4) [RHS<=1]` | #25104, #25117, #25249, #25493, #25776 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25241, #25484, #25613, #25679 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25481, #25614, #25692 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25110, #25482, #25615 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25112, #25151, #25498, #25610, #25742, #25886 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25130 `Ba <- (Al<=0.9, ID<=10, K<=1.3, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25131, #25132, #25138, #25139, #25140, #25426, #25427, #25685 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25279, #25284, #25302, #25309, #25933, #25941 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25154, #25424, #25560, #25809, #25876 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25501 `Ba <- (Al<=0.7, Ca<=1, ID<=13, Si<=0.4) [RHS<=1]` | #25155, #25156, #25246, #25268, #25514, #25629 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25157 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25163 `Ba <- (Al<=1.3, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #25164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25452, #25826 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25191 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25781 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #25194, #25446, #25631, #25721, #25762, #25763, #25821, #25845 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228, #25232 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25371, #25373, #25545, #25570, #25885 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25242 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.5, Si<=1.5) [RHS<=1]` | #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25368, #25370, #25372, #25512 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25804 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25263 `Ba <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.3) [RHS<=1]` | #25532 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25683 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #25275, #25288, #25289, #25607, #25836 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25276 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #25316, #25325, #25736, #25737, #25912 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25558 `Ba <- (ID<=15, K<=1.3, Si<=0.1) [RHS<=1]` | #25295, #25704 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25314 `Ba <- (Al<=0.8, Na<=0.6, Si<=0, Type<=4) [RHS<=1]` | #25606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25376 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #25322, #25331, #25576, #25577, #25734, #25911, #25913, #25914 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330, #25910 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25510, #25714, #25854, #25857 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25379 `Ba <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #25608 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25445, #25572, #25761, #25906 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25455, #25541, #25557, #25717, #25749, #25796, #25861 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25874 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25923 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #25469, #25537, #25539, #25556, #25745, #25922 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25502 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25473, #25875 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25486, #25707, #25805 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25812 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25739 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25801 `Ba <- (Al<=0.7, Ca<=1, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25837 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #25994, #26018, #26041 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25948, #25949, #26054, #26057 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #25951 `Ba <- (Al<=0.6, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #25950, #25967, #26055, #26058, #26061, #26159, #26178 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26251 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #25952, #26028, #26034, #26060, #26105, #26250 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26030, #26032, #26040, #26100, #26106, #26231 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25954 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #26154, #26217, #26228 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25976, #26091, #26211 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25962 `Ba <- (ID<=2, K<=1.3, Si<=0) [RHS<=0]` | #26014, #26015, #26016, #26123, #26133, #26172, #26244, #26245, #26248 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #26003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25972 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #25965, #25997, #26002, #26019, #26031, #26042, #26043, #26046, #26047, #26050, #26069, #26080, #26176, #26181, #26271 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26115, #26117, #26118, #26126, #26130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26146, #26147 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #25979, #26048, #26049, #26081, #26128, #26145, #26149, #26267 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25973 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #26090, #26150, #26192, #26214 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25974 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #26052, #26074, #26152, #26208, #26216, #26229 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #25977 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #26089 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260, #26269 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26174 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26157 `Ba <- (Al<=0.2, Ca<=1, ID<=8, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26026, #26027, #26029, #26059, #26099, #26102, #26103, #26158, #26232 | sbilanciata × 9 |
| RHS=Ba, soglia 0 | #26207 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #26053, #26230 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26262 `Ba <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26252 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26212 `Ba <- (Al<=0.2, Mg<=0.2, Na<=1.4, Si<=0) [RHS<=0]` | #26082, #26097, #26215 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26137 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0, Type<=1) [RHS<=0]` | #26098 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26233 `Ba <- (Al<=0.1, ID<=15, Na<=0.1, Si<=0.6) [RHS<=0]` | #26107, #26167 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #26121, #26254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #26249, #26264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26242 `Ba <- (Al<=0.3, ID<=13, Na<=0.3, Si<=0.1) [RHS<=0]` | #26237, #26243 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26273, #26277, #26278, #26279, #26281 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26522 `Fe <- (ID<=5, K<=1.5, Na<=0.3) [RHS<=0]` | #26286, #26604 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26295 `Fe <- (Al<=0.3, Na<=1.3, Si<=0.4) [RHS<=0]` | #26331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26587 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26397 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26297 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #26440 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26537 `Fe <- (Mg<=0.1, Si<=1.2) [RHS<=0]` | #26298, #26574 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26360, #26379, #26405, #26441 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26300 `Fe <- (Mg<=1.5, Si<=0.1, Type<=2) [RHS<=0]` | #26415 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26302 `Fe <- (Al<=0.2, Ba<=0, K<=0.7, Si<=1.5, Type<=2) [RHS<=0]` | #26615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26309 `Fe <- (Al<=0.2, K<=0.7, Na<=1.4, Type<=2) [RHS<=0]` | #26303, #26310, #26335, #26417, #26418, #26558 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26460, #26513 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26305, #26461, #26496, #26516 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26459 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #26311, #26347, #26348, #26367, #26368, #26370, #26457, #26462, #26502, #26518, #26551, #26552, #26555, #26557, #26614 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #26449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26409 `Fe <- (Al<=0, ID<=15) [RHS<=0]` | #26318, #26319, #26323, #26349, #26355, #26357, #26358, #26363, #26366, #26375, #26434, #26519 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26321, #26385, #26503, #26504 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26354, #26465, #26534, #26540, #26584, #26594 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26352 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26329 `Fe <- (Al<=0.2, Mg<=1.4, Si<=1.5) [RHS<=0]` | #26414 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26593 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26473 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26338 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26339 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26346, #26471, #26556 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26344, #26402, #26407, #26529, #26535 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26364, #26548 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26350, #26547, #26580, #26582 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26351 `Fe <- (Al<=0.5, ID<=15, Si<=0.4, Type<=0) [RHS<=0]` | #26427, #26578 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26353 `Fe <- (Al<=0.5, Ca<=1, Na<=1.5, Si<=0.4) [RHS<=0]` | #26356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26575 `Fe <- (Al<=0.8, ID<=13, K<=0.3, Si<=0.4) [RHS<=0]` | #26362 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26365 `Fe <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.4) [RHS<=0]` | #26549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550, #26554 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26425 `Fe <- (Al<=0.2, K<=0.7, Type<=1) [RHS<=0]` | #26371, #26406, #26419 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26455, #26499 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26373, #26376, #26505, #26506, #26507, #26564, #26565, #26568 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26585 `Fe <- (Ca<=0, Na<=0, Si<=1.5) [RHS<=0]` | #26374, #26384 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26377 `Fe <- (Al<=0.5, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26421 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #26381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26526 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #26382 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26383, #26438 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26387, #26483, #26567 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26388 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Si<=1.5) [RHS<=0]` | #26390, #26416, #26525, #26532 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26566 `Fe <- (K<=0, Mg<=1.2, Si<=1.5) [RHS<=0]` | #26389, #26481, #26571 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26395, #26430 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26573, #26577 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26431 `Fe <- (Al<=0.4, ID<=9, Na<=1.2, Si<=0.7) [RHS<=0]` | #26428, #26429 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26432 `Fe <- (Al<=0.9, Ca<=1, ID<=5, Na<=1.1) [RHS<=0]` | #26433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26520 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437, #26527 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26446 `Fe <- (Al<=0.2, Mg<=1.4, Na<=1.5) [RHS<=0]` | #26447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26450, #26559 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26546, #26553, #26581 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26466 `Fe <- (Al<=0.2, Ca<=1, Na<=1.2) [RHS<=0]` | #26523 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26469 `Fe <- (Al<=0.2, ID<=15, K<=0.7, Na<=1.4) [RHS<=0]` | #26470, #26576 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26472 `Fe <- (Al<=0, K<=0) [RHS<=0]` | #26611 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26542, #26544 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26511 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26498, #26613 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26528 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26590, #26591 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570, #26608 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26616 `Fe <- (Al<=0, Type<=2) [RHS<=0]` | #26586 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26589 `Fe <- (Al<=0.5, Mg<=1.4, Na<=1.5, Si<=0.4) [RHS<=0]` | #26592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26597 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26603 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #26605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26625 `Type <- (Fe<=15) [RHS<=6]` | #26619, #26621, #26622, #26623, #26624, #26626 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26640, #26642 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26633 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #26638, #26644 | condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26639 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26643 | condizione ridondante × 1 |
| RHS=Type, soglia 5 | #26645 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #26646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661, #26665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26764 `Type <- (ID<=14, Mg<=1.3) [RHS<=2]` | #26765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26774 `Type <- (Al<=0.8, ID<=3, Na<=1.5) [RHS<=1]` | #26775, #26939 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26857, #26982 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26779 `Type <- (Al<=1.5, ID<=2, Na<=1.4) [RHS<=1]` | #26980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26780 `Type <- (Al<=1.5, ID<=3, Na<=0.8) [RHS<=1]` | #26957, #26983 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26787 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #26783, #26926, #27060, #27082 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26785 `Type <- (Al<=0.1, ID<=6, Na<=1.5) [RHS<=1]` | #27063 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26948 `Type <- (ID<=14, Mg<=1.3, Si<=1.4) [RHS<=1]` | #26789, #26790, #26880, #26881, #26920, #26942, #26947, #26949 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26791 `Type <- (Al<=0.5, ID<=14, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=1]` | #26792, #27020 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26827 `Type <- (ID<=15, K<=0.1, Mg<=1.4, Na<=0.8) [RHS<=1]` | #26793, #26861, #27046 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26819 `Type <- (ID<=15, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=1]` | #26794, #26826, #26828, #26874, #26882, #26950, #27005, #27045 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26796 `Type <- (Al<=0.5, ID<=15, Mg<=1.4, Na<=0.8, Si<=1.3) [RHS<=1]` | #27021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26797 `Type <- (ID<=1, Si<=1.4) [RHS<=1]` | #26804, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #27071, #27088 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26800 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #26872, #27061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26802 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26803, #27026 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26805 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26965 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #26806, #26812, #26820, #26830, #27007, #27072, #27085, #27099 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26807, #26823, #26831, #26834, #26854, #26897, #26934 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26809 `Type <- (Ca<=2, ID<=15, Mg<=1.1, Na<=0.5) [RHS<=1]` | #26811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26856 `Type <- (Ba<=1, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26810, #26817, #26822, #26931 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26816, #26824, #26833, #26836, #26972 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26944 `Type <- (ID<=7, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26818, #26997, #27029 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26821 `Type <- (ID<=15, Mg<=1.4, Na<=0.3, Si<=0.9) [RHS<=1]` | #26825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26970 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #26829, #26835, #26863, #26865, #26866, #26886, #26888, #26895, #26896, #26958, #27036, #27042, #27054, #27055, #27058 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26832 `Type <- (ID<=15, K<=1, Mg<=1.1, Na<=1.5) [RHS<=1]` | #26837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26838, #26876, #26877, #27011, #27033 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #27040 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #27037, #27039, #27043 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26843, #26844, #26911, #27016 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26845 `Type <- (Ba<=1, ID<=3, Mg<=1.5) [RHS<=1]` | #27018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26853 `Type <- (Ba<=1, ID<=8, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26954 `Type <- (ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1]` | #26855, #26858 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26859 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26864 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.5) [RHS<=1]` | #26879, #27031 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26868 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #27004 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26871 `Type <- (Al<=0.2, Ca<=1, ID<=15, K<=0.3, Na<=0.7) [RHS<=1]` | #26987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26873, #26887, #26889, #26890, #26891, #26892, #26893, #26894, #27003 | condizione ridondante × 9 |
| RHS=Type, soglia 1 | #26878 `Type <- (ID<=15, K<=0, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26898 `Type <- (Al<=0.8, ID<=3, Si<=1.4) [RHS<=1]` | #26899, #26943 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26900 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #26905, #27102, #27108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26902 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #27028, #27034, #27103 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #27069, #27070 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26914 `Type <- (Fe<=0, ID<=14, K<=0.1, Mg<=1.4) [RHS<=1]` | #26915, #27019 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26917 `Type <- (Fe<=0, ID<=14, K<=1, Mg<=1.3) [RHS<=1]` | #26918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26919 `Type <- (ID<=15, K<=0.4, Mg<=0.5) [RHS<=1]` | #27015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26921 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26922, #26923 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26929 `Type <- (Al<=1.5, ID<=15, Mg<=1.1, Na<=1.5) [RHS<=1]` | #26935, #27012 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26932 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26936, #26956 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26961 `Type <- (Al<=0.8, Ca<=1, ID<=3) [RHS<=1]` | #26963, #26995 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27104 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26968 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #27075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26988 `Type <- (Al<=0.4, Ca<=2, ID<=13, Na<=0.4, Si<=0.8) [RHS<=1]` | #26989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27091 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #26990 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26991, #26992, #26993 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27090 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #26996, #27080 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #27006 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27066 `Type <- (Al<=0.5, Fe<=0, ID<=14, Mg<=1.4) [RHS<=1]` | #27067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27073 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #27089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27092 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #27079, #27081 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27093 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #27094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27325 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27150, #27152, #27153, #27155, #27163, #27171, #27185, #27193, #27198, #27199, #27201, #27206, #27208, #27213, #27214, #27215, #27216, #27219, #27220, #27221, #27222, #27227, #27228, #27229, #27230, #27234, #27239, #27244, #27248, #27249, #27250, #27251, #27253, #27254, #27255, #27258, #27259, #27284, #27286, #27294, #27297, #27299, #27313, #27314, #27315, #27321, #27331, #27332, #27333, #27335, #27336, #27342, #27343, #27344, #27345, #27346, #27358, #27360, #27364, #27373, #27376, #27378, #27392, #27402, #27417, #27420, #27424 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27187, #27318, #27412, #27438 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27117, #27317, #27416, #27439 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27146 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #27120, #27123, #27287 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27261 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #27121, #27149, #27270, #27414 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27127, #27147, #27157, #27268, #27271, #27391 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27132, #27133, #27139, #27140, #27156, #27186, #27197, #27272, #27273, #27338, #27388 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27413 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #27134, #27242, #27389 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27142 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #27160, #27274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27158 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.5) [RHS<=0]` | #27159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27165, #27256, #27307, #27349, #27434 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27309, #27387 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27269 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27279 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #27285, #27290, #27295, #27298, #27306, #27330, #27347 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #27316 `Type <- (ID<=1, K<=1.3, Na<=0.7) [RHS<=0]` | #27410, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27334, #27379, #27380, #27419, #27423, #27425, #27426, #27427, #27429 | condizione ridondante × 9 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27430, #27431 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26276 | `Fe <- (Si<=1.5) [RHS<=1]` | 1097 |
| 26281 | `Fe <- (Type<=15) [RHS<=1]` | 1421 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 79.84%; il minimo è 79.84%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 18414 regole riduce il termine quadratico di circa **2.2 volte** ((27445/18414)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 14053 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_5/soglia_15/rfd_potate_glass_64_5_soglia_15.csv`
