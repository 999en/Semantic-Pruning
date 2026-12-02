# Potatura semantica delle RFD — glass_64_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_64_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 13279 |
| RFD rimosse | 5468 |
| Riduzione | 29.2% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 13279 |
| Cluster con più di una RFD | 1764 |
| Cluster da una sola RFD | 11515 |
| RFD con donor set vuoto (non fuse) | 10393 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.99x |

## Lettura del risultato

La riduzione è 29.2% (5468 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1764 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 11 regole; rappresentante scelta: #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16551 | `Ba <- (Al<=1, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | 5 | 274 | 0.7579 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 16576 | `Ba <- (Ca<=2, K<=0.7, Si<=0.7, Type<=4) [RHS<=2]` | 4 | 307 | 0.9343 | 0.0379 | sbilanciata (somma distanze 0.9343 contro 0.7461) |
| 16711 | `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | 4 | 285 | 0.7461 | 0.0000 | **rappresentante** |

La regola #16551 ha 5 attributi LHS contro 4 di #16711, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Si, soglia RHS=1.2. Cluster di 8 regole; rappresentante scelta: #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5148 | `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | 5 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 5342 | `Si <- (Al<=0.2, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | 5 | 4 | 1.4000 | 0.2000 | sbilanciata (somma distanze 1.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5148 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5342 (1.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43, #229 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #52, #127, #175, #201, #217 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #16 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #51 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #18, #68, #153, #166, #186, #187, #237, #239, #255, #262, #263 | condizione ridondante × 11 |
| RHS=Na, soglia 1.2 | #21 `Na <- (Al<=0, Ca<=4, ID<=12, K<=0.3, Mg<=1.2) [RHS<=1.2]` | #105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #22 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #95 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #23 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #24 `Na <- (Al<=0.8, Ca<=3, ID<=3, K<=0, Mg<=0) [RHS<=1.2]` | #32, #108, #120 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #25 `Na <- (Al<=0.8, Ca<=2, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #31, #123 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #104 `Na <- (Al<=0.8, ID<=12, K<=0, Mg<=0, Si<=0.6) [RHS<=1.2]` | #26, #27, #78, #82 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #58 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #130 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #34, #235 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #35 `Na <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #110, #121, #236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #131 `Na <- (Ca<=2, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #36, #238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #134 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #37, #116, #246 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #245 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #38, #55, #117, #128 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #244 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #41, #47, #56, #113, #122, #278 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #232 `Na <- (Al<=0.1, ID<=3, K<=0, Si<=1.2) [RHS<=1.2]` | #45, #109, #240, #242, #256, #258 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #46 `Na <- (Al<=0.7, Ca<=2, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.2]` | #277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48, #164, #219 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #50 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #93, #115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #65 `Na <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #59, #83 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61, #214 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #293 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #189 `Na <- (Ba<=0, K<=0, Mg<=0, Si<=0.1) [RHS<=1.2]` | #69 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #106 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #79, #80 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #124, #230, #233, #253 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #159, #183, #197, #199, #276, #290 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #94, #133, #135 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #126, #200, #209, #210 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #140 `Na <- (Al<=0, Ca<=3, K<=0, Si<=0.5) [RHS<=1.2]` | #180, #184, #191, #292 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #193, #269, #273, #286 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #155, #158, #287 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #161, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #168 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #170 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #202 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #177 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #212 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #222 `Na <- (Al<=0, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1.2]` | #250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #259, #280 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #284 `Na <- (Al<=0, K<=0.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #285, #288, #289 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #346 `Na <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #294, #297 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #295 `Na <- (ID<=12, K<=0.3, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #356, #399 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #298, #300, #341, #374, #380, #383, #384 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #381 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #299, #344, #354, #355 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #326, #336, #386, #396 | condizione ridondante × 9 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #305, #377 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #316 `Na <- (ID<=12, K<=0.4, Si<=0) [RHS<=1.1]` | #332, #402 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #321 `Na <- (Ca<=1, ID<=8, Si<=0) [RHS<=1.1]` | #362, #389 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #366, #398 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #376 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #340, #373, #379 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #358 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #360, #393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #368, #371, #403, #404, #405 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #450 `Na <- (Al<=0.6, ID<=12, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #419, #431, #437, #444, #446, #451 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Na, soglia 1 | #453 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434 | condizione ridondante × 4 |
| RHS=Na, soglia 1 | #420 `Na <- (Ca<=2, ID<=5, K<=0, Si<=0.1) [RHS<=1]` | #416, #454 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #439, #443, #449, #452, #455 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #438 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #441, #442 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #464, #465, #466, #470, #490 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #478, #484, #495, #498 | condizione ridondante × 4 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #485 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #515 `Na <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #524, #534, #549, #552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #528 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #558 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #587 `Na <- (Al<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #576 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #628 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #596, #614, #621 | condizione ridondante × 3 |
| RHS=Na, soglia 0.6 | #599 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #602 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.6]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #604 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #606, #607, #622, #623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #630 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #605 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #611 `Na <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #664 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #642, #644, #648, #650, #655, #658, #661, #673, #674, #676 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #646 `Na <- (Al<=0.1, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #649 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #647 `Na <- (Al<=0.1, ID<=6, K<=1.2, Mg<=0, Si<=0.1) [RHS<=0.5]` | #657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #707, #748, #753, #754, #781, #786, #804 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #723 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #749, #766, #767, #768, #773, #776, #783, #784, #787, #803 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #731, #745, #756, #759, #793, #795 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.1 | #819 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #825, #843, #886, #887 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #823 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #824, #836, #839, #851, #878, #879, #881 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #861 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1000, #1033 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1096, #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #921 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #1009 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #943 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1]` | #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #948 `Mg <- (Al<=0.2, Ca<=0, Na<=0.8, Si<=0.1) [RHS<=1]` | #962 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #967 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #975, #976, #981, #1010, #1011, #1025, #1026, #1027, #1044, #1045, #1046, #1047, #1048, #1052, #1055, #1060, #1078, #1079, #1119 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1038 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #997, #1001, #1013, #1015, #1064 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #1035 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1067 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #1111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1132 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1160, #1166, #1232, #1289, #1375 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1185 `Mg <- (Al<=0, Na<=0, Type<=0) [RHS<=0.9]` | #1134, #1376, #1379 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1203 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1176, #1180 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1207 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1179 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1188 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1222 `Mg <- (Al<=0.3, ID<=11, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301, #1313 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1334, #1335 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1316 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1336, #1438, #1441 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1518, #1590, #1596 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1492, #1512, #1595 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1463, #1474, #1493, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1649 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #1489, #1656 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1591 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #1495, #1511, #1516, #1630 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1599 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #1532, #1624 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1566 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1575 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1668 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.4) [RHS<=0.7]` | #1755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1703 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1698, #1771, #1772, #1781 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1740, #1779 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1758 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #1748 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1790 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.4) [RHS<=0.7]` | #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1895, #1941, #1949, #1951, #1966, #2015 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2060 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #1896, #1997, #2003, #2017 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #1900, #1902, #1915, #1936, #1944, #1945, #1948, #1950, #2023, #2026, #2056 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1935, #1946, #2043, #2052 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2044 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2108 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2100, #2109, #2110, #2111, #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2105 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2119 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2158 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2159, #2189, #2193, #2194, #2196, #2197, #2198, #2199, #2200, #2201, #2208 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2264, #2289, #2290, #2291, #2297 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2443 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2487 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2420, #2499, #2509 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2470 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #2422, #2504 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2471, #2473, #2515 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2430 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #2462, #2490 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2480 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2468, #2533 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2486, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2517, #2519 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2457 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.2]` | #2459, #2489 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2508 `Al <- (Ba<=0, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1.2]` | #2510, #2512 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2647 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2534, #2536, #2582, #2621, #2648, #2698 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544, #2604, #2684 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2711 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #2540, #2717 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2543 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.1]` | #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2570 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2548, #2550, #2617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2569, #2575, #2593, #2600, #2601, #2603 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2580 `Al <- (ID<=12, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2556, #2632, #2669, #2690, #2699 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2649, #2651 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2588 `Al <- (ID<=12, K<=0.7, Si<=0.6, Type<=0) [RHS<=1.1]` | #2562, #2579, #2607, #2653, #2655, #2657, #2670, #2671, #2719 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2585, #2590, #2627, #2694 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2565, #2616, #2630, #2645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2677 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2571, #2618 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2634 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2659, #2661, #2737 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2696 `Al <- (Mg<=1.2, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #2574, #2663, #2666 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2697 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2682, #2695 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2678, #2679 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2640 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #2612, #2729 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2631 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2730 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2674, #2676, #2714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2733 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2968 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #2739, #2952, #2958, #2985 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2794 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #2740, #2741, #2838, #2861, #2894, #2967, #2984, #2986, #3001 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868, #2927, #2941, #3006 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2882, #2997 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797, #2938, #3005 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2790, #2805, #2845, #2852, #2857, #2858, #2866, #2922, #2947, #2949 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2752, #2803, #2809, #2810, #2830, #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784, #2931 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2816 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2779 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=1]` | #2911, #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2786 `Al <- (Ca<=1, K<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2793 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2831, #2853, #2893, #2959, #3000 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2795, #2855, #2897, #2919, #2950, #2972 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2804 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2973, #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2807 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2808, #2851, #2864, #2865, #2948 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2813 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #2820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2873 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #2815, #2990 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2963 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #2833, #2840, #3010 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2841 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #2843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2846, #2848, #2849, #2850, #2901, #2902, #2903, #2910, #2933, #2956, #2957, #2981, #2998, #3017 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2884, #2890 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2885 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2896, #2920 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3002 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2924 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2925 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #2939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2926, #2940 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3063, #3164, #3186, #3251, #3395 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3028, #3166, #3172, #3188, #3253, #3396 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3403 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3379 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3340 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3033, #3059 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3113, #3178, #3181, #3204, #3371 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3233 `Al <- (ID<=9, Mg<=0.2, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3038, #3237, #3243 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3193, #3338 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3428, #3445 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3112, #3121, #3122, #3278, #3307 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3060, #3115, #3275 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3109 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3345 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3053, #3220 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3058 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3312, #3314 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3061, #3264, #3270, #3315 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3123, #3305 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3066 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3171, #3272, #3276, #3306 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3073 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3281, #3389 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3075 `Al <- (Ca<=1, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3086, #3207, #3283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3080 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3365, #3366 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3082 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3367 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3089, #3119, #3156, #3209, #3341, #3368 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3091, #3381 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3187, #3219, #3324 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3096, #3139, #3140, #3288, #3319, #3322, #3387, #3410 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3098, #3415 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3135, #3136, #3137, #3138, #3229, #3382, #3386 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3252 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3111 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3421 `Al <- (ID<=2, Na<=0.2, Si<=1.2) [RHS<=0.9]` | #3126, #3325, #3326, #3344, #3347, #3408 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3131, #3358, #3360, #3418 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3212 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3426 `Al <- (ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3143, #3213, #3293 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3148 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3167, #3168, #3170 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3183 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3179, #3185, #3191, #3263, #3265, #3337, #3339, #3446 | sbilanciata × 8 |
| RHS=Al, soglia 0.9 | #3266 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3180, #3184 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3192 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.9]` | #3335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3194 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3197 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3215 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #3280, #3297, #3309, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3221 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3328 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3231, #3327, #3420 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3242 `Al <- (ID<=9, K<=0.7, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3448 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290, #3295 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308, #3447 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3273, #3303 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3317 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422, #3444 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3372 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3373, #3374 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3469, #3657 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3459 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #3472, #3604, #3717 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3460 `Al <- (ID<=12, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #3712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3461 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #3493, #3711 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3473 `Al <- (ID<=7, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #3462, #3713 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3615 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3467, #3470, #3503 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3541, #3617, #3669 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3475, #3502, #3504, #3519, #3568, #3582, #3598, #3607, #3644, #3697, #3732, #3745, #3747 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3476 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #3563, #3684, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3477 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #3494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3658 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3478, #3627, #3664, #3701, #3720, #3734 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3501, #3512, #3528, #3696, #3731 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527, #3590 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3509, #3525, #3591 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3510, #3526, #3592 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3490 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #3489, #3513, #3560, #3593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3516, #3532, #3533, #3562, #3596 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3594, #3707 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3595, #3708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3498 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3709, #3730 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3506, #3565, #3674 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3517, #3566, #3642, #3645, #3746 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3508 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #3654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3569, #3570, #3639, #3753 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3521 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3583, #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3524 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #3700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3536, #3618, #3659, #3699, #3710, #3721 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3542 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3550 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3631, #3646, #3675 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3599 `Al <- (Ba<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3600 `Al <- (Ba<=1, ID<=12, K<=0, Mg<=0.1, Na<=0.2) [RHS<=0.8]` | #3714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611, #3635, #3641, #3651 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3656, #3662, #3666, #3736 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3636 `Al <- (ID<=12, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3652 `Al <- (K<=0.4, Mg<=1.2, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3672 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3727 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3780, #3869, #4059, #4080 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4019 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #3761, #3765, #3953, #3955, #3956, #4033 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #4021 `Al <- (ID<=3, K<=1.2, Na<=0) [RHS<=0.7]` | #3764, #3810, #3870, #4030, #4082, #4092 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3960 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #3766, #3774, #3976 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3879 `Al <- (ID<=12, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3767, #3773, #3775, #3963, #3965 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #3992, #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3772 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #4001, #4002 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3792 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.7]` | #3865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3918 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3857, #3866 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3795, #3805, #3808, #3820, #3860, #3861, #3922 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3822 `Al <- (Ca<=2, ID<=12, Na<=0, Si<=0.7) [RHS<=0.7]` | #3796, #3836, #3840, #3841, #3920, #3981, #4061, #4083 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3806, #3855, #3946, #3947, #4007 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3944, #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3900 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3803 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3909 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3804 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3859 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3813, #3814, #3882, #3895, #3908, #4075 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3941, #3988, #4034 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3832, #3907, #3964, #4020, #4038, #4053, #4085, #4094 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4087 `Al <- (Ba<=1, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3824, #4029, #4043 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3911, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3833 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3827, #4040, #4044, #4048, #4088 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3839 `Al <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3837, #3838, #4064 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #4031, #4041, #4042 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #4035 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3843, #3939 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #3856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3916 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3862, #3921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3874, #3880, #3897, #3899, #3959 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3924 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3881 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3971, #3975 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3894, #3972, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3903 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4003 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #3952, #3990, #3994 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3957 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4091 `Al <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3996 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4012 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #4058 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4100, #4101, #4109 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4188 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #4116, #4214, #4402 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4125, #4130, #4157, #4297, #4439 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4127, #4129, #4159, #4261, #4296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4257 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #4128, #4299 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4158 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #4133, #4169, #4190, #4194, #4197, #4317, #4322, #4399, #4427, #4447, #4469, #4473 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4138, #4139, #4291, #4381, #4405, #4406 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4151, #4383, #4391, #4408, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #4143 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4202 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4172 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #4264, #4295 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4181, #4310, #4315, #4316, #4339, #4458 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183, #4335 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4305 `Al <- (Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4184, #4343 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4185, #4230, #4235, #4312, #4313, #4336, #4358, #4365, #4419 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4187 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4198 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4199, #4213, #4234, #4239, #4240, #4267, #4363, #4426, #4429, #4437 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4232, #4362 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4428 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4233, #4268, #4421 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4420 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4238, #4370 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4244 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #4306 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4246 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #4457 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4260 `Al <- (ID<=2, K<=1.2, Na<=0) [RHS<=0.6]` | #4265, #4275, #4293, #4388, #4444, #4464 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4303 `Al <- (Ba<=0, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4352, #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4307 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #4345 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4366 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4577 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.1, Si<=1) [RHS<=0.5]` | #4493, #4588, #4616, #4769, #4777 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4505 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #4513, #4529, #4657, #4706 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4512, #4528, #4553, #4719, #4736 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4621 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #4507, #4514, #4530, #4540, #4554, #4561, #4644, #4656, #4658, #4677, #4707, #4710, #4714, #4716, #4723, #4749, #4751 | condizione ridondante × 17 |
| RHS=Al, soglia 0.5 | #4509 `Al <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4541, #4703, #4752 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4531, #4702, #4708, #4729, #4731 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #4539 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #4558, #4559, #4576, #4643, #4750, #4783 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4557 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.5]` | #4587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4645 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #4562 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4564 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0.5]` | #4572, #4619, #4646, #4648, #4701 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4733 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4610 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4613 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #4665, #4680, #4684, #4728, #4786 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4620 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #4661, #4718 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4649 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4741 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #4670 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4693, #4742, #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4885, #4906, #4930, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4818 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #4804, #4821, #4854, #4912, #4914, #4924, #4925 | condizione ridondante × 7 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5123 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #5124, #5165, #5166, #5167, #5221, #5268, #5291, #5313, #5329 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5493 `Si <- (Al<=0.6, Ca<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5128, #5328 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5259, #5271, #5335, #5381 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5131, #5248, #5295, #5302, #5303, #5340, #5470, #5518 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5304 `Si <- (ID<=12, K<=1.2, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5134, #5201 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5420 `Si <- (ID<=12, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5133, #5196, #5300 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5301 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5197, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337, #5395 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5139, #5161, #5184, #5428, #5429, #5431, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5141 `Si <- (Al<=0, Ca<=1, K<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5145, #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5220 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5147 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #5159, #5358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5324, #5341, #5342, #5343, #5359, #5363, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5150, #5190, #5194, #5285, #5308 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5488 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5152 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #5364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5524 `Si <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5154 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5156, #5181, #5458, #5491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189, #5380 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5160 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5267, #5336 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5376 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=1) [RHS<=1.2]` | #5169, #5454 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5170, #5171 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5371 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.2]` | #5174, #5377 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5272 `Si <- (Al<=0, K<=0, Mg<=0.2, Na<=0.8) [RHS<=1.2]` | #5177, #5406 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5179 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #5456 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5180 `Si <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5199, #5317 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5203 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.2) [RHS<=1.2]` | #5205, #5513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5204 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.1) [RHS<=1.2]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5214, #5264, #5265, #5387 | sbilanciata × 4 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5262 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=1.2]` | #5222, #5223, #5269, #5413 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5368 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0, Na<=0.5) [RHS<=1.2]` | #5237, #5392, #5507 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5239 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5438, #5440, #5462 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5468, #5469 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5278 `Si <- (Al<=0, Ca<=1, ID<=5, Na<=0.7) [RHS<=1.2]` | #5466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5474 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307, #5349 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5379 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #5309, #5383, #5389, #5451, #5452, #5505, #5506, #5535 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5318 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5325 `Si <- (Al<=0.7, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1.2]` | #5450 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5334 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #5374 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5339 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5344, #5532 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5348 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5384 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5367 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5402 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5407 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #5405, #5477 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5519 `Si <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0, Na<=0.5) [RHS<=1.2]` | #5436, #5476 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5446 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.1, Na<=1.1) [RHS<=1.2]` | #5448, #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5447 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0, Na<=1.2) [RHS<=1.2]` | #5464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5508 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #5510, #5511, #5516 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5552, #5554, #5723, #5724, #5757 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5715, #5807, #5847 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5555, #5631, #5633, #5702, #5756, #5780, #5781 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5645, #5728, #5843, #5850 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5683, #5828 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5690, #5791 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5711 `Si <- (K<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #5570, #5596, #5750 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5572 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #5593, #5743 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597, #5657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5624, #5736 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5733 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #5594, #5688, #5741, #5748, #5838 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5742 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5714 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #5603, #5759 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5608 `Si <- (Al<=0, Ca<=1, K<=0.3, Na<=0.5, Type<=0) [RHS<=1.1]` | #5763 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5627, #5734, #5830 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5616 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #5619, #5687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5816 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5621, #5642, #5740, #5817, #5829 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5738 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.8) [RHS<=1.1]` | #5622, #5623, #5628, #5684, #5685, #5689 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5626, #5764 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5659, #5772, #5801, #5802, #5803 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5634, #5638, #5696 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5643, #5749, #5818 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5644 `Si <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0, Type<=1) [RHS<=1.1]` | #5703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5853 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.7) [RHS<=1.1]` | #5650 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5766 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #5662, #5663 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5677, #5700, #5751, #5752, #5783, #5784 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5852 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5670, #5708, #5710, #5721, #5726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5769 `Si <- (Al<=0, Ca<=1, K<=0, Na<=0.6) [RHS<=1.1]` | #5672, #5673, #5720, #5844, #5845, #5849 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5675 `Si <- (Al<=0.3, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5692, #5717, #5758 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5698 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5799 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5777, #5796, #5797, #5826, #5836 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5753 `Si <- (Al<=0.2, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5819 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #5808 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #6167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5941 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5995, #6013, #6134, #6153, #6223 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6130 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #6135, #6146 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5861, #5982, #6003, #6032, #6069, #6072, #6074, #6147, #6175, #6177 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5870 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909, #6246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5910, #5924, #5943, #5944, #6018, #6054, #6066 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919, #5933, #5951, #6190, #6191, #6192, #6211 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5928, #5934, #5939, #5992, #6009, #6010, #6011, #6012, #6067, #6107, #6117, #6124, #6128, #6133, #6138, #6139, #6160, #6218, #6219, #6222, #6274, #6277 | condizione ridondante × 22 |
| RHS=Si, soglia 1 | #6168 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5912 `Si <- (ID<=12, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #5882, #5999, #6006, #6082, #6102, #6137, #6184 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5884, #6005, #6183 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6096 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #5885, #5886, #5888, #5920, #6008, #6182 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #6007, #6241 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5891, #6140 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #5952, #6112, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122, #6279 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916, #6255 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5929 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5907 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6254 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6238 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6272 `Si <- (Al<=0, K<=0, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5932, #6132 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #5974, #6026, #6059, #6061 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5947 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6108 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5948, #5953, #6080, #6090, #6103, #6113 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5949 `Si <- (Al<=0, Ba<=0, ID<=7, Mg<=0.2, Na<=1.1) [RHS<=1]` | #6062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6212 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6098 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #5956, #6065 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6105 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.7) [RHS<=1]` | #5984, #5985, #5986, #6056, #6058, #6060, #6127 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #5988 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #6038, #6194, #6195, #6196 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5998 `Si <- (Ca<=0, Mg<=0.1, Na<=0.3, Type<=1) [RHS<=1]` | #5993, #6033, #6049, #6070, #6197, #6228, #6232 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6015 `Si <- (Al<=0, Ca<=1, ID<=12, K<=0.3, Na<=0.6) [RHS<=1]` | #6269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6099 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1]` | #6263 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6114 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #6115, #6185, #6261, #6262, #6278 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6116 `Si <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.6) [RHS<=1]` | #6121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6149 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.5, Type<=1) [RHS<=1]` | #6154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6312 `Si <- (ID<=2, K<=1.2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6294, #6303, #6313, #6469, #6474, #6563 | sbilanciata × 6 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310, #6315, #6329, #6362, #6398, #6436, #6482, #6513 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6385 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314, #6440, #6449, #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6306 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #6318, #6470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6316 `Si <- (ID<=3, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6330, #6395, #6431 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6317 `Si <- (ID<=1, K<=0.3, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #6478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6510 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #6325, #6334, #6368, #6390, #6427, #6459, #6514 | condizione ridondante × 7 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6418 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.7) [RHS<=0.9]` | #6342, #6376 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6377 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #6355, #6419 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6476 `Si <- (Al<=0, ID<=5, Mg<=0.2, Na<=0.8) [RHS<=0.9]` | #6363, #6428 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6413 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6364, #6365, #6414 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6522 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6373, #6484 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415, #6426 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6381 `Si <- (Al<=0, Ca<=1, ID<=4, K<=0.3, Na<=0.7) [RHS<=0.9]` | #6387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6393 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0, Na<=0.3) [RHS<=0.9]` | #6420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6555 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6411, #6454, #6456, #6468, #6489, #6505 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6417 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6421 `Si <- (Al<=0, ID<=8, K<=0.4, Mg<=0.6, Na<=0.5) [RHS<=0.9]` | #6439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6472 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #6422, #6480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6446 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #6447, #6494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6451 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #6465 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6452 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6466 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6471, #6561 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6479 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=1.1) [RHS<=0.9]` | #6562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6528 `Si <- (Al<=0.3, Ba<=0, Ca<=1, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6574, #6589, #6590, #6598, #6651, #6731, #6778 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6626 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6594, #6601, #6869 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6877 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #6623 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6748 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #6624, #6631, #6632, #6635, #6649, #6720, #6724, #6725, #6726, #6780, #6781, #6782, #6783, #6785, #6787, #6791, #6792, #6793, #6794, #6799, #6801, #6802, #6803, #6805, #6811, #6830, #6831, #6833, #6842, #6844, #6851 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6625 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6627, #6628, #6691, #6723, #6770, #6835 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6708 `Si <- (Al<=0.1, ID<=4, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6629, #6668, #6702 | sbilanciata × 3 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6796, #6839 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6633 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6694, #6882 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6746 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.6) [RHS<=0.8]` | #6658, #6665, #6666, #6875, #6876, #6880 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6659 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #6678, #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6672 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #6700, #6751 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6836 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6739 `Si <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=0.8]` | #6695, #6697, #6704, #6710, #6743, #6747, #6749, #6750 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #6738 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #6696, #6740 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6699, #6707, #6744, #6874 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6705, #6734, #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6722 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6829 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6727 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6798 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6868, #6872 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6797 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #6840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6887 `Si <- (Al<=0.1, ID<=12, Na<=0) [RHS<=0.7]` | #6910, #6912, #6944, #6951, #6959, #6961, #6974, #6975 | condizione ridondante × 8 |
| RHS=Si, soglia 0.7 | #6888 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6890, #6895, #6898, #6899, #6900, #6901, #6902, #6903, #6904, #6905, #6907, #6911, #6920, #6921, #6924, #6927, #6928, #6934, #6935, #6936, #6939, #6940, #6946, #6948, #6949, #6952, #6962, #6963, #6964, #6965, #6966, #6968, #6969 | condizione ridondante × 33 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6926 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6957 `Si <- (Al<=0, Ca<=1, ID<=1, Na<=0.9) [RHS<=0.7]` | #6972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6985, #6988, #6990, #6996, #6997, #7000, #7019, #7022, #7027, #7041, #7042, #7044 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #6994, #6998, #7002, #7004, #7009, #7011, #7012, #7013, #7015, #7018, #7020, #7021, #7026, #7030, #7031, #7032, #7034, #7035, #7040, #7046 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.6 | #7045 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7074 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.1, Na<=0) [RHS<=0.5]` | #7062, #7063, #7076, #7091, #7105, #7109, #7114, #7115, #7121, #7127, #7134, #7138, #7140 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=Si, soglia 0.5 | #7088 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #7070, #7072, #7073, #7082, #7084, #7089, #7097, #7099, #7100, #7101, #7102, #7108, #7110, #7112, #7116, #7117, #7119, #7120, #7128, #7129, #7142, #7152, #7154 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7118 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.5]` | #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7292, #7303 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7279 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7260, #7264, #7275 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7258 `K <- (Al<=0.3, Ca<=1, Si<=1.2) [RHS<=1.2]` | #7267 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7261 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7273, #7274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7263, #7290, #7293, #7294 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7268, #7269 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7288, #7299, #7300 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7296 `K <- (Al<=0.8, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=1.2]` | #7297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7308 `K <- (Al<=0.2, Na<=1.2, Si<=0) [RHS<=1.1]` | #7315, #7327 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7313 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.8) [RHS<=1.1]` | #7377 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7314 `K <- (Ca<=2, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7333, #7401 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7317, #7318, #7319, #7337, #7338, #7354, #7419 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7320 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7321, #7345, #7390, #7391 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7325 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=1.2, Type<=1) [RHS<=1.1]` | #7322, #7323, #7324, #7376 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7384, #7385 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7426 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7331, #7428 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7421 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7336 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7340, #7404, #7425, #7429 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7342, #7366, #7369, #7370, #7389 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #7344 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=1.1]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7350, #7398, #7400 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7349 `K <- (Al<=0.4, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7351, #7383 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7372 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7392 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7474, #7500, #7516, #7548, #7578 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 1 | #7454 `K <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1]` | #7435, #7520, #7530, #7532, #7535, #7546, #7569 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7587 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7437, #7464, #7477, #7524, #7541 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7536, #7556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7440, #7443, #7470, #7537 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7561 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=4) [RHS<=1]` | #7444, #7482, #7494, #7563 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7448, #7499, #7514 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7479 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7574, #7581, #7592 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7452, #7579, #7580 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7531 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.2, Si<=0.6) [RHS<=1]` | #7455, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7555, #7557 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7476, #7501, #7566, #7567 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7480 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7483 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7488, #7490, #7529, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1 | #7503 `K <- (Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7518, #7576 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7498 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1, Type<=1) [RHS<=1]` | #7565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7575 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7515 `K <- (Al<=0.9, Ba<=0, ID<=12, Mg<=1.2, Na<=1.1) [RHS<=1]` | #7517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7540 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=1]` | #7542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7564 `K <- (Al<=0.3, Ca<=1, Si<=1.2, Type<=4) [RHS<=1]` | #7571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7583 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #7568 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577, #7584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7672 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=1.2, Si<=1.2) [RHS<=0.9]` | #7596, #7635, #7643, #7645, #7726 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7597, #7628, #7673, #7697, #7698, #7699 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7639 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7601 `K <- (Al<=1.2, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #7748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7715 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #7602, #7654, #7687, #7717, #7736, #7743 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7607, #7608, #7609, #7610, #7612, #7614, #7638, #7640, #7655, #7686, #7688, #7713, #7714, #7739, #7741, #7744 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7664 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7657 `K <- (Al<=1.2, Ca<=1, Mg<=1.2, Si<=0.5) [RHS<=0.9]` | #7613, #7712, #7718, #7721, #7723, #7727, #7732, #7738 | sbilanciata × 8 |
| RHS=K, soglia 0.9 | #7737 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.9]` | #7615, #7617, #7624, #7636, #7637, #7755, #7756 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7661, #7662, #7685, #7700, #7734, #7735 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7627 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.2, Type<=0) [RHS<=0.9]` | #7619, #7625, #7676 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7620, #7626, #7710, #7751 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7706 `K <- (Ca<=0, Na<=0.8, Type<=3) [RHS<=0.9]` | #7622, #7623, #7692, #7707, #7746, #7754 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7630, #7668, #7696 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7689, #7752 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7634, #7641, #7652, #7653 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7671, #7701 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7646 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #7648, #7680 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7647 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=0.9]` | #7681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7704, #7705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7656 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7719, #7722, #7730, #7731 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7691 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7663, #7720 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7670 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7682 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #7678, #7702 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7679 `K <- (Al<=1.2, Ba<=0, Ca<=2, Mg<=1.2, Na<=0.1) [RHS<=0.9]` | #7694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7690 `K <- (Ca<=1, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749, #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7958 `K <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=0.8]` | #7760, #7762 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7761, #7784, #7787, #7800, #7829, #7888, #7893, #7957, #7969, #7996 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7980, #8078 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7894, #7934, #7966, #8000, #8003 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7869, #7870, #7871, #7874 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7812, #7843, #7918, #7985, #8045 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7781, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7838 `K <- (Ba<=0, Ca<=2, ID<=12, Si<=0.6) [RHS<=0.8]` | #7774, #7920, #8062, #8063, #8093, #8098 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7776, #7831, #7832, #7833, #7875 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7779 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8118, #8134 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7865, #7904 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7786 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7788 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #7998, #8074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7890 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.1, Type<=5) [RHS<=0.8]` | #7789, #8004 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7900 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #7790, #7830, #7889 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7978, #7979, #7984, #8001, #8002, #8009 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8150 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7805, #7973, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8104 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #7807, #7810, #8143 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #8106, #8122, #8145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #7809, #7917 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988, #7990 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #7953, #8084, #8102 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7956 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7835 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.2, Type<=0) [RHS<=0.8]` | #7820, #7821, #7995 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7825 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=1, Type<=0) [RHS<=0.8]` | #7827, #7992 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7826, #7898, #7963, #7993, #8015, #8069, #8070 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7967 `K <- (Al<=1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #7828, #7965, #7968, #7975 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7836, #8028, #8039 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7837 `K <- (Ba<=1, Ca<=1, ID<=12, Si<=0.9) [RHS<=0.8]` | #8119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #8095 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7847 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #7840, #7841, #7853, #7912, #7915, #8091, #8096, #8131 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8060, #8061 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7850 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #7879, #8055, #8114, #8158 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7854, #7945, #8040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7905, #8090 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7860 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861, #7862, #7928, #7939, #8043, #8133 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #8094 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7881 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=0.6, Type<=4) [RHS<=0.8]` | #8013, #8073 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7882 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=0.8]` | #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7994 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=1, Type<=1) [RHS<=0.8]` | #7885, #7964, #8016, #8017, #8067 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7886 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.1, Type<=1) [RHS<=0.8]` | #8008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8006 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7892, #7959 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7895 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #8014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7896 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #8010, #8012 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7897 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #7899, #7962, #8068, #8071 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7914 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=0.8, Type<=1) [RHS<=0.8]` | #7913, #7919, #7986, #8046, #8049, #8051, #8092, #8097 | sbilanciata × 8 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7924 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2) [RHS<=0.8]` | #7925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7960, #7999, #8072 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7936 `K <- (Ba<=1, Mg<=0.1, Na<=1.1, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8123, #8124 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7961 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #8083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7976 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1, Si<=1.2) [RHS<=0.8]` | #8007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8107, #8108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8021, #8105, #8121, #8144 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8024 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #8025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8026 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Si<=1.2, Type<=3) [RHS<=0.8]` | #8027, #8033 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8047 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=10, Na<=1.2) [RHS<=0.8]` | #8048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8128 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #8050 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #8139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8159 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8244, #8619, #8705, #8706 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8160, #8162, #8303, #8304, #8396, #8556 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8161 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #8557 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169, #8555, #8558 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8235, #8381, #8574 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166, #8236, #8301, #8385, #8391, #8472, #8655 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8346, #8469, #8659 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8177 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8347, #8451, #8468, #8477, #8561, #8660 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8263, #8294 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8292, #8362, #8459, #8460, #8567, #8658, #8734 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8184, #8192, #8360, #8456, #8618, #8656, #8733 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8264, #8296, #8455, #8612, #8713 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8187 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8189, #8213, #8461 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8467 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8661 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8281, #8282, #8597, #8600, #8604 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8636 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8398, #8598 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8197 `K <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=0.7]` | #8238, #8367 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8563 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.2, Na<=1.1) [RHS<=0.7]` | #8209, #8212, #8566 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8211, #8224, #8407, #8431, #8438, #8475, #8564, #8617, #8735 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8499 `K <- (Ba<=0, ID<=2, Si<=1.2, Type<=0) [RHS<=0.7]` | #8214, #8223, #8298, #8458, #8494, #8565, #8728, #8751 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8307 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #8215, #8650 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8737 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #8216, #8349, #8533, #8601, #8634, #8662 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8483, #8536, #8677, #8711 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8474, #8492, #8493, #8753 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8225 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8383 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=5, Mg<=1.2) [RHS<=0.7]` | #8234, #8382 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8500 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #8239, #8495, #8520, #8667, #8669 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8241 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=1.2, Type<=4) [RHS<=0.7]` | #8701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8628, #8703, #8707 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8243 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #8629 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8246 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #8259, #8404, #8428, #8635, #8637, #8642, #8653, #8715 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8450, #8639, #8709 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8748 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8449, #8749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8697, #8746 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8253 `K <- (Ca<=1, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8640, #8710 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8254 `K <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8422 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8698 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.9, Type<=1) [RHS<=0.7]` | #8258, #8747 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8610, #8643, #8688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8320, #8448, #8510, #8527, #8608, #8722 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8543 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.7]` | #8272, #8302, #8544, #8550, #8573, #8602, #8607 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8273, #8524, #8541, #8552, #8553 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8596, #8632 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8277, #8285, #8484, #8766 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8411, #8421, #8699, #8700 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8279 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=1.2, Si<=0.3, Type<=3) [RHS<=0.7]` | #8513, #8630, #8631 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8323 `K <- (Al<=0.2, Ca<=0, Na<=0.8, Si<=1.2) [RHS<=0.7]` | #8280, #8283, #8529, #8580, #8583, #8761 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8623 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8364, #8365, #8517 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393, #8473, #8613 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8684 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8314, #8374, #8644 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8321, #8692 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8402, #8436 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8694 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #8336, #8355, #8665, #8718 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8337, #8338, #8340 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8356, #8415, #8663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8466, #8657 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8515 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Type<=0) [RHS<=0.7]` | #8366 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8690 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #8369 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8689 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #8370 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8401 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.1, Type<=4) [RHS<=0.7]` | #8372, #8767, #8768 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8373 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8375 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8685 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #8376, #8540 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8681 `K <- (Al<=0.4, Ba<=0, Na<=0.2, Si<=0.2) [RHS<=0.7]` | #8377 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8379 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8621 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #8387, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8392 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #8442, #8569 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8427 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8409, #8675 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8417 `K <- (Al<=1, Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8418, #8560 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8426, #8674 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8439 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #8479, #8752 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8445, #8646 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8452 `K <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #8476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8453 `K <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #8478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8454 `K <- (Al<=0.8, ID<=6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8457 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=0.7]` | #8462, #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8546 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8588 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8551, #8673, #8769 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8745 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #8487, #8740, #8764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8648, #8687, #8723, #8725 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8514 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8518 `K <- (Al<=1, Ba<=0, Ca<=2, ID<=6, Type<=0) [RHS<=0.7]` | #8668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8523 `K <- (Ba<=0, Ca<=5, Mg<=0.2, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #8526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8595 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8670, #8671, #8672 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8539 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8584 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8587 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #8590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8676, #8762 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8633 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5, Type<=3) [RHS<=0.7]` | #8765 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9529 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #8988, #9695 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8911, #8912, #8954, #8964, #9033, #9039, #9043, #9173, #9188, #9276, #9277, #9425, #9502, #9558, #9655, #9656, #9663, #9670, #9671, #9672, #9676, #9682 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8778 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8785, #9047, #9100, #9537 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8920, #9037, #9128, #9334, #9669 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9131 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #8969, #9187, #9189, #9504 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9518 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8788 `K <- (Al<=0.8, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9225, #9235, #9245 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8789 `K <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8900 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8901, #8902 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8791 `K <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #8792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8793 `K <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9056 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8795 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8803, #9012, #9058, #9063 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9366 `K <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #9223 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8799 `K <- (Al<=0.8, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9218, #9369 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8801 `K <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #8802, #9061 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9544 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9, Type<=0) [RHS<=0.6]` | #8804, #9546 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9402 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=0.6]` | #8806, #8972, #8974, #9409 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8807 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.2) [RHS<=0.6]` | #8837, #8875, #8878, #9407, #9493, #9494, #9589 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8811 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8882, #8887, #9099, #9269, #9511, #9535, #9536 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8813 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8886, #9273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8820, #8824, #8938, #9390, #9457, #9559 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8833, #8835, #8861, #8995, #8998, #9209, #9210, #9214, #9373, #9381, #9514, #9520 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #9213, #9621 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8818 `K <- (Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #9583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8898, #8940, #8994, #9007, #9456 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9095, #9115, #9447, #9585, #9699 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8825 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #8827, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9203 `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #8828, #8857, #8859, #8860, #9204, #9371, #9372, #9374, #9383, #9398, #9400, #9401, #9560 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8992, #9205 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8830 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8831, #8832, #8834, #9202, #9212, #9378, #9379, #9380, #9562 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9384 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=1.2, Na<=1.1) [RHS<=0.6]` | #8836, #9296, #9370, #9466 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8838 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9120 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9442 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #8842, #9707 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8845 `K <- (Ca<=1, ID<=1, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #9577, #9605 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8847 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.2) [RHS<=0.6]` | #8846, #9161, #9566, #9578 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8849 `K <- (Ca<=1, ID<=4, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9050, #9084, #9625 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8893, #9006, #9386, #9388, #9459, #9690 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9705 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #8856, #9091 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8858 `K <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #9399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #8864, #8865, #8960, #8980, #9182, #9186, #9405, #9418, #9419, #9420, #9421, #9426, #9443, #9488, #9489, #9490, #9622 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8958 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #8871, #9689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #8876 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8877 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=0.6]` | #8879, #8881 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9003 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #9465, #9467, #9474 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9687 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8890, #9389, #9454 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8891 `K <- (Al<=0.5, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.6]` | #9200, #9385 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8907 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #8908, #8915, #8937, #8961, #8970, #8977, #8981, #9127, #9136, #9282, #9287, #9406, #9413, #9491, #9492, #9495, #9497, #9498, #9499, #9501, #9567, #9568, #9569, #9570, #9571, #9572, #9573, #9574, #9597, #9598, #9615, #9617, #9618, #9619, #9623, #9624 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8909, #8936, #9408, #9412, #9452, #9587 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8935, #9019, #9450, #9547, #9548, #9639 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9347, #9638 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9503 `K <- (Ca<=2, Na<=0.1, Si<=0.4, Type<=4) [RHS<=0.6]` | #8919, #9038, #9177 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8921, #9281, #9664 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #9630 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8928 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9635 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=0.6]` | #8930, #8934, #9634 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8932 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #9556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8939 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #9207, #9208, #9222, #9455, #9458, #9563 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #9113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9433 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9122 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #8955, #9481, #9485, #9525, #9527 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8956, #9482, #9483, #9524 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #9119, #9523 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9176, #9551, #9554 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8967 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #9311, #9312, #9314, #9348, #9350 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8971 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9145, #9146, #9170, #9550, #9557 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8973 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #9438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8987 `K <- (Al<=0.5, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8996, #9227, #9293, #9602, #9610 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #9002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9355 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #9009, #9011, #9152, #9285, #9356, #9629 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9010, #9162, #9286, #9357 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9110 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.6]` | #9013, #9014, #9023, #9109, #9508 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9018 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9016, #9303, #9304, #9441 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9439 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Si<=1, Type<=3) [RHS<=0.6]` | #9017, #9302 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9069 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #9035, #9657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9036, #9101, #9168 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9040, #9074, #9333, #9650, #9683 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9335, #9540, #9652 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9108, #9429, #9665 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9055 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066, #9067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174, #9649 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9075, #9159, #9359, #9580 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9542, #9581 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9362 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9096, #9517 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9360, #9364 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9164 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9376 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9097, #9215, #9469, #9516 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9513 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #9103 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9106, #9322 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9117 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #9484 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9309 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9123, #9440 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #9600 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9140, #9528 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9143 `K <- (Al<=0.6, Ca<=3, Mg<=0.7, Na<=0.2, Si<=0.3, Type<=4) [RHS<=0.6]` | #9141, #9530 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9172 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9142 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9144 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=5) [RHS<=0.6]` | #9531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9148, #9149, #9532, #9533 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9329 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9150, #9326, #9534, #9644, #9647 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9155 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9154, #9358 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9157, #9158, #9160, #9561, #9608, #9627, #9628 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9169, #9549, #9553 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9178 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #9430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9195 `K <- (Al<=0.2, Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9349 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9197 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9211 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9382, #9468, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9522 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9686 `K <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9247 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9267 `K <- (Ba<=0, Mg<=1, Na<=1.1, Si<=0) [RHS<=0.6]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9307, #9316, #9394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #9404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9340 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9299, #9444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9301 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9330 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9411 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #9593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9434 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #9437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9451 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #9462 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9688 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9519 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9601 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9733, #9801, #9832, #9848, #9849, #9953, #9954, #9969 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9732 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #9713, #9714, #9716, #9766, #9782, #9786, #9800, #9823, #9824, #9884, #9889, #9973, #9975 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9931 `K <- (Ba<=0, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9721, #9744, #9754, #9807, #9900, #9905 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9925, #9936 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #9928 `K <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9723, #9845 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9868, #9896, #9918, #9922, #9940 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9745, #9772, #9899, #9902, #9930 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9755, #9834, #9912 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9779 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #9888, #9919, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9815 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=8, Na<=0.2) [RHS<=0.5]` | #9838, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9866, #9887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9956 `K <- (Al<=0.1, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #9840, #9913 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9858 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9843, #9924, #9935, #9959 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10035 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10038 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #10073, #10110, #10127, #10141, #10145, #10148, #10149 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.3 | #10306 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10183, #10193, #10211, #10298 | condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10186, #10192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10198 `K <- (Al<=0, Ba<=0, ID<=12, Mg<=0, Type<=0) [RHS<=0.3]` | #10218, #10231, #10235 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10210, #10300, #10319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10518, #10525, #10537, #10550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10491 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #10414, #10417, #10450, #10455, #10456, #10482, #10485, #10504, #10512 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #10749 `Ca <- (RI<=1.2) [RHS<=11]` | #10748, #10750, #10751, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10756, #10757, #10758 | sbilanciata × 3 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10760, #10763, #10767, #10768, #10770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10774, #10785, #10787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10796 `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2) [RHS<=7]` | #10824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811, #10821, #10837, #10838, #10839 | condizione ridondante × 5 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10840 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10899 `Ca <- (ID<=4, Na<=1.2) [RHS<=6]` | #10909, #10988 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10958 `Ca <- (Al<=0.1, K<=0.3, Na<=1.1) [RHS<=6]` | #10961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11010, #11098 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11012, #11157, #11259, #11260 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11141, #11158 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11016 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11032 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11177, #11239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11094, #11145, #11147, #11171, #11175, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11035 `Ca <- (Al<=0.2, Ba<=2, Mg<=1.2, Type<=4) [RHS<=5]` | #11096, #11288 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11086 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11088 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #11159 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11250 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #11090 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139, #11255 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11218, #11265 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11202 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=5]` | #11146, #11266 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11161 `Ca <- (K<=0.2, Mg<=1.2, Type<=3) [RHS<=5]` | #11205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11176 `Ca <- (Al<=1.2, Mg<=1.2, Type<=0) [RHS<=5]` | #11162, #11163, #11164, #11169 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11168 `Ca <- (Al<=1.2, ID<=12, Mg<=1.2, Type<=0) [RHS<=5]` | #11270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11241 `Ca <- (Al<=0.1, Na<=0.1) [RHS<=5]` | #11209 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11294 `Ca <- (Al<=0.1, ID<=11, Na<=0.1) [RHS<=4]` | #11365 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11472 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11322 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11376, #11464 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | #11373, #11433, #11435, #11443, #11481, #11492, #11496 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11378 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11532, #11534, #11562 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11392 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11533 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11437 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #11438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11560, #11567 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11460 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #11462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11493, #11550, #11565, #11566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11600 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #11601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11796 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11616, #12246 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11905, #11967, #11982, #12352, #12359, #12433 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12360 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11914, #11962, #12217, #12222, #12248 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11622 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #11909, #12256 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11624, #11908, #12253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11625 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #11989, #12227 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11663, #12216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11780 `Ca <- (Al<=1.2, ID<=1, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11782 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #12108, #12166 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #11784, #12056, #12109, #12236 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #11790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12057 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=1.1) [RHS<=3]` | #11786, #11792, #11793, #12054, #12055, #12058, #12110, #12113, #12115, #12235, #12237, #12238 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #12111, #12303 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794, #12112, #12114 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11807 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #12042, #12305 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12353 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #11888, #11889, #12239, #12240, #12351, #12370, #12371 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11890 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #11892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12249 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11893 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #12261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11894, #12242 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11896 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11895, #11911, #11915, #12254, #12258 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11897, #11902, #11906, #11992, #12245, #12262, #12373, #12436, #12440 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11903 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=3]` | #11898, #11899, #11907, #12255, #12263, #12437, #12446 | sbilanciata × 7 |
| RHS=Ca, soglia 3 | #11900 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.2, Type<=4) [RHS<=3]` | #12438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12365 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #11901, #11977, #12355, #12364, #12439 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11966 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #11904, #11968, #12434 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11910 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #12257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11912, #12445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11913 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #12435, #12447 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #11960, #12221 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11961 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12218, #12260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11973, #12441, #12442, #12443 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11978 `Ca <- (Al<=0.3, K<=1.1, Mg<=0.6, Na<=0.9) [RHS<=3]` | #12247 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12226 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=3]` | #11985, #12444 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12354 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12264, #12448 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12298 `Ca <- (ID<=12, Mg<=0.2, Na<=0.2) [RHS<=3]` | #12161, #12301 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12304 `Ca <- (Al<=1.2, ID<=12, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #12167, #12168 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12219 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.2, Type<=2) [RHS<=3]` | #12225, #12243, #12251, #12252 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12241 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=0.7, Type<=2) [RHS<=3]` | #12244, #12372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #12530, #13201, #13925, #14003 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13214, #13783 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12533, #13317, #13898, #13905 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12536, #12812, #13439 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #13219 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13325 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #13212, #13222, #13637, #13785, #13792, #13907 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13445 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #12553, #12555, #12560, #13689, #13733, #13745, #13778 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13448, #13556, #13687, #13698, #13705, #13711, #13744, #13810 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12556 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=2]` | #13625, #13815 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12557 `Ca <- (ID<=12, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #13807, #13813 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12558 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=2]` | #13694, #13750 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12559 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #12563, #12564, #13701, #13703, #13704, #13746, #13753 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12561, #12805, #13441, #13446, #13552, #13559, #13688, #13693, #13707, #13809 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13577, #13603, #13609, #13612, #13695, #13696, #13697, #14017, #14018 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12792 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #12793, #12795, #13197, #13204, #13216, #13338, #13432, #13534, #13681, #13740, #14011 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #12796 `Ca <- (Al<=0, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=2]` | #14016 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13429, #13430, #13535, #13683, #13738 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12811, #12813, #12814, #13431, #13536, #13548, #13560, #13684, #13739 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13537, #13685 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #13546, #13700, #13808 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13549, #13550, #13702, #13706 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12803 `Ca <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=1) [RHS<=2]` | #12804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12807, #13547, #13553, #13554, #13708, #13709 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #12808, #13544, #13555, #13710, #13715, #13716, #13811, #13814 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13447, #13545, #13557, #13699, #13748, #13749 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13755 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #13199, #13774 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13202, #13927, #13997, #14002 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13205, #13220, #13771 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #13207, #13916, #13921, #13996 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13208, #13920 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13775 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13789 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13776, #13788 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13211, #13326, #13900, #14004 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13217 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #14012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13218, #13628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #13221 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13273, #13276, #14013 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13271, #13993, #13994 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13766, #13915, #13999, #14000 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13275, #13315, #13329, #13770, #13781, #13786, #13913, #14001 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13319, #13760, #13761, #14008 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13322, #13759 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13629, #13633, #13765, #13767, #14006 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541, #13614, #13616 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13714 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13443 `Ca <- (ID<=3, K<=0.6, Mg<=1.2, Na<=1) [RHS<=2]` | #13542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13551, #13751 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13682, #13691, #13692, #13741, #13742, #13747 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13712, #13752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #14020 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13914, #13918, #13995 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13917, #13919, #13922 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13758 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #13634, #13762, #13772 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13635 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #13756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13636 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #13777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13757, #13780 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13731 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=2]` | #13911 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #13790 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13763 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13773 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13779, #13782 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13923 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.3, Na<=1, Type<=2) [RHS<=2]` | #13924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15706, #15815, #15816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15582, #15814 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14194, #15547 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #14199 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15341, #15342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14201 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #15500 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14273 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14533, #14535, #15335, #15433, #15435, #15438, #15564, #15565, #15577 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15437, #15599 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15134 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #15348, #15428, #15562, #15576 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #15347, #15558, #15560, #15561 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #15424, #15454, #15617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15436 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #15501 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15544 `Ca <- (Al<=0, ID<=12, K<=1.2, Mg<=0.6, Na<=1.2) [RHS<=1]` | #15546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #15571, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15587, #15703, #15705, #15798, #15799, #15809, #15811 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #15804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16500, #16501, #16502, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16837 `Ba <- (ID<=12, Na<=1.2, Si<=1.2) [RHS<=2]` | #16505, #16741 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16546 `Ba <- (Al<=0.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16506, #16532 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16507 `Ba <- (Al<=0.5, Na<=1, Si<=0) [RHS<=2]` | #16545, #16619 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16508, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16509 `Ba <- (Al<=0, Na<=1.2, Si<=0.7) [RHS<=2]` | #16529, #16533, #16547, #16599, #16638, #16657, #16679, #16774, #16793, #16826, #16829 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16511 `Ba <- (Al<=0.7, Na<=0, Si<=1.2) [RHS<=2]` | #16669, #16834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16746 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.2) [RHS<=2]` | #16515, #16519, #16520, #16521, #16523, #16593, #16636, #16644, #16645, #16684, #16719, #16764, #16767, #16769, #16790, #16792, #16798, #16810, #16827, #16830 | condizione ridondante × 15; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16524, #16748 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16612, #16643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16550, #16575, #16627, #16642, #16646, #16647, #16710, #16749, #16754, #16782, #16807, #16808, #16811 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16594, #16633, #16635, #16637, #16651, #16705, #16712, #16753, #16784, #16787 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16543, #16544, #16548, #16616, #16628, #16715, #16751, #16840 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16549, #16557, #16577, #16582, #16601, #16606, #16617, #16620, #16706, #16721, #16724, #16730, #16731, #16752, #16755, #16777, #16781, #16786, #16820, #16839 | condizione ridondante × 15; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16554, #16563, #16576, #16607, #16623, #16655, #16750, #16785 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16553, #16565, #16653, #16664, #16680, #16707, #16709, #16813 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #16778 `Ba <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16555, #16581, #16621, #16632, #16654, #16658, #16685, #16689, #16722, #16762, #16763, #16805, #16825, #16831 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16559, #16562, #16723, #16725, #16726 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16564, #16570, #16578, #16624, #16660, #16661, #16698, #16699, #16702, #16708, #16732, #16772, #16776 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16566, #16625, #16697 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16569, #16579, #16600, #16605, #16631, #16672, #16700, #16714, #16728 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16675 `Ba <- (Al<=0.7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16572, #16580, #16716 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16796, #16847 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630, #16701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16589, #16693, #16695 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16650, #16771 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16595, #16597 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16756 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2) [RHS<=2]` | #16598, #16659, #16662, #16678, #16720, #16768, #16791, #16809, #16851 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16608, #16656, #16788, #16819, #16852 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16618 `Ba <- (K<=0.6, Na<=1.2, Si<=0.5) [RHS<=2]` | #16841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16649, #16745, #16783, #16821 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16759 `Ba <- (ID<=12, K<=0.5, Na<=0.6) [RHS<=2]` | #16663 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16677, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16733 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16794, #16795 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17427 `Ba <- (ID<=1, K<=1.2, Na<=0.6) [RHS<=1]` | #16857, #17409, #17486 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16858, #16990, #17228, #17578 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16860, #16883, #16899, #16939, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464, #17492 | condizione ridondante × 15 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17065, #17235, #17240, #17305 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17247 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #16864, #16929 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17073 `Ba <- (Ca<=2, ID<=12, Na<=0.1, Si<=1.2) [RHS<=1]` | #16865, #16879, #16934, #16963, #16968, #17060, #17250, #17252, #17281, #17341, #17395 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #16866, #16935, #16981 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16869 `Ba <- (Al<=0.7, ID<=12, K<=0.5, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #17526 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16868 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17153, #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17147, #17214, #17294, #17319, #17322, #17508 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17285 `Ba <- (Ca<=2, ID<=11, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #17059, #17072 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #16881, #16882, #16954, #16955, #17052, #17229, #17234, #17284, #17303, #17454, #17487, #17545 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16885, #16886, #16887, #16907, #16927, #16972, #16992, #17025, #17027, #17029, #17030, #17032, #17033, #17034, #17035, #17037, #17039, #17043, #17056, #17057, #17074, #17075, #17076, #17095, #17096, #17116, #17118, #17119, #17120, #17121, #17122, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17160, #17161, #17162, #17163, #17164, #17165, #17166, #17167, #17168, #17169, #17170, #17171, #17173, #17174, #17176, #17178, #17179, #17180, #17181, #17182, #17194, #17195, #17196, #17198, #17199, #17259, #17260, #17261, #17266, #17267, #17268, #17278, #17300, #17325, #17345, #17358, #17359, #17360, #17361, #17362, #17363, #17364, #17365, #17366, #17367, #17368, #17369, #17370, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17421, #17445, #17446, #17447, #17452, #17457, #17458, #17465, #17466, #17467, #17470, #17472, #17477, #17497, #17516, #17520, #17561, #17562, #17579 | condizione ridondante × 106; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16888, #16936, #16988, #17273, #17531, #17532 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16894 `Ba <- (Al<=0, Na<=0.4, Type<=0) [RHS<=1]` | #17494 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16895, #16896, #16938, #17495 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17108, #17347, #17419, #17493 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16948 `Ba <- (K<=0.1, Na<=1.2, Type<=0) [RHS<=1]` | #16898, #17014, #17453, #17499, #17500, #17502 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193, #17525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #16903, #17271, #17471, #17552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #16905, #16924, #16941, #16943, #17110, #17135, #17136, #17140, #17185, #17205, #17270, #17315, #17381, #17469 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #16944, #16973, #17004, #17021, #17145, #17183, #17184, #17213, #17215, #17317, #17318, #17462, #17589 | condizione ridondante × 15 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #17010 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17209 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #16909, #16914, #17112, #17113, #17490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17045, #17046, #17212, #17507 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17006, #17011, #17044, #17314, #17320 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16922 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #16921, #16942, #16945, #17003, #17008, #17197, #17269, #17308, #17311, #17321, #17481, #17553, #17554 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17009, #17435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17002, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17062, #17264, #17488, #17538 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16976, #16982, #17535, #17539, #17541 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064, #17231, #17253, #17401 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17543 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17391, #17544 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17224 `Ba <- (Al<=1.2, Ca<=2, ID<=4, Na<=0.5) [RHS<=1]` | #16953, #17068, #17225, #17226 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #16956, #17230, #17455 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16957 `Ba <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390, #17393 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17243 `Ba <- (Al<=0.2, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1]` | #16958, #17337 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245, #17338, #17396 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16960, #17058, #17188, #17274, #17340, #17384, #17392, #17394, #17546 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17219 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #16961, #16962, #17246, #17339 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16984 `Ba <- (Al<=0.9, ID<=10, K<=1.2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16985, #16986, #17191, #17192, #17388 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16991, #16995, #17254, #17262, #17351, #17479 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17189, #17431, #17489, #17542 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17071, #17239, #17275, #17536, #17537 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17237 `Ba <- (Al<=0.4, ID<=10, Na<=0.7, Si<=0.9) [RHS<=1]` | #16996, #16998 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17000 `Ba <- (Al<=1.2, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #17001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17343, #17418 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #17020 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17460 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #17023, #17207, #17353, #17413, #17441, #17442, #17496, #17517 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047, #17051 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17063, #17150, #17152, #17257, #17306, #17480 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17386 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #17091, #17334, #17510 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17111, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17295 `Ba <- (ID<=12, K<=1.2, Si<=0.1) [RHS<=1]` | #17094, #17400 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17109 `Ba <- (Al<=0.8, Na<=0.6, Si<=0, Type<=4) [RHS<=1]` | #17333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115, #17568 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17141, #17313, #17422, #17565 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17272 `Ba <- (Al<=0.6, ID<=12, K<=0, Type<=0) [RHS<=1]` | #17148 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #17187, #17211, #17282, #17342, #17530 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17206, #17309, #17440, #17564 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17577 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #17233, #17280, #17299, #17428, #17576 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #17241 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17256, #17524 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #17547, #17548 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17485 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #17298, #17484 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17398 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17475 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #17410, #17429 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17511 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17512 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #17523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17528 `Ba <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0.5) [RHS<=1]` | #17527, #17533, #17551 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17592 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #17636, #17657, #17678 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17597 `Ba <- (Al<=0.6, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17596, #17612, #17690, #17693, #17696, #17788, #17805 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17870 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #17598, #17667, #17672, #17695, #17732, #17734, #17787 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #17730 `Ba <- (Al<=0.2, Ca<=1, ID<=8, Na<=0.8, Si<=0.1) [RHS<=0]` | #17599, #17665, #17666, #17668, #17670, #17694, #17731, #17733, #17735, #17786, #17855, #17856 | sbilanciata × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17600 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #17783, #17842, #17852 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17621, #17723, #17837 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17608 `Ba <- (ID<=2, K<=1.2, Si<=0) [RHS<=0]` | #17653, #17654, #17655, #17752, #17762, #17865 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17617 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #17610, #17639, #17658, #17669, #17679, #17682, #17683, #17702, #17713, #17808, #17890 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17744, #17746, #17747, #17755, #17759 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17775, #17776 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17624, #17684, #17685, #17714, #17757, #17774, #17778, #17886 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17618 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #17715, #17779, #17818, #17840 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17687, #17707, #17781, #17834, #17841, #17853 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17622 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #17722 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17797 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17833 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #17688, #17854 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17689 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0]` | #17692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17766 `Ba <- (Al<=0.2, Mg<=1.2, Si<=0, Type<=1) [RHS<=0]` | #17729 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17857 `Ba <- (Al<=0.1, ID<=12, Na<=0.1, Si<=0.6) [RHS<=0]` | #17736, #17798 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17810 `Ba <- (Al<=0.3, ID<=2, K<=1.2, Si<=0.1) [RHS<=0]` | #17868, #17883 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17900 `Fe <- (Type<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17898 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #18017 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18102 `Fe <- (ID<=5, K<=1.2, Na<=0.3) [RHS<=0]` | #17905, #18164 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #17944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #18153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18152 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #17996 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17916 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #18035, #18167 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113, #18140 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17967, #17980, #18004, #18036 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #18131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #18132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18021 `Fe <- (Al<=0.2, K<=0.6, Si<=1.2, Type<=2) [RHS<=0]` | #17921, #18005, #18020 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18047, #18093, #18095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17927 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #18043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18051 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #17931, #17956, #17957, #17969, #17970, #17971, #18050, #18085, #18086, #18103, #18124, #18126, #18128, #18173 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18150 `Fe <- (Ca<=0, Na<=0, Si<=1.2) [RHS<=0]` | #17932, #17933, #17937, #17964, #17965, #17977, #17985, #18170 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17935, #17986, #18087 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #17963, #18110, #18116, #18146, #18154 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17943, #18041 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #18059 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #18057 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115, #18136 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17955, #18001, #18006, #18105, #18111 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #17958, #18127, #18172 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972, #18046 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #17960, #18014, #18112, #18123, #18144 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17961 `Fe <- (Al<=0.5, ID<=12, Si<=0.4, Type<=0) [RHS<=0]` | #18023, #18142 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #17962, #18022 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17974 `Fe <- (Al<=0.2, Mg<=1.2, Type<=1) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17976 `Fe <- (K<=0.7, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #17987, #18133, #18134 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #17982, #17991, #18015, #18139 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17984 `Fe <- (Al<=0.7, Ca<=1, K<=0.1, Na<=0.1, Si<=1) [RHS<=0]` | #18033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17988, #18069, #18138 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #17989, #18013, #18097 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18145 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18008 `Fe <- (Al<=0, ID<=12) [RHS<=0]` | #18029, #18100 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #18025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18077 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #18026 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18091 `Fe <- (ID<=4, Mg<=0.7, Na<=1.2) [RHS<=0]` | #18028 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18101 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032, #18099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18044, #18129 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18122, #18143 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18058 `Fe <- (Al<=0, K<=0) [RHS<=0]` | #18151 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #18063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #18135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #18148, #18149 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18166 `Fe <- (ID<=9, Na<=0.3, Si<=1.2) [RHS<=0]` | #18125, #18169 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18157 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18163 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #18165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18183 `Type <- (Fe<=12) [RHS<=6]` | #18177, #18179, #18180, #18181, #18182, #18184 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18195 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18191 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #18196, #18199 | condizione ridondante × 2 |
| RHS=Type, soglia 5 | #18200 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216, #18220 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18345 `Type <- (Ba<=1, ID<=8, Na<=0.3) [RHS<=1]` | #18306, #18307 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18314 `Type <- (Al<=1.2, ID<=3, Na<=0.8) [RHS<=1]` | #18309, #18332 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18329, #18431, #18443, #18455 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18311 `Type <- (Al<=1.2, ID<=8, Na<=0.3) [RHS<=1]` | #18330, #18336, #18350, #18432, #18446 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18313 `Type <- (Al<=1.2, ID<=2, Na<=1.2) [RHS<=1]` | #18328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18321 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #18317, #18417, #18440 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18324 `Type <- (Al<=0.8, Ca<=1, ID<=3) [RHS<=1]` | #18352, #18357 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18371 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18375, #18377, #18378, #18388, #18390, #18395, #18398, #18408 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18394, #18426, #18429 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18339 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #18418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18430 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18457 `Type <- (Ca<=2, ID<=9, Mg<=1.2) [RHS<=1]` | #18348, #18349 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18351 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.7, Si<=1.2) [RHS<=1]` | #18381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18379 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #18353, #18367, #18389 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18391, #18393, #18396 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18447 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #18359, #18438 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18366 `Type <- (ID<=8, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #18368, #18399, #18400, #18401, #18402, #18403 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18380 `Type <- (Al<=1.2, ID<=12, Mg<=1.2) [RHS<=1]` | #18424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18385 `Type <- (ID<=1, K<=1.2) [RHS<=1]` | #18406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18425 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18410 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #18415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18434 `Type <- (Ca<=2, ID<=3, Na<=0.8) [RHS<=1]` | #18454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18449 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #18437, #18439 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18450 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #18451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18629, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18494, #18496, #18497, #18499, #18507, #18510, #18524, #18530, #18534, #18535, #18536, #18539, #18540, #18541, #18542, #18543, #18544, #18545, #18547, #18548, #18549, #18550, #18554, #18555, #18556, #18557, #18564, #18569, #18577, #18579, #18580, #18581, #18584, #18585, #18604, #18605, #18606, #18609, #18614, #18616, #18626, #18627, #18628, #18634, #18644, #18645, #18646, #18647, #18648, #18654, #18655, #18656, #18667, #18670, #18677, #18680, #18694, #18704, #18719, #18722, #18724 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18526, #18631, #18714, #18740 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18464, #18630, #18718, #18741 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18490 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #18467, #18470, #18607 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18587 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #18468, #18493, #18596, #18716 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18485 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #18471, #18491, #18501, #18594, #18597, #18693 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18476, #18477, #18483, #18484, #18500, #18525, #18533, #18598, #18599, #18650, #18690 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18715 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #18478, #18567, #18691 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18486 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #18504, #18600 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18528 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #18508, #18582, #18622, #18659, #18736 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18624, #18689 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18595 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18610 `Type <- (ID<=1, Mg<=1, Na<=0.7) [RHS<=0]` | #18638, #18712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18611 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #18615, #18621, #18643, #18657 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18710 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #18681, #18682, #18721, #18723, #18726, #18727, #18728, #18731 | condizione ridondante × 8 |
| RHS=Type, soglia 0 | #18729 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #18732, #18733 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 17895 | `Fe <- (Si<=1.2) [RHS<=1]` | 993 |
| 17896 | `Fe <- (K<=1.2) [RHS<=1]` | 1267 |

Copertura: Cov(A→B) = 90.79%, Cov(B→A) = 72.07%; il minimo è 72.07%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 13279 regole riduce il termine quadratico di circa **2.0 volte** ((18747/13279)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10393 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_5/soglia_12/rfd_potate_glass_64_5_soglia_12.csv`
