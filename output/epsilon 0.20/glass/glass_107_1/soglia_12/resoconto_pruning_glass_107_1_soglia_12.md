# Potatura semantica delle RFD — glass_107_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_107_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9485 |
| RFD rimosse | 9262 |
| Riduzione | 49.4% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9485 |
| Cluster con più di una RFD | 2744 |
| Cluster da una sola RFD | 6741 |
| RFD con donor set vuoto (non fuse) | 5290 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.91x |

## Lettura del risultato

La riduzione è 49.4% (9262 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2744 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1. Cluster di 8 regole; rappresentante scelta: #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7488 | `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | 5 | 594 | 0.2172 | 0.0266 | sbilanciata (somma distanze 0.2172 contro 0.1655) |
| 7489 | `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | 5 | 602 | 0.1655 | 0.0000 | **rappresentante** |
| 7551 | `K <- (Al<=0.9, Ba<=0, Ca<=5, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | 6 | 570 | 0.1678 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7551 ha 6 attributi LHS contro 5 di #7489, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 53 regole; rappresentante scelta: #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17278 | `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | 3 | 13 | 0.7754 | 0.0000 | **rappresentante** |
| 17325 | `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | 3 | 12 | 0.8364 | 0.0000 | sbilanciata (somma distanze 0.8364 contro 0.7754) |
| 17520 | `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | 3 | 12 | 4.9209 | 0.0833 | sbilanciata (somma distanze 4.9209 contro 0.7754) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17278 ha la somma di distanze minima (0.7754). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17520 (4.9209). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43, #220, #229 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #16 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #124 `Na <- (Al<=0, Ca<=4, ID<=3) [RHS<=1.2]` | #21, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #50 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #22, #23, #24, #25, #31, #32, #93, #95, #108, #112, #115, #120 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #26 `Na <- (Ca<=2, ID<=12, K<=0, Mg<=0, Si<=1.1, Type<=0) [RHS<=1.2]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #65 `Na <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #27, #78 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #58 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #170 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #29, #202 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #141, #206, #225, #260, #281, #282 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #46, #234 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #135, #236 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #131 `Na <- (Ca<=2, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #36, #238 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #38, #55 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #132 `Na <- (Ca<=2, ID<=1, K<=0.1, Si<=1) [RHS<=1.2]` | #39, #243 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #41 `Na <- (Al<=0.9, Ca<=1, ID<=12, K<=0.4, Si<=0.1) [RHS<=1.2]` | #122, #278 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #232 `Na <- (Al<=0.1, ID<=3, K<=0, Si<=1.2) [RHS<=1.2]` | #45, #109, #240, #242 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #47 `Na <- (Al<=0.7, Ca<=4, ID<=12, K<=0.4, Si<=0.1) [RHS<=1.2]` | #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #52 `Na <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1.2]` | #51, #127, #175, #201, #217 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #57 `Na <- (Ca<=0, ID<=3, K<=0.4, Mg<=1.2, Si<=1) [RHS<=1.2]` | #67, #81 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #59 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #82 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #61, #126, #200, #210, #214 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #70, #161, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #72 `Na <- (Al<=0.5, Ca<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #73, #89, #103 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #106 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #79, #80 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #222, #250 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #152 `Na <- (Ca<=2, ID<=2, Si<=0.2) [RHS<=1.2]` | #86, #216, #221 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #276, #290 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #94 `Na <- (Ca<=1, ID<=3, K<=0, Mg<=1.2) [RHS<=1.2]` | #110, #121, #133 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #218 `Na <- (Al<=0.2, ID<=12, Mg<=0, Si<=0.4) [RHS<=1.2]` | #111 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #246 `Na <- (Al<=0.8, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #116 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #245 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #117 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #277 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #148, #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #155, #158, #287 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #168 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #288 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #177 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #212 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #270 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #193, #284, #286, #289 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #223 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=1) [RHS<=1.2]` | #203 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #209, #259, #280 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #256 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #273 `Na <- (Al<=0, K<=0.1, Si<=0.4, Type<=1) [RHS<=1.2]` | #285 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #356 `Na <- (Al<=0.9, Ca<=1, ID<=12, K<=0.3, Si<=0.1) [RHS<=1.1]` | #295, #399 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #296, #345, #361, #400 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #358 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #298, #360, #380, #383, #393 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #373 `Na <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.1]` | #299, #379, #381 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #384 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #326, #336, #386, #396 | condizione ridondante × 9 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #343, #376, #377 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #329, #366, #398 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #337 `Na <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0) [RHS<=1.1]` | #394, #397 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #354 `Na <- (Al<=0.4, Ca<=4, ID<=12, K<=0.4, Si<=0.1) [RHS<=1.1]` | #355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #363 `Na <- (Al<=0.2, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.1]` | #372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #403, #405 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #371, #404 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #410 `Na <- (ID<=12, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #415, #444, #446 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #440 `Na <- (ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #412, #442 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #417 `Na <- (Al<=0.4, ID<=7, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #420, #431, #437, #451, #454 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #470 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #464, #466, #489, #490 | condizione ridondante × 4 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #495, #498 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #494, #497 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #515 `Na <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #552 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #518 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #520, #521, #522, #524, #534, #549 | condizione ridondante × 6 |
| RHS=Na, soglia 0.7 | #580 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=0.1) [RHS<=0.7]` | #564 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #604 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #602, #603, #605, #606, #607, #622, #623 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.6 | #628 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #614 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #646 `Na <- (Al<=0.1, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #649 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #654 `Na <- (Al<=0, Ba<=0, ID<=9, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #709, #734, #748 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #801 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #712, #714, #729, #731, #756, #758, #794 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #755, #757, #759, #797 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #836 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #813, #814, #839 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #833 `Mg <- (Ca<=4, ID<=2, Na<=0.2, Si<=1.1) [RHS<=1.1]` | #863, #867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #894 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #876 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #859, #860, #906 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #870 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #873, #878 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #957, #998, #1014, #1095, #1096, #1098 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #1017, #1021, #1055, #1056 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #943 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1]` | #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #965, #969, #974, #985, #992, #1053 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #987 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097, #1111 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #999 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1009 `Mg <- (Al<=0.1, ID<=1, K<=0.1, Type<=0) [RHS<=1]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1224 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #1125, #1134, #1154, #1156, #1160, #1166, #1183, #1189, #1190, #1232, #1239, #1276, #1277, #1345, #1347, #1375, #1382, #1383, #1391, #1402, #1404, #1408, #1422 | condizione ridondante × 23 |
| RHS=Mg, soglia 0.9 | #1182 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1137, #1139 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1234 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #1165 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1385 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #1167 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1221 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1179 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1203 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1237, #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1217, #1319, #1398, #1423 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1220, #1317, #1339 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1222 `Mg <- (Al<=0.3, ID<=11, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1308, #1318, #1334, #1335, #1336, #1424, #1438, #1440, #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1300, #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1270 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Na<=0.2, Si<=0.1, Type<=1) [RHS<=0.9]` | #1271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301, #1313, #1437 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1389 `Mg <- (Al<=0, ID<=8, K<=0, Type<=1) [RHS<=0.9]` | #1304, #1393 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1390 `Mg <- (Al<=0, Ca<=2, ID<=12, K<=0) [RHS<=0.9]` | #1376, #1379, #1394 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1518, #1566, #1570, #1575, #1590, #1596, #1632, #1654, #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1467, #1506, #1507, #1595, #1623, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1463 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #1493, #1516 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1464 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #1466, #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1591 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #1512 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1565, #1658 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1698, #1703 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1748 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1710 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1769, #1771, #1772, #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711, #1784, #1798 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1713 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #1738 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1787 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #1895, #1936, #2015, #2023, #2026 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2060 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1900 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #1950 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1967 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #1904 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1944 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #1945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1947, #2055 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2086, #2119 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2109 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #2100 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2108 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2132 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #2191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2197, #2211 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2194 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2170, #2189, #2199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2265 `Mg <- (Al<=0.4, Ba<=0, ID<=1, Na<=0.3, Si<=0.3) [RHS<=0.2]` | #2233 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2291 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #2277, #2289, #2290, #2316 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2294 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #2278 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2315 `Mg <- (Ca<=1, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.2]` | #2279 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #2355 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #2330 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2511 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #2410 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2425, #2446, #2458, #2488, #2491, #2492, #2498, #2516 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2412 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.2]` | #2415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2443 `Al <- (Ca<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #2414, #2460, #2463, #2494 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487, #2499, #2509 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2426 `Al <- (Ba<=1, ID<=12, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2469, #2514 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2430 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #2462, #2490 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2457, #2459, #2489 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2444 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2436, #2445 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437, #2468, #2480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2524 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2506, #2532 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2518 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2464, #2503 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2510 `Al <- (Ba<=0, Ca<=5, Si<=0.6, Type<=0) [RHS<=1.2]` | #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2647 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2534, #2536, #2648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2576 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #2535, #2546 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2600 `Al <- (Ca<=0, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2537, #2541, #2547, #2551 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544, #2552 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2542, #2549, #2569, #2583, #2587, #2593, #2603, #2620, #2675 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2615 `Al <- (Ba<=0, Ca<=0, K<=0.4, Si<=0.3) [RHS<=1.1]` | #2545, #2622, #2713 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2570 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2548, #2550 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2601 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2556 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2668, #2669, #2690 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2673, #2692, #2700 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2651 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2561, #2726 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2671 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2670, #2719 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2663 `Al <- (Ca<=5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2666, #2694, #2696 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2565, #2616, #2630, #2645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2566 `Al <- (Ba<=1, ID<=12, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2567, #2646, #2652, #2683 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2710 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #2568, #2628, #2703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2571, #2618, #2635, #2677, #2678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2659 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2661, #2737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2580 `Al <- (ID<=12, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2632, #2699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2697 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2582, #2621 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2594 `Al <- (Ca<=0, Mg<=1.2, Si<=0.4, Type<=1) [RHS<=1.1]` | #2595, #2701, #2702 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2596, #2720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2721 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #2597 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2735 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2640 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #2612, #2729 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2712 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2617 `Al <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2730 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2682 `Al <- (K<=0.7, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.1]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2985 `Al <- (Ca<=2, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2739, #2952, #2958, #2968 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2860, #2861, #2967, #2984 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838, #2894, #2986 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2997 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2922 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2747, #2805, #2845, #2852, #2857, #2858, #2866, #2947, #2949 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2752, #2803, #2809, #2830, #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2930 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #2750, #2751, #2771, #2781, #2810, #2826, #2862, #2863, #2999 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2757, #2970 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784, #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777, #2877 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2787, #2878, #2904, #2909, #2979, #3014 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2767 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #2976 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2990 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2793 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2831, #2893, #2959, #3000 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2794 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #3001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2795 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2972 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2853, #2855, #2897, #2919, #2950 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2799, #2806, #2854 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2804 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2973, #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2948 `Al <- (Ca<=2, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2807, #2851, #2865 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2813 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #2820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2911 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2963 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #2833, #2840, #3010 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3008 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #2843 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2846, #2848, #2901, #2902, #2910, #2933, #2956, #2957, #2981, #2998, #3017 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2849 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1]` | #2850, #2903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2935, #2954, #2992 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2884, #2890 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2885 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2917 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2896, #2920 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #3002 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2924 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926, #2939, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #3006 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2927, #2941 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3005 `Al <- (Ba<=1, ID<=12, Na<=0.1, Si<=1) [RHS<=1]` | #2938 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3063, #3164, #3186, #3251, #3395 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3064, #3166, #3172, #3188 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3403 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3379 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3340 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3181 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3034, #3035, #3178, #3204, #3371 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3051, #3085, #3370, #3428, #3445 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3215, #3280, #3297, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3112, #3304 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3048 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3058, #3060 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3109 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3090, #3106, #3107, #3439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3057, #3067, #3234, #3248, #3329, #3392, #3425 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3061 `Al <- (ID<=9, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3123 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3066 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3171, #3272, #3276, #3306 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3238 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069, #3291 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3073 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3367 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3075 `Al <- (Ca<=1, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3086, #3207, #3283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3080 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3082, #3365, #3366 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3089 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #3119, #3209 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3092 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3187, #3219 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3097 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3135, #3136, #3137, #3138, #3229, #3382, #3386 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3110 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #3221, #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3191 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3113, #3337, #3339 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3115, #3275 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3307 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #3121, #3122, #3278 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3325, #3326, #3347 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3131, #3358, #3418 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3139, #3140, #3288, #3319, #3322, #3387 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3212 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3426 `Al <- (ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3143, #3213, #3293 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3148 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3168 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3268 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3174, #3267 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3185 `Al <- (Ca<=2, ID<=12, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3179, #3183, #3263, #3265, #3446 | sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3180, #3266 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3333, #3335, #3336 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3193 `Al <- (Ba<=1, ID<=12, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3372, #3373 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3197 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3203, #3317 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3218 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #3413 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3226 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #3240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3236 `Al <- (ID<=7, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3260, #3308, #3447 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3237 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3242 `Al <- (ID<=9, K<=0.7, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3448 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290, #3295 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3396 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3253 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3273, #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3321 `Al <- (K<=1.2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3287, #3409 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3309 `Al <- (K<=0.4, Si<=0, Type<=0) [RHS<=0.9]` | #3341, #3368 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3312 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3344 `Al <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0.9]` | #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3422 `Al <- (ID<=4, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3348, #3444 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3356 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3456, #3545, #3546, #3575, #3577, #3609, #3611, #3648, #3650, #3715, #3749 | condizione ridondante × 11 |
| RHS=Al, soglia 0.8 | #3471 `Al <- (ID<=9, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #3457, #3655 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3459 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #3472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3460, #3714 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3461 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #3711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3469 `Al <- (ID<=9, K<=0, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #3462, #3463, #3473, #3657 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3541, #3617, #3669 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3475, #3519, #3568, #3582, #3697 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3476 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #3524, #3563, #3684, #3700, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3477 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #3482, #3712 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3478, #3536, #3618, #3658, #3659, #3699, #3701, #3710, #3720, #3721 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528, #3542, #3696 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3509, #3525, #3591 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3510, #3526, #3592 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3513, #3560, #3593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3516, #3532, #3533, #3562, #3596 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3493 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #3726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3494 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3511, #3527 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3594 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3595 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3704 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3500, #3709, #3730 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3501, #3668, #3731 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3747 `Al <- (Ca<=2, ID<=12, Na<=0) [RHS<=0.8]` | #3502, #3504, #3598, #3607, #3732 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3505 `Al <- (K<=1.2, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3508, #3574, #3623, #3635, #3649, #3651, #3652, #3654, #3680, #3682, #3698 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3506 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #3565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3645 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3566 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3517, #3642 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3521 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3583, #3584 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3539 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3674 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3550 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3610, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3570 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3639, #3646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3600 `Al <- (Ba<=1, ID<=12, K<=0, Mg<=0.1, Na<=0.2) [RHS<=0.8]` | #3644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3604 `Al <- (Ba<=1, ID<=12, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3717, #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664, #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3666 `Al <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3629, #3662, #3736 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3753 `Al <- (Ba<=1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3631 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3636 `Al <- (ID<=12, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3665 `Al <- (ID<=1, K<=1.2, Na<=1.2, Si<=0.1) [RHS<=0.8]` | #3735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3724 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.8]` | #3671 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3672 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3746 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3703 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3707 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3755 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #3773, #3775, #3776, #3779, #3804, #3843, #3877, #3902 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3869, #4059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3760, #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3761 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3876, #3953, #3956, #4033 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3811 `Al <- (Ba<=0, Ca<=1, ID<=12, Na<=0) [RHS<=0.7]` | #3763, #3852, #3853, #3872, #3873, #3915, #3928, #3930, #3979, #4000, #4022, #4030, #4084 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3976 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3766, #3774 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3771, #3881, #3957, #3992, #4077, #4099 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3772 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #4002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3781 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #4017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3792 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.7]` | #3791, #3794, #3864, #3865, #3867 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3795, #3805, #3808, #3820, #3860, #3861, #3922, #4012, #4058 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3981 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #3796, #3836, #3840 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3806, #3946, #3947 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3900 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3803 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3859 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3813 `Al <- (ID<=1, K<=0.4, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.7]` | #3908, #4075 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3941, #3988, #4034 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #3989, #3993, #4050 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3822 `Al <- (Ca<=2, ID<=12, Na<=0, Si<=0.7) [RHS<=0.7]` | #3841, #3920, #4083 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3911, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3833, #3924, #4044, #4088 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4038, #4053, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3837 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #3838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3839 `Al <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3883, #3938, #4039 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3844, #3884 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3972 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3955 `Al <- (ID<=3, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #3874, #3959 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3894, #3903, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4035 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3879, #3909, #3963 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3882 `Al <- (ID<=1, K<=0.4, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3886, #3905, #3975 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3892, #3919 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3895 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3897 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3899 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3939, #3965 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3907 `Al <- (Ba<=1, ID<=1, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #3964, #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4089 `Al <- (Ba<=0, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3918, #3997 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4091 `Al <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3921 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3990 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #3952, #3994, #4003 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3960 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #4001 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4029 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #4004 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4078 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4061 `Al <- (Ca<=2, Mg<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #4054 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4138, #4157, #4194, #4289, #4297, #4381, #4439, #4447 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4158, #4159, #4197, #4296 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4317, #4322, #4399, #4427, #4469, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4139, #4198, #4291, #4294, #4306, #4406, #4429, #4448 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413, #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4145 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0, Si<=0.2) [RHS<=0.6]` | #4171, #4248, #4389, #4409 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408, #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4202 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4373 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #4162, #4165, #4220 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4172 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #4264, #4295 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4310 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4181, #4315, #4316, #4339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183, #4335 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4184 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4187, #4337, #4343 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4199 `Al <- (Ba<=0, ID<=5, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.6]` | #4213, #4244 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4230, #4235, #4312, #4313, #4336, #4419 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4232, #4362 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4416 `Al <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4233, #4268, #4428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4437 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #4234, #4240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4420 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4238, #4370 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4426 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4239, #4267, #4363 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4458 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4405, #4446 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4290 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4382, #4393 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4292 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #4298, #4438, #4451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4303, #4305 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4352 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4531, #4665, #4702, #4708, #4736 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4730 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4553, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4516 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #4525, #4529, #4560, #4614, #4618, #4674, #4679, #4687, #4706, #4732, #4737, #4746, #4766, #4770 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4528 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #4613, #4719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4539 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #4559, #4576, #4643, #4750, #4783 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4649 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4544, #4709, #4720 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4557 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.5]` | #4587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4733 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4610 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4651 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4654, #4662, #4700, #4711, #4713, #4722, #4726, #4747, #4759, #4763 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4653 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #4715, #4756 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4742 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4670 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4680, #4684, #4786 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4916, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906, #4930, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4872 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #4875, #4903, #4904, #4910, #4911, #4915, #4917, #4921, #4927 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5126 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5334 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #5128, #5374, #5493 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5302 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5131, #5248, #5470 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5133 `Si <- (Ca<=3, ID<=12, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5196, #5300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5201, #5304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5135 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5146 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.3, Type<=5) [RHS<=1.2]` | #5169 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5147 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #5149, #5159, #5358 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5152, #5359, #5366, #5414 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5150 `Si <- (Al<=0.3, Ca<=4, ID<=1, K<=0, Mg<=0.4) [RHS<=1.2]` | #5479 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5446, #5448, #5463 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5533 `Si <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0.8, Na<=0.5) [RHS<=1.2]` | #5155, #5531 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5156, #5179, #5454, #5458 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5233 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5428 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.3) [RHS<=1.2]` | #5161, #5178, #5182, #5184, #5187, #5430, #5431, #5455, #5494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5165 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #5166, #5167, #5313 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5174 `Si <- (Al<=1.2, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5500 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5429 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #5181, #5456, #5491 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5189 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5190, #5308 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5249, #5301, #5360, #5391, #5397, #5526 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5437 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5524 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5508 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #5202, #5280, #5510, #5511, #5516 | sbilanciata × 5 |
| RHS=Si, soglia 1.2 | #5203 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.2) [RHS<=1.2]` | #5204, #5205, #5222, #5223, #5278, #5413, #5512, #5513 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5393, #5400 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5211, #5266, #5270, #5386 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5368 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0, Na<=0.5) [RHS<=1.2]` | #5237, #5507 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5440 `Si <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5239, #5438 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5395, #5468, #5469 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5258 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5262 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=1.2]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5267, #5336 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5268 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5355 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5271 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5473 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5303 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5295, #5340 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5518 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307, #5349 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5317 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5461 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5318 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5323, #5365 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5402 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5324 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5354 `Si <- (K<=0, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5325, #5330, #5350, #5450, #5481, #5509, #5541, #5542, #5543 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5363 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5341, #5364 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5342 `Si <- (Al<=0.2, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | #5401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5348 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5367 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5411 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5405 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5545 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #5754 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5807 `Si <- (Al<=0.2, Mg<=1.2, Na<=0, Type<=3) [RHS<=1.1]` | #5553 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5761 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5722, #5760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5844 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5589 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #5564, #5828 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5616, #5690 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5596 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5570, #5710, #5726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5595, #5743 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5737 `Si <- (Al<=1.2, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5579, #5580, #5600 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5598, #5791, #5838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5733 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #5594, #5688, #5741, #5748 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5646 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #5602 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5608 `Si <- (Al<=0, Ca<=1, K<=0.3, Na<=0.5, Type<=0) [RHS<=1.1]` | #5763 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5805 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #5619, #5714 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5730 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #5622, #5623, #5628, #5684, #5685, #5689, #5738, #5806 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5847 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5640 `Si <- (Ca<=1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5706, #5816, #5846 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5728 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5653 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5766 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #5662, #5663, #5664, #5669, #5674, #5675, #5677, #5679, #5767, #5785, #5809 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5783, #5784 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5852 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5670, #5708, #5721 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5749 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5696 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0, Type<=1) [RHS<=1.1]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5711 `Si <- (K<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #5750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5713 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5777, #5796, #5797, #5826, #5836 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5843 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5941 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #5859, #5937, #6013, #6223 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #6130, #6135 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5866, #5995, #6134, #6153 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5867 `Si <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.1, Type<=0) [RHS<=1]` | #6146 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5917 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5872, #6014, #6253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #5874, #5909, #6238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919, #5944, #6066 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5882, #5912, #6006, #6082, #6184 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5884, #6005, #6183 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5885, #5886, #5920, #6008, #6096, #6182 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #6007, #6126, #6241 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5914 `Si <- (ID<=2, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5900, #5901, #6122 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5907 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6017 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921, #6246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6009 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #5928, #5934, #6010, #6011, #6012, #6128, #6138, #6218, #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5929 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #5933, #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6004 `Si <- (Al<=0, Na<=0, Type<=3) [RHS<=1]` | #5939 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #6022, #6056, #6059, #6060 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #5943 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5947 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6099 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5949, #6015, #6062, #6100, #6116, #6121, #6131, #6263, #6268, #6269 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5953, #6212 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6114 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #5956, #5984, #5985, #6185 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #6061 `Si <- (Al<=0.3, ID<=4, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5974, #6018, #6026, #6054 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6261 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #5986, #6278 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6051 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #5988, #6038, #6068, #6125, #6144, #6194, #6195, #6196, #6276, #6283 | condizione ridondante × 10 |
| RHS=Si, soglia 1 | #6232 `Si <- (Al<=0.6, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5993, #6049, #6197 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6228 `Si <- (Al<=0.3, Ca<=0, Mg<=0.2, Na<=0.3) [RHS<=1]` | #6048 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6063 `Si <- (Al<=0.3, ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #6058, #6127 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6098 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #6065, #6262 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6086 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6254 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6102 `Si <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2) [RHS<=1]` | #6137 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6236 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6271 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=1]` | #6274, #6277 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6294, #6312, #6313, #6469, #6474 | sbilanciata × 5 |
| RHS=Si, soglia 0.9 | #6454 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #6295, #6310, #6489, #6555 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6304, #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6306, #6307, #6318, #6470 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6314 `Si <- (ID<=5, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6315 `Si <- (ID<=1, K<=0, Mg<=0, Na<=0.8) [RHS<=0.9]` | #6385 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6325 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6330, #6431 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6329 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #6390, #6427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6375 `Si <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6337 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6354 `Si <- (Al<=0.8, Ca<=1, ID<=12, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6377 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #6355, #6395, #6419 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6362 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #6411, #6456, #6468, #6505 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6472 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #6363, #6381, #6387, #6421, #6422, #6428, #6476, #6480, #6541 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6413 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6364 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6414 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6365 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6563 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #6374, #6415 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6386 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #6393, #6420 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6416 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6425, #6483, #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6449 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440, #6452 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6508 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #6453 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6459 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=0.9]` | #6466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6774 `Si <- (ID<=3, K<=0.7, Na<=0) [RHS<=0.8]` | #6573, #6596, #6597, #6603, #6741, #6775 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6589, #6651, #6778 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6882 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669, #6872 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6590 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6594, #6601 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6879 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #6623, #6868, #6877 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6625 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6691, #6723, #6835 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6626 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6694, #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6627, #6788 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6628, #6770, #6790, #6796, #6797, #6800, #6839 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6804 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6692, #6721, #6727, #6836 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6729 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6643, #6647, #6716, #6752, #6846, #6847, #6885 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #6738 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #6658, #6665, #6666, #6696, #6697, #6704, #6739, #6740, #6866, #6875, #6876 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6659 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #6678, #6706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6667, #6699, #6707, #6874 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #6702 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6668, #6708 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6672, #6700, #6751 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6703, #6705 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6722 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6795, #6829 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6734 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6782 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #6784, #6785, #6799, #6802, #6830, #6831, #6833, #6842, #6844 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.8 | #6783 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #6786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6888 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6890, #6895, #6937 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #6967 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0) [RHS<=0.7]` | #6892 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6911 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #6899, #6900, #6903, #6904, #6920, #6924, #6934, #6964, #6965 | condizione ridondante × 9 |
| RHS=Si, soglia 0.7 | #6969 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6907, #6927, #6936, #6940, #6948, #6952 | condizione ridondante × 6 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6968 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6928, #6939, #6946, #6949 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6944 `Si <- (Al<=0.7, ID<=12, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.7]` | #6951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6959 `Si <- (Al<=0.2, Ca<=4, ID<=12, Na<=0) [RHS<=0.7]` | #6974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6979 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #7010, #7025, #7048 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6985, #6988, #6996 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6982 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #6986, #7004, #7008, #7030 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7043 `Si <- (Al<=0.5, ID<=4, Mg<=0, Na<=0) [RHS<=0.6]` | #6991, #7003, #7024, #7029, #7034 | condizione ridondante × 5 |
| RHS=Si, soglia 0.6 | #7009 `Si <- (Al<=0.6, ID<=12, K<=0.1, Na<=0) [RHS<=0.6]` | #6998, #7018, #7035 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #7019 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #7000, #7027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7011 `Si <- (Al<=0.2, ID<=12, K<=0.2, Na<=0) [RHS<=0.6]` | #7002, #7020, #7026, #7032 | condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #7012, #7015, #7046 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #7013 `Si <- (Ba<=0, ID<=12, K<=0.1, Na<=0, Type<=0) [RHS<=0.6]` | #7031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7041 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #7042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7044 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #7045, #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7109 `Si <- (Al<=0.3, ID<=12, K<=0.1, Mg<=0.4, Na<=0) [RHS<=0.5]` | #7062, #7063, #7113, #7121, #7127, #7140 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7096, #7102, #7108, #7128, #7143 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7088 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #7089, #7097, #7099, #7100, #7101, #7110, #7112, #7116, #7117, #7118, #7119, #7120, #7125, #7129, #7142 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.4 | #7197 `Si <- (Al<=0.2, ID<=3, Mg<=0.4, Na<=0) [RHS<=0.4]` | #7169, #7173, #7178, #7182, #7183, #7198 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7303 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7304 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7270, #7276, #7282 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7279 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7260, #7262, #7263, #7264, #7275, #7290, #7293, #7294, #7296, #7297 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=K, soglia 1.2 | #7261 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7273, #7274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7267, #7268, #7269 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7288, #7299, #7300 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7367 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7431 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #7308, #7315, #7327 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7310 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #7329, #7427 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7380, #7387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7376, #7384, #7389 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7425 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7314, #7336, #7340, #7396, #7404, #7429 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7317, #7318, #7319, #7337, #7338, #7354, #7419 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7390, #7391, #7414 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7328, #7344, #7365, #7377, #7379, #7385 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7353, #7383, #7421 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7333, #7335, #7409, #7415 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7400 `K <- (Al<=0.5, Ba<=2, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #7348, #7349, #7350, #7398, #7399 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7474, #7515, #7516, #7568, #7578, #7583 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7520, #7529, #7530, #7532, #7540, #7542, #7546, #7569 | condizione ridondante × 10 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7587 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7437, #7477, #7521, #7541 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7584 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7440, #7443, #7444, #7470, #7482, #7494, #7537, #7547, #7561, #7563, #7575 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7448, #7476, #7499, #7501, #7566, #7567 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 1 | #7450 `K <- (Al<=1.2, Ca<=2, Si<=0) [RHS<=1]` | #7590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7574, #7581, #7592 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7452, #7579, #7580, #7591 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7455 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #7531, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7465, #7466 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7509, #7555, #7557 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7483 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #7464, #7484 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7514, #7517 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7479, #7480 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7488, #7490, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1 | #7503 `K <- (Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7518, #7576 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7548 `K <- (Ba<=0, Ca<=2, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=1]` | #7498, #7500, #7565 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510, #7577, #7582 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7564 `K <- (Al<=0.3, Ca<=1, Si<=1.2, Type<=4) [RHS<=1]` | #7522, #7571, #7572 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7535 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7628, #7630, #7635, #7643, #7645, #7646, #7648, #7668, #7672, #7680, #7696, #7726 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7673 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #7597, #7671, #7678, #7698, #7699 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7639, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709, #7710 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7610, #7612, #7614, #7615, #7617, #7624, #7634, #7636, #7637, #7638, #7652, #7653, #7654, #7655, #7686, #7687, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7742, #7743, #7744, #7755, #7756 | condizione ridondante × 32; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7663, #7664, #7690, #7691, #7720, #7750 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7657 `K <- (Al<=1.2, Ca<=1, Mg<=1.2, Si<=0.5) [RHS<=0.9]` | #7613, #7632, #7640, #7641, #7712, #7718, #7721, #7723, #7727, #7732, #7738, #7741 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7661, #7662, #7685, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7627, #7676, #7747 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692, #7746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7670, #7681 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7704, #7705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7651 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #7749 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7719 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #7656, #7729, #7731 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7682, #7697, #7702 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7971 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7761, #7762, #7784, #7787, #7800, #7829, #7888, #7893, #7957, #7958, #7969, #7996 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7947, #7980, #8078, #8103 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7881, #7894, #7933, #7934, #7960, #7966, #8000, #8003, #8072, #8073 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7786, #7974 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7931, #7998 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7772 `K <- (Ba<=0, ID<=7, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #7812, #7840, #7843, #7918, #7985, #8131 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7781, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7838, #7920, #8062, #8063, #8093, #8098 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8137 `K <- (Ba<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #7777, #8038 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7806 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #7778, #7876, #7877, #7927, #7940, #7941, #8054, #8057, #8058, #8064, #8112, #8117, #8127, #8130, #8132, #8154 | condizione ridondante × 16 |
| RHS=K, soglia 0.8 | #8118 `K <- (Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7779, #8134 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7837, #7865, #7904, #7929, #8119 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785, #7792 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7788 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #8074 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7830 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.2, Type<=5) [RHS<=0.8]` | #7790, #7889, #7900 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7956 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7828, #7885, #7964, #7965, #7967, #7968, #7975, #7994, #8001, #8002, #8017, #8040, #8067 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037, #8150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7805, #7860, #7905, #8035, #8090, #8146 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7807, #7810, #8021, #8104, #8105, #8121, #8143, #8144 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #8106, #8122, #8145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #7809, #7917 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7820 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=1, Type<=0) [RHS<=0.8]` | #7821, #7835, #7995 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #7992 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7826, #7886, #7963, #7993, #8015, #8069, #8070 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7833, #7875 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8025 `K <- (Ca<=1, Mg<=0.2, Si<=1.2, Type<=0) [RHS<=0.8]` | #7832 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7841, #8095, #8096 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8049, #8050, #8060, #8061 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7988, #7990 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7847 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #7853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7850 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7852 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7854, #7882, #7887, #7895, #7950, #7961, #8014 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8110 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #7859, #8079 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8133 `K <- (Al<=0.4, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7861, #7862, #7928, #7937, #7939, #8043 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7922, #8094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7879, #8055, #8114 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970, #8011 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8006 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7892, #7959 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7896, #8008, #8010 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7903 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7912, #7915, #8045, #8091, #8128 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #8051 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12, Na<=0.8) [RHS<=0.8]` | #7913, #7914, #8046, #8092, #8097 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #7919 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1, Si<=1.2) [RHS<=0.8]` | #7986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #7925 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8124 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #7943, #8085, #8123 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7982, #7984 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7946, #7953, #8077, #8102 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7955, #8083 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7973 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7979 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #7978, #8016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7999 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8007 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #8009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8076, #8107, #8108, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047, #8048 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8244 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #8159, #8279, #8513, #8619, #8630, #8631, #8708 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8234, #8304, #8383, #8556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8235 `K <- (Ba<=0, Fe<=0, ID<=6, Mg<=1.2, Si<=0.8) [RHS<=0.7]` | #8161, #8381 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8166, #8200, #8236, #8301, #8303, #8382, #8385, #8396, #8472, #8655 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169, #8555, #8558 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8557, #8574 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8198, #8201, #8202, #8204, #8205, #8206, #8207, #8208, #8218, #8300, #8305, #8306, #8341, #8342, #8343, #8352, #8390, #8412, #8413, #8441, #8443, #8490, #8491, #8504, #8506, #8530, #8571, #8575, #8727, #8730, #8750, #8760 | condizione ridondante × 36 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8177, #8453 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8386 `K <- (Ca<=1, ID<=12, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8347, #8348, #8357, #8451, #8468, #8477, #8561, #8660 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8263, #8294, #8406, #8439, #8479, #8716 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8362, #8456, #8459, #8460, #8618, #8656, #8658, #8734 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8212, #8239, #8290, #8667, #8733 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8296 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #8185, #8211, #8225, #8240, #8407, #8431, #8438, #8455, #8475, #8520, #8564, #8669, #8735 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8189 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #8187, #8213, #8461 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8467 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8197, #8238, #8367, #8661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282, #8600, #8604 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8584, #8636, #8645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8372, #8398, #8401, #8539, #8547, #8572, #8598, #8767, #8768 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8209 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8518, #8668 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8499 `K <- (Ba<=0, ID<=2, Si<=1.2, Type<=0) [RHS<=0.7]` | #8214, #8494, #8728 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8215, #8483, #8677, #8691 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8216, #8277, #8285, #8349, #8484, #8488, #8533, #8601, #8634, #8662, #8737, #8766 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #8597 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #8217, #8257, #8281 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8536, #8650, #8676, #8711 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8592 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #8222, #8492, #8753 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8223, #8265, #8297, #8458, #8565, #8751 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8224, #8264, #8612, #8617, #8713, #8752 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8608 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #8237, #8280, #8283, #8322, #8528, #8579, #8580, #8583, #8721, #8722, #8761 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #8578 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #8241, #8701, #8704 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8243, #8628, #8629, #8703, #8707 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8271, #8652, #8762 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8742 `K <- (Ca<=0, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8247, #8269, #8312, #8313, #8726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8422, #8450, #8639, #8709 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8249, #8255, #8258, #8697, #8698, #8746, #8747, #8748 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8449 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8250, #8256, #8749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8251, #8317, #8448, #8638, #8744 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8315, #8325, #8640, #8710 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8745 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #8259, #8321, #8404, #8428, #8512, #8635, #8637, #8642, #8653, #8712, #8715, #8764 | condizione ridondante × 10; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8626 `K <- (Ba<=0, Ca<=4, ID<=1) [RHS<=0.7]` | #8260, #8408 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8622 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #8262, #8288, #8334, #8351, #8414, #8437, #8489, #8516, #8519, #8521, #8559, #8576, #8577, #8611, #8666, #8693, #8695, #8714, #8717, #8731, #8732, #8759 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8319 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8320, #8323, #8527 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8272, #8523, #8526, #8544 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8273, #8524, #8541, #8552, #8553 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8276, #8596, #8599, #8632 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8409, #8411, #8421, #8427, #8675, #8699, #8700 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8292, #8623 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8364, #8365, #8517 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8302 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #8522, #8607 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8393 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #8309, #8389 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8374, #8684 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8316 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8324, #8445, #8646 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8328, #8379, #8405, #8591 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331, #8402, #8436 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8356 `K <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=0.7]` | #8335, #8354, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8718 `K <- (Ca<=1, ID<=6, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8336, #8353, #8355, #8503 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8337, #8338, #8340, #8514 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8515 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Type<=0) [RHS<=0.7]` | #8339, #8366, #8615 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8457 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=0.7]` | #8360 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8657 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8464, #8465 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8369 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.2, Si<=0.5) [RHS<=0.7]` | #8633, #8765 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8545 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8375, #8554 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8537, #8540, #8670, #8671, #8672 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8621, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8442 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8610, #8643, #8683, #8688 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8426, #8674 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8585 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8755 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #8470 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8474, #8493 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8481, #8546, #8551, #8673, #8769 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8586, #8588 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8500 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #8495 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8614 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8648, #8687, #8723, #8725 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8587, #8590, #8679, #8686 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8550 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8543, #8573, #8602 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8685 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #8548, #8595 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8567 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=0.7, Na<=1.1) [RHS<=0.7]` | #8563, #8566 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8616 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=12, Na<=0.6) [RHS<=0.7]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8694 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #8665 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8692, #8740 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8809 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8770, #8877, #8881, #9104 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9320, #9324, #9529 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #8814, #8824 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8925 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #8774, #8841, #8843, #8844, #8848, #8851, #8852, #8855, #8868, #8869, #8870, #8904, #8946, #9021, #9022, #9028, #9077, #9098, #9116, #9167, #9236, #9242, #9341, #9343, #9354, #9392, #9475, #9586, #9603, #9701, #9706 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8908, #8911, #8912, #8915, #8923, #8937, #8961, #8964, #8970, #8981, #9033, #9039, #9043, #9136, #9173, #9276, #9277, #9287, #9290, #9413, #9491, #9492, #9497, #9498, #9499, #9501, #9502, #9558, #9567, #9569, #9571, #9572, #9573, #9574, #9597, #9598, #9617, #9618, #9619, #9623, #9655, #9656, #9663, #9670, #9671, #9672, #9682 | condizione ridondante × 40; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8778 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8785, #8905, #9345, #9512, #9537 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8920, #9035, #9037, #9128, #9334, #9395, #9657, #9669 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9429, #9665 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9683 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #9187, #9351, #9504 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #9065, #9225, #9518 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8791, #9472 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9360, #9364 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8900, #9055, #9057, #9391, #9471, #9473 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8795, #8802, #8862, #9012, #9058, #9086, #9517 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9223 `K <- (Ba<=1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #9366 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8798 `K <- (Al<=0.7, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9583 `K <- (Ca<=1, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #8799, #8818, #9218, #9369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8901, #8902, #9063 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #8931, #9544, #9546 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9545 `K <- (Ca<=1, Mg<=0.1, Na<=1.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8927, #8933 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9486 `K <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=0.6]` | #8806, #8972, #8974, #9402, #9409 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8807, #8837, #9407, #9451, #9493, #9494, #9589 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8810 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8873, #9032, #9100, #9543, #9588, #9668 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8811 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8882, #8885, #8887, #9099, #9269, #9511, #9535, #9536 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9273 `K <- (Ba<=0, Mg<=0.2, Na<=0.1, Si<=1.2) [RHS<=0.6]` | #8813, #8886 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8835, #8861 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #9213, #9519, #9522, #9621 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8845, #8898, #8940, #8994, #9007, #9456, #9577 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8820 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8938, #9237, #9390, #9457, #9559 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9095, #9699 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9204 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #8825, #8827, #8860, #9206, #9401 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9374 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=1.1) [RHS<=0.6]` | #8828, #9371, #9372, #9383 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #9205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #8830, #8831, #8832, #9378, #9379, #9380, #9562 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8833, #8834, #9202, #9209, #9210, #9212, #9370, #9381, #9465, #9466, #9467, #9514, #9520 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #9000 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #8836, #8998, #9229, #9296, #9373, #9384, #9600 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9120, #9437 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9442 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8847 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.2) [RHS<=0.6]` | #8846, #8849, #9084, #9161, #9566, #9578 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9080 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8850, #8888, #9003 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #8893, #9006, #9085, #9089, #9386, #9690 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #9388 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8987, #9091, #9250 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8859 `K <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #8857, #9398, #9400 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9399 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8858, #8992 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8863 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #9191, #9192, #9337 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #8864, #8960, #9184, #9267, #9339, #9405, #9418, #9420, #9426, #9443, #9489, #9677 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9448 `K <- (Ba<=0, Na<=0.3, Si<=0) [RHS<=0.6]` | #8865, #8980, #9186, #9280, #9417, #9419, #9421, #9488, #9490 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8932, #8958, #9556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #8871, #9432, #9689 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8875 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.6]` | #8878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #8880, #9068, #9069, #9103, #9640 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8884 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #8953, #8979, #9181, #9298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8889 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9389, #9687 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8890, #8891, #8939, #9004, #9200, #9207, #9208, #9222, #9385, #9454, #9455, #9458, #9474, #9563 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #8892 `K <- (Al<=1.2, Ba<=0, ID<=12, Na<=0) [RHS<=0.6]` | #8993, #9005, #9081, #9087, #9239, #9262, #9387, #9691, #9696 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8894 `K <- (Al<=0.2, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9059, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8906 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #9195, #9622, #9662 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8907 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #8954, #9127, #9188, #9425, #9495, #9568, #9570, #9615, #9624 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8909 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #8910, #8936, #9412 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8967, #9019, #9311, #9312, #9348, #9350, #9450, #9547, #9639 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9196, #9347, #9349, #9638 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9038 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9131, #9177, #9503 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8921, #9281, #9664 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9557 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8926 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #9630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9635 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=0.6]` | #8930, #8934, #9632, #9634, #9636 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #8935 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.9, Type<=1) [RHS<=0.6]` | #9548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9353 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #8941, #8942, #8943, #8991, #9027, #9031, #9083, #9151, #9190, #9238, #9264, #9294, #9295, #9342, #9403, #9461, #9463, #9464, #9476, #9480, #9541, #9564, #9565, #9575, #9576, #9584, #9604, #9606, #9611, #9613, #9702, #9704 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9113 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #8948, #9235, #9245 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9114 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #8949, #9433 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9434 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #8955, #8957, #9523 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8956 `K <- (Ba<=0, Mg<=0.1, Na<=1.1, Si<=0.8, Type<=0) [RHS<=0.6]` | #8973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9150, #9176, #9534, #9551, #9554 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9659 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #8969, #9189 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8971, #9145, #9146, #9170, #9550 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8977 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #9282, #9406, #9676 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9220, #9221, #9460 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8996 `K <- (Al<=0, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.6]` | #9227, #9293, #9462, #9602, #9610 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #9203, #9560 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #9612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9629 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #9009, #9011, #9152, #9285, #9355 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9357 `K <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #9010, #9153, #9162, #9286 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9508 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9018 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9016, #9308 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9029 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #9139, #9300, #9427, #9526, #9631 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9036, #9101, #9168 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9675 `K <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9042, #9132 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9335, #9540, #9652 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9292 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #9047 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9159, #9359, #9580, #9625 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9211, #9361, #9382, #9468, #9515, #9626 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9052 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9053, #9542, #9581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066, #9067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9074, #9333, #9650 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9469 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #9097, #9215, #9362, #9376, #9516 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9321 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9105, #9106, #9322 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9115 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #9447, #9585 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #9117, #9438, #9482, #9483, #9484, #9524 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9122 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #9481, #9485, #9525, #9527 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9309 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9123, #9440 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #9228, #9614 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9140, #9142, #9172, #9528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9141, #9143, #9169, #9178, #9530, #9549, #9553 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9644 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9144, #9326, #9531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9148, #9149, #9532, #9533 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9358 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #9154, #9155, #9163, #9356 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9157, #9158, #9160, #9561, #9608, #9627, #9628 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9175 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #9430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9182 `K <- (Ba<=0, Na<=1.2, Si<=0, Type<=0) [RHS<=0.6]` | #9496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9193, #9637 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9368 `K <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9216, #9367 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9479 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #9240, #9241, #9244, #9363 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9459, #9693 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9307, #9316, #9394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9678 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9284, #9681 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9288, #9452, #9654 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9289 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9408, #9587, #9591 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9299 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.6]` | #9444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9306 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #9301, #9305 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9302 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #9304, #9441 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9647 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9329, #9330, #9648 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9352 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9344 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9411 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #9593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9423 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9538 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #9605 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9601 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757, #9969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9818, #9878 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9761 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #9713, #9714, #9715, #9716, #9725, #9726, #9734, #9735, #9736, #9739, #9741, #9748, #9749, #9752, #9753, #9760, #9762, #9764, #9767, #9773, #9777, #9780, #9784, #9785, #9804, #9809, #9812, #9813, #9816, #9817, #9822, #9823, #9824, #9825, #9829, #9831, #9836, #9847, #9853, #9857, #9863, #9879, #9884, #9894, #9910, #9920, #9946, #9952, #9973 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9746, #9815, #9838, #9842, #9909 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9960 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9719, #9755, #9772, #9834, #9856, #9902, #9912, #9930 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #9737 `K <- (Ca<=1, ID<=8, Mg<=1.2, Na<=0) [RHS<=0.5]` | #9720, #9740, #9743, #9756, #9759, #9763, #9765, #9771, #9775, #9783, #9789, #9798, #9806, #9810, #9814, #9821, #9833, #9855, #9859, #9881, #9897, #9914, #9926, #9932, #9934, #9948, #9961, #9965 | a parità di distanza, si tiene la prima nell'ordine del file × 16; condizione ridondante × 12 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9721, #9744, #9745, #9754, #9807, #9899, #9900, #9905 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #9955 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9850, #9925, #9928, #9936 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9724 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #9782, #9786, #9864 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9790, #9791, #9794, #9827, #9895, #9921, #9923, #9942 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9868, #9888, #9896, #9918, #9922, #9940 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9732 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #9747, #9750, #9766, #9788, #9839, #9907, #9908 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9751, #9758, #9768, #9801, #9808, #9811, #9832, #9848, #9849, #9927, #9953, #9954 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9742, #9886 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9769, #9840, #9913 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9770 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #9803, #9820, #9944, #9963 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9779 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #9919, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9799 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #9781, #9787, #9797, #9805, #9837, #9862, #9871, #9877, #9882, #9890, #9892, #9901, #9911, #9938, #9949, #9950, #9951 | condizione ridondante × 17 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9819 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #9826, #9830, #9835, #9841, #9852, #9854, #9861, #9870, #9876, #9880, #9883, #9891, #9893, #9906, #9915, #9945, #9947, #9958, #9966, #9970, #9971, #9972 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9866, #9887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9959 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9843, #9858, #9924, #9931, #9935 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9974 `K <- (Al<=0, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.5]` | #9975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #9982, #9985, #9994, #9996, #9998, #10001, #10005, #10007, #10010, #10012, #10018, #10021, #10025, #10028, #10032, #10037, #10041, #10052, #10056, #10060, #10064, #10071, #10079, #10091, #10104, #10117, #10122, #10131, #10133, #10136, #10144, #10156, #10159 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9978 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #9979, #9980, #9983, #9991, #9995, #9997, #9999, #10002, #10006, #10008, #10011, #10013, #10020, #10022, #10026, #10029, #10030, #10033, #10040, #10043, #10051, #10055, #10058, #10062, #10067, #10070, #10076, #10089, #10090, #10092, #10093, #10097, #10105, #10115, #10121, #10130, #10132, #10134, #10137, #10147, #10160, #10161, #10162, #10163, #10169, #10173, #10174, #10175 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #9981, #9986, #10004, #10085, #10106, #10108, #10116, #10142 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9990, #10088, #10107 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #9993 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10075, #10111, #10150 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #10031 `K <- (Ca<=0, ID<=1, Mg<=0, Type<=0) [RHS<=0.4]` | #10009, #10019, #10024, #10027, #10047, #10054, #10057, #10061, #10063, #10068, #10072, #10082, #10101, #10112, #10119, #10123, #10138, #10151, #10176, #10177, #10178 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10167 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #10023, #10094, #10100, #10164 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #10165 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #10034 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10035 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10066, #10102, #10103, #10118, #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #10038 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #10141, #10145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10073 `K <- (Ca<=2, Na<=0, Si<=0.1, Type<=0) [RHS<=0.4]` | #10110, #10127 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10297 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #10179, #10181, #10182, #10188, #10189, #10190, #10194, #10195, #10197, #10199, #10200, #10202, #10206, #10208, #10209, #10213, #10214, #10216, #10217, #10219, #10220, #10224, #10225, #10226, #10228, #10230, #10231, #10234, #10235, #10242, #10249, #10250, #10254, #10260, #10264, #10267, #10273, #10286, #10290, #10294, #10296, #10307, #10309, #10320, #10323, #10325 | condizione ridondante × 46 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10215, #10241 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10186 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #10187, #10223, #10278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222, #10314 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.3 | #10298 `K <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10193, #10211 | sbilanciata × 2 |
| RHS=K, soglia 0.3 | #10198 `K <- (Al<=0, Ba<=0, ID<=12, Mg<=0, Type<=0) [RHS<=0.3]` | #10218, #10295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10205 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #10227, #10276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10306 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10210, #10275, #10300, #10319 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10321 `K <- (Al<=0, ID<=4, Na<=0.5, Si<=1.1) [RHS<=0.3]` | #10232, #10236, #10244, #10248, #10253, #10266, #10280, #10289 | condizione ridondante × 8 |
| RHS=K, soglia 0.3 | #10233 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #10240, #10246, #10252, #10255, #10263, #10265, #10272, #10274, #10277, #10288, #10299, #10305, #10308, #10315, #10322, #10324 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.3 | #10310 `K <- (Ba<=1, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10251, #10311, #10318 | sbilanciata × 3 |
| RHS=K, soglia 0.3 | #10283 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #10268, #10269, #10304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10326 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #10327, #10328, #10329, #10334, #10335, #10336, #10338, #10339, #10342, #10343, #10344, #10345, #10346, #10347, #10348, #10349, #10350, #10352, #10353, #10354, #10355, #10357, #10358, #10359, #10360, #10361, #10362, #10364, #10365, #10366, #10367, #10368, #10369, #10370, #10371, #10376, #10377, #10379, #10381, #10382, #10383, #10385, #10386, #10387, #10389, #10390, #10391, #10393, #10394, #10395, #10398, #10401, #10402, #10405, #10409, #10410, #10411, #10412, #10418, #10422, #10425, #10426, #10427, #10428, #10429, #10430, #10431, #10432, #10433, #10434, #10435, #10439, #10440, #10441, #10444, #10445, #10446, #10447, #10448, #10457, #10458, #10459, #10462, #10463, #10464, #10465, #10466, #10469, #10472, #10474, #10475, #10476, #10477, #10483, #10490, #10496, #10507, #10510, #10516, #10519, #10521, #10523, #10527, #10529, #10531, #10533, #10535, #10536, #10540, #10541, #10542, #10545, #10546, #10548, #10552, #10553, #10554, #10555, #10561, #10563, #10564, #10565, #10566, #10567, #10568, #10569 | condizione ridondante × 118; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.2 | #10363 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0) [RHS<=0.2]` | #10330, #10337, #10372, #10378, #10388, #10396, #10399, #10403, #10408, #10416, #10421, #10424, #10438, #10443, #10451, #10478, #10486, #10494, #10499, #10513, #10524, #10559, #10562 | condizione ridondante × 23 |
| RHS=K, soglia 0.2 | #10467 `K <- (Ca<=0, Na<=0, Si<=0.2, Type<=0) [RHS<=0.2]` | #10333, #10392, #10397, #10400, #10404, #10413, #10420, #10423, #10442, #10449, #10481, #10488, #10497, #10505, #10557, #10570 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10537 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10470, #10518, #10525, #10550 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10491 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #10414, #10417, #10450, #10455, #10456, #10482, #10485, #10504, #10512 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10495 `K <- (Al<=0, Ca<=0, Mg<=0, Na<=0.3) [RHS<=0.2]` | #10460, #10461, #10480, #10487, #10500, #10509, #10511, #10517, #10520, #10522, #10526, #10528, #10530, #10532, #10534, #10556 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #10571 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #10572, #10575, #10580, #10581, #10585, #10589, #10593, #10594, #10595, #10596, #10597, #10604, #10612, #10613, #10616, #10618, #10624, #10625, #10626, #10627, #10628, #10629, #10641, #10642, #10643, #10650, #10656, #10660, #10664, #10669, #10670, #10679, #10680, #10683, #10684, #10685, #10686, #10687, #10688 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0 | #10691 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #10692, #10694, #10696, #10697, #10701, #10703, #10704, #10706, #10708, #10710, #10716, #10722, #10723, #10726, #10727, #10729, #10731, #10738, #10740, #10741, #10742, #10743, #10745, #10746 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #10749 `Ca <- (RI<=1.2) [RHS<=11]` | #10750, #10751, #10752 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 10 | #10757 `Ca <- (Ba<=0) [RHS<=10]` | #10758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10768, #10770 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10769 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764, #10766 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10791, #10792 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10774, #10787, #10788 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10776, #10782 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10785 `Ca <- (Al<=1.2, Ba<=0, Na<=1.2) [RHS<=8]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10840 `Ca <- (ID<=12, K<=0.5, Na<=0.7) [RHS<=7]` | #10793, #10837 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10824, #10844, #10852, #10863 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10829, #10864 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806, #10842 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10823, #10845 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10813 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10835 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10822 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #10819, #10820, #10851 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10825 `Ca <- (K<=1.2, Na<=0) [RHS<=7]` | #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10826 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #10828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10867, #10956 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10975, #11006 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910, #10967 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10896 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #10872, #10942, #10968, #10991 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10873 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #10959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10916 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2) [RHS<=6]` | #10883, #10884, #10887, #10889, #10892, #10934, #10935, #10936, #10943, #10950, #10964, #10966, #10981, #10986 | condizione ridondante × 14 |
| RHS=Ca, soglia 6 | #10885 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #10903, #10960 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890, #10973 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10891 `Ca <- (Al<=0.8, K<=1.2, Na<=0.5, Si<=1.2) [RHS<=6]` | #10946, #10953 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10899, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10933 `Ca <- (Al<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10901, #10921, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10915, #10920, #10976 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10951, #10965, #11005 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10938, #10941 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10947 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.2) [RHS<=6]` | #10948, #10979 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10954 `Ca <- (Al<=0.7, Na<=1.2, Si<=1.2, Type<=1) [RHS<=6]` | #10955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10998 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10971, #10987, #10996, #10997 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011, #11155 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11260 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014, #11016 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11031 `Ca <- (Al<=1, Mg<=1.2, Na<=0.3) [RHS<=5]` | #11018, #11166, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11227 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #11021, #11029, #11056, #11195, #11228, #11289 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11039, #11042, #11043, #11054, #11079, #11101 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 5 | #11024 `Ca <- (Al<=0.5, Na<=0.3, Si<=0.5) [RHS<=5]` | #11064, #11186, #11197 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11239 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2) [RHS<=5]` | #11032, #11177 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11175 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #11033, #11034, #11285, #11286, #11287 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11178 `Ca <- (K<=1, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=5]` | #11036, #11051, #11052, #11053, #11095 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109, #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11081, #11104, #11196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11145, #11222 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11047 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #11067, #11199, #11211 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11048 `Ca <- (ID<=12, K<=0.5, Si<=0.2) [RHS<=5]` | #11128, #11275, #11279 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11137 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11181, #11191 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11058, #11065, #11292 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11059 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #11062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180, #11190 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11063, #11071, #11072, #11075, #11077, #11233, #11235 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11068 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11069, #11200, #11224 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11070, #11113, #11201 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11073, #11074, #11268, #11284 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11242 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #11078, #11097, #11203 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11122, #11194, #11249 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11086 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11091 `Ca <- (Al<=0.5, K<=0.1, Na<=1.1, Type<=0) [RHS<=5]` | #11121 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11094, #11144, #11147, #11152, #11161, #11171, #11240, #11267 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11149, #11204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11259 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11213, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11132 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11174 `Ca <- (ID<=12, K<=0.4, Na<=0.7, Si<=1.2) [RHS<=5]` | #11119, #11120, #11271 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11188, #11189 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11217 `Ca <- (Al<=1.2, ID<=10, Mg<=1.2) [RHS<=5]` | #11136, #11138, #11140, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11141 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11219 `Ca <- (Mg<=1.2, Na<=0.9, Si<=1.2, Type<=2) [RHS<=5]` | #11146, #11150, #11202, #11220, #11223, #11263, #11266 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11176 `Ca <- (Al<=1.2, Mg<=1.2, Type<=0) [RHS<=5]` | #11162, #11163, #11164, #11169 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11182 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11187 `Ca <- (Al<=0.5, Ba<=0, Na<=0.9, Si<=0.3) [RHS<=5]` | #11198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11212 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=5]` | #11221 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11248 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11244, #11246, #11247 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11276 `Ca <- (Al<=0.4, ID<=11, Na<=0.6, Si<=1.2) [RHS<=5]` | #11272, #11273 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11293, #11310, #11324, #11352, #11373, #11380, #11383, #11386, #11413, #11433, #11434, #11443, #11444, #11446, #11447, #11474, #11481, #11514, #11544, #11595, #11597 | condizione ridondante × 14; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11472 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #11296, #11321, #11363, #11518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11298 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #11412, #11509, #11573 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11302 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #11410, #11520, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11367 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11334 `Ca <- (Al<=1, Ba<=0, Mg<=0.7, Si<=1.2) [RHS<=4]` | #11308, #11323, #11332, #11385, #11414, #11484, #11594 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11333, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11331, #11379, #11382, #11450, #11555 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11411, #11445, #11508, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11326, #11329, #11400, #11593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11327 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11449 `Ca <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11328, #11468, #11473, #11496, #11557 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11337 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #11330, #11335, #11336, #11384, #11387 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11522 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #11339, #11517 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11341, #11346, #11369, #11416 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11415, #11423, #11502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11350, #11515, #11599 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428, #11429, #11500 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11359, #11422 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11362 `Ca <- (K<=0.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=4]` | #11424 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11575 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Si<=1.2) [RHS<=4]` | #11364, #11365, #11376, #11464, #11577, #11579 | sbilanciata × 6 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11477, #11551 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11378 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11388, #11407, #11523, #11602 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11395, #11535 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11396 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #11408, #11486 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398, #11401, #11588 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11399 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=1.2, Type<=5) [RHS<=4]` | #11402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11406 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #11580, #11582 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11430 `Ca <- (Al<=0.4, K<=0.3, Na<=1.1, Si<=0.6, Type<=0) [RHS<=4]` | #11419, #11431 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11510 `Ca <- (Al<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11435, #11482, #11492, #11512 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11479, #11494, #11532, #11546, #11569 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11560, #11561, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11556 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11448, #11565 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11454 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11456 `Ca <- (ID<=12, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11460 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #11462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11493, #11533, #11550, #11566, #11584 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11530 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #11591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11578 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=1) [RHS<=4]` | #11536, #11540 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11576 `Ca <- (Al<=0.2, ID<=12, Na<=1.2, Si<=0.5) [RHS<=4]` | #11537, #11541 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11613 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #11840, #11909, #11976, #12107, #12246, #12256 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11614, #11619, #11624, #11908, #12253 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11681, #11905, #11937, #11967, #11982, #12073, #12199, #12359, #12433 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #11616 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=3]` | #11622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12360, #12399, #12459 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11620 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11623 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.3, Na<=0) [RHS<=3]` | #12396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11625 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #11989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #11783, #12010, #12161, #12408, #12411 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11632 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #12064, #12214, #12325 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #12299 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #11686, #12392, #12393 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11758, #11761, #11920, #11942, #12381, #12383, #12386, #12395, #12400, #12451, #12462, #12463 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11845, #11881, #12371, #12387 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11641, #11948, #12039, #12385, #12496 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12180 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #11647, #11648, #11649, #12469 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12472 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11653, #11712, #12008, #12069, #12309, #12318 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11873, #12002, #12007, #12053, #12303 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12316 `Ca <- (ID<=10, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=3]` | #11655, #11656, #12006, #12317 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #12324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11658, #11805, #12070, #12323 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733, #12120 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725, #12367 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11663, #11667, #11728, #11753 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11665 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Type<=0) [RHS<=3]` | #11998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #11717, #11718, #11743, #11744 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11670, #11671, #11793, #12049, #12304, #12479, #12480 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11676, #11680, #11936, #12080, #12487 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11882 `Ca <- (K<=0.4, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=3]` | #11679 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11682, #12489 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12158, #12187, #12473 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11768, #11778, #11860, #11861, #12219, #12252, #12279 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11822 `Ca <- (Al<=1.2, K<=0.9, Mg<=1.1, Na<=1, Si<=0.9) [RHS<=3]` | #11688, #11695, #11766, #11810, #11812, #11826, #11836, #11841, #11886, #11887, #12153, #12154, #12195, #12327, #12328, #12329, #12339 | sbilanciata × 9; condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11834 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12100 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=3]` | #11691, #11775 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11890 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #11692, #11892 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12284 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #11693, #11771, #11773, #11813, #11835, #11848, #11856, #11865, #11893, #12241, #12272, #12273, #12290, #12331 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12432 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11696, #11872, #11876, #12194 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12276 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #12018, #12227 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11698, #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11699 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #11705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12078 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11700, #11702, #11941, #12014, #12016 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11885 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=3]` | #11701, #11704, #11871, #11943, #11945, #11947, #12269, #12291 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #11957 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11707, #11708, #11709, #11874, #12005, #12326 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11710, #11803, #12003, #12418, #12419, #12421, #12423 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11711, #12004 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11794 `Ca <- (Al<=1.2, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=3]` | #11713, #11791, #11875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #11735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11737, #11742, #12142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11730 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #11732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12137 `Ca <- (K<=0.3, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #12140, #12147 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #11748, #11932, #12149 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11921 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11754, #11928 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11755, #11756, #12139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11759 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #11956, #12464 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12268 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.1, Si<=1) [RHS<=3]` | #11763, #11770, #11772, #11777, #11847, #11849, #11852, #11853, #12033, #12091, #12266, #12267, #12330, #12337 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #11767 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12431 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #11769, #11850, #11895, #12095, #12198, #12333, #12372 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #11832, #11868, #12345, #12349 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #11780, #12052, #12229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12474 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #11781, #11787, #12048 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #11784, #12056, #12059, #12109, #12236, #12409 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11786 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11792, #11964, #12054, #12055, #12057, #12058, #12235, #12237 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #11789, #12011, #12111 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790, #12404, #12481 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11797 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #12405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11798 `Ca <- (Al<=0.8, ID<=12, Si<=0, Type<=0) [RHS<=3]` | #11955, #12181, #12188, #12406 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12182, #12415 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12183, #12416 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #11806, #12425, #12426 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #11807, #12305 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11809 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.2, Si<=1.2) [RHS<=3]` | #11901, #12093, #12150, #12197, #12439 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11811, #11946 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11814, #11816, #11897, #11975, #11978, #11981, #11992, #12245, #12247, #12262, #12332, #12336, #12373, #12436, #12437 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11815, #11821, #11894, #12193, #12242, #12335 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11817, #11866, #11878, #12225, #12243, #12251, #12295, #12485 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #11818, #11823, #11827, #11851, #12043, #12156, #12196, #12204, #12428 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12466 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=3]` | #11819, #11844, #11977, #12364, #12365 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12493 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Si<=0.6, Type<=3) [RHS<=3]` | #11820, #11843, #12094, #12192, #12344, #12484, #12495 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11824, #11830, #11831, #11867, #11869, #12201, #12494 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11842, #12283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11828, #11859, #11864, #11877, #12045, #12200, #12285, #12341, #12343, #12348, #12492 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870, #12017, #12099, #12340, #12346 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11837 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=3]` | #12105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #11838, #12088, #12089, #12264, #12448 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #11846, #12101, #12294, #12394 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11880 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #11854, #11855, #11879, #12338 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12280, #12491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11884 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12047, #12490 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12353 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #11888, #11889, #12239, #12240, #12351 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12249 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12254 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11896, #12244, #12334, #12486 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12263 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.9, Na<=1.2, Type<=1) [RHS<=3]` | #11898, #11899, #12255 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12438 `Ca <- (Al<=0.3, Ba<=2, K<=1.2, Mg<=0, Na<=1.2) [RHS<=3]` | #11900, #12090 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11906 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1.2, Type<=3) [RHS<=3]` | #11902, #11903, #11907, #12152, #12155, #12205, #12440, #12446 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11966 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #11904, #11968, #12021, #12434, #12444 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12257 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #11910, #12261 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11911 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=3]` | #11915, #12258, #12259 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11912, #12445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11913 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #12202, #12435, #12447 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11914, #12022, #12096, #12097, #12102, #12103, #12217, #12222, #12248, #12270, #12281 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11916 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #11923, #11944 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12035 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #11918, #12449 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #12000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12079 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #11939, #12072, #12077, #12082, #12190 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #12116, #12118 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11951 `Ca <- (K<=0, Na<=1.2, Si<=0) [RHS<=3]` | #12233, #12476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #11960, #12221 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11990 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11965, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12218, #12260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11973, #12441, #12442, #12443 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11985 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11980, #12226 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12354, #12458, #12460, #12461 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11999 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12298 `Ca <- (ID<=12, Mg<=0.2, Na<=0.2) [RHS<=3]` | #12012, #12159, #12311, #12315, #12322 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087, #12277, #12292 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12027 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #12126, #12129, #12145 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356, #12453 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #12366 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12044 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=3]` | #12151 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12164, #12420, #12424 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12081 `Ca <- (Al<=0.5, Ba<=2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #12173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12085 `Ca <- (Al<=1.2, Ba<=2, Mg<=0, Na<=1.2, Si<=0.9) [RHS<=3]` | #12083, #12086 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12084 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #12092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #12098, #12134, #12361, #12362 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12114 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.2, Na<=1.1) [RHS<=3]` | #12112, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12135 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #12350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308, #12320 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12165 `Ca <- (Al<=0.9, ID<=12, K<=0.1, Na<=0.8) [RHS<=3]` | #12313, #12321 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12379 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12189, #12203, #12380, #12388, #12482 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #12410 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12301 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #12468 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12352 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12382, #12488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #12384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12368 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #12357, #12397 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12369 `Ca <- (Al<=0.8, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12376 `Ca <- (Mg<=0.2, Na<=1.2, Si<=0) [RHS<=3]` | #12378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12413 `Ca <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.6) [RHS<=3]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13611, #13725 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13876 `Ca <- (ID<=4, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12505, #12853, #13102, #13639, #13961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #13649, #13869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13973 `Ca <- (Al<=0.2, ID<=12, K<=0, Si<=0.7) [RHS<=2]` | #12508, #12840, #13972 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12516, #12792, #12795, #13279, #13432, #13681 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12831, #13296, #13888, #13983, #14065 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12519, #12585, #12586, #12587, #12588, #12589, #12590, #12591, #12592, #12593, #12823, #12824, #12825, #12826, #12827, #12828, #13685, #13688, #13889, #13890, #13891 | condizione ridondante × 21 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #13283, #13431, #13560 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12809 `Ca <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=2]` | #12523 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #13303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #13304, #13982 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12526, #13612, #14018 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #13314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12530 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #12535, #13201, #13460, #13925, #14003 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12532 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13635 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12533, #12614, #12617, #12621, #12622, #12917, #12957, #13247, #13250, #13317, #13517, #13524, #13528, #13666, #13898 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #13213, #13277, #13638 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12538 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #12695, #12898, #13388, #13520 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12727, #13006, #13212, #13222, #13270, #13325, #13397, #13472, #13637, #13785, #13792, #13907, #14013, #14026 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #12540 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0) [RHS<=2]` | #12750, #12763, #12929, #13267, #14055 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12542, #12842, #12843, #13284, #13910 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12543 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #13065, #13067, #13069, #13071, #13255, #13256 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13252 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #12544, #13581, #13793, #14061 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13722 `Ca <- (Al<=0.5, ID<=12, Si<=0) [RHS<=2]` | #12545, #12607, #12775, #12927, #12928, #13229, #13571, #13800 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #13541, #13981 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12551, #12845, #13949 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12553, #12560, #13428, #13682, #13741 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #13436, #13448, #13687, #13744 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13692 `Ca <- (Al<=1.2, ID<=12, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12555, #13691, #13747 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12556, #12814, #13301, #13536, #13625, #13684, #13739, #13815 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12558 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=2]` | #12557, #13694, #13699, #13750, #13807 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12559, #12564, #13701, #13702, #13703, #13704, #13706, #13712, #13753, #13812 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #12561, #13280, #13281, #13288, #13693, #13709 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #13713, #13754 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12563, #12807, #13708, #13711, #13746, #13810 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13554 `Ca <- (Al<=0.7, Ba<=0, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #12565, #13298, #13553, #13555 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12567 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #12710, #12904, #13401 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13626 `Ca <- (Fe<=0, ID<=12, K<=0.5, Si<=0) [RHS<=2]` | #12569, #12576, #13258, #13259, #13405, #13408, #13409, #13617, #13805, #13806 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12760 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #12570, #12863 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12571, #12829 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12572, #12780, #12830 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12574 `Ca <- (Ba<=1, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #12575, #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581, #13363, #13887, #14057 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12582 `Ca <- (Ba<=1, ID<=1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13364, #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12600 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #12785, #13572 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12601 `Ca <- (Al<=0.5, K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #13904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12603 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #13526 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12606 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #12604, #12833 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12610 `Ca <- (ID<=10, K<=1.2, Mg<=0, Si<=0.2) [RHS<=2]` | #12844 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12869 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12612, #12669, #12867, #12893, #12894, #12918, #13022, #13138, #13139, #13140, #13591, #13837 | condizione ridondante × 7; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13231 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #12613, #12615, #12620, #12623, #12692, #12701, #12770, #12868, #12891, #12932, #13005, #13079, #13181, #13242, #13374, #13375, #13505, #13594, #13596, #13668, #13670, #13671, #13795, #13940, #14042 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #13145, #14070 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12625, #13423, #13531, #13989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12629 `Ca <- (Al<=1.1, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #12628, #12638, #12841, #13108, #13110, #13686, #13690 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13356 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #12631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12632, #13339, #13365, #14060 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12633, #13342 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12634 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12636, #14020 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #12635, #12637, #13103, #13107, #13260 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12639 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640, #12803 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12645 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #12654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12646, #12652, #13109 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263, #13264 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12650, #13871 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13104, #13105 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #12653, #13873 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12728, #13037, #13051, #13052, #13053 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13043 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12657, #12658, #12666 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13825 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #12659 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #12660, #13047, #13823, #13824, #13826, #13827, #13828, #13829, #13830 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13818 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #12661, #12662, #12663, #12664, #12665 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #12667 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12668, #12670, #12671, #13136, #13141, #13243, #13845, #13848 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13914 `Ca <- (Al<=0.9, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=3) [RHS<=2]` | #12672, #13046 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13819 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.7, Type<=3) [RHS<=2]` | #12674, #12675, #13034 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13895 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #12676, #12707, #12954, #12977, #12978, #13077, #13198, #13728, #13787 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12677, #13074, #13115 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13849, #13855, #13862, #13867 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12712 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12680, #12887 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13196, #13987, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12682 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.7, Si<=1.2, Type<=2) [RHS<=2]` | #13205, #13207, #13630, #13831, #13916, #13996 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12716 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=1.1) [RHS<=2]` | #12683, #12684, #12717, #12730, #13019, #13020, #13513, #13833, #13834 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12700 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #12685, #12989 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12687, #12722, #13369, #13629, #13633, #13765, #13767, #14006 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12688, #12874 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12691 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #12706, #12711, #12754, #12942, #13134, #13393, #13394, #13858, #13859, #13860 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13931 `Ca <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13193, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12699, #13210 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12697 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13507 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #12703, #13028, #13058, #13062, #13402, #13404, #13820, #13839, #13861 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12705, #12734, #12735, #12736, #12737, #12753, #12757, #13035, #13036, #13491, #13492, #13493, #13518 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #12725 `Ca <- (Ba<=0, K<=1.2, Mg<=0.4, Na<=1, Si<=0.9) [RHS<=2]` | #12708, #12755, #13462 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12709 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #13209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13064, #13590, #13597, #13913, #13991 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12714, #12912, #12913, #13127, #13759, #13766 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12715, #12743, #13018, #13055, #13857 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12926 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12723, #12877, #12921, #12933, #13169, #13395, #13475 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12720, #12885, #13478 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14039 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12726, #12745, #12746, #12930, #13206, #13511, #13737 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #12756, #13484, #13636, #13777 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13508 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #12731, #12733, #12739, #12749, #13050, #13056, #13488, #13495, #13500, #13501, #13503, #13504, #13856 | sbilanciata × 10; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12732, #13031, #13038, #13490, #13817, #13853 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #12738, #13202, #13842, #13923, #13924, #13927, #13997, #14002 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016, #13994 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #13499, #13502 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12751, #13273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12752 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #13391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12761 `Ca <- (Al<=0.4, K<=0, Na<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #12866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12764, #13266, #13578, #13579 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12768, #12931, #12963, #12967, #12968, #12969, #13143, #13180, #13313, #13371, #13385, #13422, #13427, #13506, #13667, #13669, #13936, #13956, #13986 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13570 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12781 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #12779, #12784 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12789, #13086, #13094, #13587, #13770, #13781, #14079, #14080 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #12788, #14078 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13106, #13347, #13577, #13603 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13294, #13429, #13535, #13641, #13683, #13738, #13974 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #13696, #13945 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13707, #13809 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #13710, #13811 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305, #13353, #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13715, #13716, #13814 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13942 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12818, #12834, #13285, #14062, #14063 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #12820, #12854, #13355, #13874, #13959 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #12821, #12848, #12849, #12850, #13282, #13955, #13979, #13980, #14092, #14093, #14094 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12832, #14095 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12836 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12837, #12839, #13287, #13950, #14064 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12838 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12851 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #13361, #13362, #13647, #13960 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #12856 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13454 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=2]` | #12857, #13204 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008, #13027, #13844 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12860, #13334, #13760, #13761 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12861, #13786 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13329 `Ca <- (Al<=1.1, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12862, #13316 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12864 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #14071, #14077 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12915 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #12870, #12872, #12897, #12916, #12924, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13182, #13183, #13184, #13185, #13186, #13663, #13675, #13676, #13835, #13838, #14072 | condizione ridondante × 13; sbilanciata × 10 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12873 `Ca <- (Al<=1.1, K<=1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13142, #13144, #13166, #14074 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474, #13494 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12878 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12889, #13135, #13476 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12881, #12883, #13147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13480 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12882, #12937, #13482 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13847 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12888 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #13457, #13515 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12935 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.2) [RHS<=2]` | #12890, #12910, #13125, #13126, #13128, #13133, #13159 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12892, #12940, #12943, #12944, #13014, #13015, #13057, #13170, #13176, #13187, #13188 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13843 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12902, #12903, #13121, #13123, #13157, #13171, #13172, #13174, #13175 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12907 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #12905, #12908, #12909, #12938, #13013, #13120, #13124, #13189 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12906, #13148, #13214, #13756, #13783, #13863 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12984, #13156, #13822 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13164, #13846, #13852 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13168 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12936, #14091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13321, #13993 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12941 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031, #14044 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13893 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12953 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12955 `Ca <- (Al<=0.5, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #13081, #13082, #13084, #13087, #13119 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12959, #13780 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12960 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=1.2, Type<=3) [RHS<=2]` | #12964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13330 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #12961, #12992, #12993, #12994 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13245 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #12970, #13096, #13165, #13527, #13661, #13672, #13797, #13799, #14035, #14045 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13939 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13426, #13937, #13988, #14086 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13076 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12975, #12991, #13075, #13085, #13088, #13098, #13116, #13117, #13118, #13152, #13154, #13160, #13161, #13162, #13177, #13191, #13192, #13390, #13400 | condizione ridondante × 13; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #12979, #12990, #13091 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12988 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13794 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13372, #13798, #14027 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13007 `Ca <- (Al<=0.5, Ba<=1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14001 `Ca <- (Al<=1.1, Ba<=1, K<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #13010, #13011, #13592, #13599 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13510 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=2]` | #13017, #13059, #13509, #13514 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13840 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=4) [RHS<=2]` | #13024, #13048, #13866 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #13030, #13851 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13487 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=2]` | #13033, #13040 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13044 `Ca <- (Al<=0.4, Ba<=1, K<=1.2, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #13061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13854 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Na<=1.2, Si<=0.6, Type<=4) [RHS<=2]` | #13045, #13060 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14009 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13073, #13114, #13755, #13773, #13774, #13791 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13093 `Ca <- (K<=0.3, Mg<=1.2, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #13089, #13092, #13149, #13151, #13153, #13158, #13163, #13178, #13179, #13763, #13779, #13782 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13090 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #13095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13097, #13775, #13789 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #13099, #13190, #13732, #13778, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13100 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13340 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13101, #13344, #13348 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13122 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #13173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13841 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13132, #13865 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #13195, #13425, #14076, #14081, #14083 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13208, #13919 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13211, #13276, #13331, #13900, #14004 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13216 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #14011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13459 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Si<=1.2) [RHS<=2]` | #13217, #13461, #14012 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13218 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13220, #13921 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13224 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #13227, #13233, #14066, #14088, #14089 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13253, #14050 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13268 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #13580, #13584, #13677, #14034, #14041 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13915, #13999, #14000 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13445 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #13278, #13290, #13698, #13705 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13286 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13447, #13714, #13813 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13406, #13533, #14051 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13295 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13534, #13740 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13300, #13537 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13557 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.6, Na<=0.3) [RHS<=2]` | #13299, #13545, #13548, #13749 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13439 `Ca <- (ID<=10, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14032 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=2]` | #13318, #13901 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #14008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #13320, #13421, #13903 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13634, #13757, #13758, #13762, #13772 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #13452, #13471 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13341 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #13343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13354 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #13345 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13450 `Ca <- (ID<=12, K<=0.3, Si<=0) [RHS<=2]` | #13350, #13878 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13724 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #13367, #13430 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #13463, #13473, #13512, #13521, #13530 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #13381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13399 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=1, Si<=1.2, Type<=1) [RHS<=2]` | #13398, #13403 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #14040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13984 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13465 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.4, Si<=1.2) [RHS<=2]` | #13451, #13466 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #13496, #13665 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13519, #13832, #13917, #13920, #13922 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13551 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13547, #13751 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13549, #13550, #13752 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13662 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #13588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #13593, #13598, #14067, #14085 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673, #13680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13615 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.2) [RHS<=2]` | #13872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13995 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13631, #13918, #13926, #14007, #14010 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13648 `Ca <- (Ba<=1, ID<=12, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #13659, #13743 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13650 `Ca <- (Ba<=0, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #13654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13653 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #13652, #13655, #13656 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13736, #13776, #13788, #13906 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #13885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13912 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14099, #14112, #14125, #14227, #14235, #14375, #15258, #15766 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14369, #14371, #14378, #14386, #14394, #14479, #14671, #14709, #15229, #15231, #15550, #15602, #15615 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #15502 `Ca <- (ID<=12, K<=0.1, Si<=0, Type<=0) [RHS<=1]` | #14101, #14381, #14382, #15760 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14385, #14710 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14103, #14366 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14104 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14367, #14708 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14365, #14397, #14399, #15298, #15781 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14108, #14308 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14109, #14309, #14628, #14635 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14119, #14205, #14310, #14314, #14503, #14644 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14111 `Ca <- (Al<=0.2, ID<=3, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #14201, #14502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14113, #14535, #14637, #15561, #15599 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14500, #15239 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14116, #14501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14139, #14313, #14521, #14579, #15186, #15226, #15678 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14129, #14137, #15191, #15250 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14122, #14145, #14260 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14315, #15252 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #15187, #15254, #15343, #15434 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #15236, #15600 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #15240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14592, #15185, #15273 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14318 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14147, #14149, #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14141 `Ca <- (Al<=0.6, ID<=7, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15300 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14146 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14150 `Ca <- (Al<=0.5, ID<=8, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15367, #15419, #15653 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377, #15393 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15392, #15415, #15620, #15814 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14329, #14703, #15166, #15167, #15168, #15170, #15349, #15422, #15849 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15514 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #14159, #14325, #14326, #15318, #15455, #15593 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14161 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #15247, #15690, #15698 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15307 `Ca <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0) [RHS<=1]` | #14164, #14383, #14658, #14678, #14707, #14747, #14808, #14827, #14838, #14870, #15589, #15744, #15745, #15746, #15846, #15857 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14165, #14189, #14702 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #15509, #15512, #15752 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14168 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14311 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14171 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #14169, #14170, #14174, #14657, #14659, #14660, #14661, #14662 | sbilanciata × 8 |
| RHS=Ca, soglia 1 | #14172 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #14173, #14188, #14217, #14245 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14713, #14714, #14715, #14721, #15507, #15508, #15605, #15607, #15610 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14243, #14247 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #15757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14183, #14271, #14273, #15270, #15309, #15438, #15518, #15669, #15755, #15853 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #15265 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15782 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #14190, #14408, #14409, #14411, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15663, #15754, #15787, #15910, #15911, #15912, #15913 | condizione ridondante × 17; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15551 `Ca <- (Al<=0.6, ID<=10, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #14191, #14555, #14556, #14655, #15545, #15548, #15549 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14192 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14193 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #15556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15547 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14194, #14287, #14292, #14300, #14301, #14585, #14586, #14616, #14624, #14627, #14639, #14640, #14641, #15693 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15176, #15182, #15336, #15341, #15342 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #14549, #14686 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14199, #14297, #14606, #15188, #15189, #15558 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15315, #15345, #15601 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14203, #14281, #14553 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14992 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.2, Si<=0.2) [RHS<=1]` | #14204, #15171, #15321, #15322, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14224 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14218, #14248, #14498 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14222 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223, #14238, #14257 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14230 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14225, #14231, #14239 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14250 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14226, #14514 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15233 `Ca <- (Ba<=1, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14228, #14505, #15259 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15436 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14229, #15431, #15432, #15501 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15261 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14232 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15263 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14234, #14258 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14240 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14242, #14249 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15691 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14252, #14254, #14515, #15686, #15736 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15689 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14253, #15685, #15737 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14509 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #14255, #14508, #15749, #15750 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14511 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1]` | #14256, #14507, #14516, #15748 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14519 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.8, Si<=0.4, Type<=0) [RHS<=1]` | #14259, #14513 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14267 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14269, #15433, #15577 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14403, #15314, #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14277, #14299, #15163, #15330 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14278 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #15325 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14285 `Ca <- (ID<=12, K<=0.4, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14283, #14284, #14610, #14620, #15720 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14286 `Ca <- (ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14559, #15674 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14289, #14583, #14593, #14598, #14622, #15177, #15192, #15197, #15204 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15194 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=1]` | #14290, #14625 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14619 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14291, #14570, #14574, #14601, #15328 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14293 `Ca <- (ID<=12, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #14305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15218 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14294, #15207 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14591 `Ca <- (Al<=1.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=1]` | #14296, #14618 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14298 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14302 `Ca <- (ID<=12, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14578, #14595, #14623 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14316 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14679 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14324 `Ca <- (ID<=7, K<=1.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14651 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14692, #15697 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14330 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #14697, #15221 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14332, #14334, #14343, #14344, #14346, #14356, #14358, #14363, #14895, #14919, #14980, #14985, #15372, #15379, #15382, #15471, #15472, #15475, #15635, #15800 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #14335 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15130 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #14336, #14341, #14350, #14355, #14359, #14455, #14746, #14748, #14765, #14767, #14773, #14785, #14797, #14833, #14837, #14841, #14846, #14861, #14869, #15007, #15009, #15010, #15131, #15156, #15160, #15374, #15710, #15789, #15859, #15888, #15893 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14338 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #15406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14892, #14893, #15465 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #14349, #15462, #15794 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14345, #14361, #14766, #14774, #14775, #14776, #14777, #14786, #15033, #15060, #15061, #15062, #15354, #15487, #15488, #15527 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900, #15469 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14351, #14799, #14805 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14763 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14758, #15038 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14907, #15040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14790, #14798, #14832, #15075, #15116, #15117, #15118, #15119, #15896 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #15762 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.2) [RHS<=1]` | #14368, #15320 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14374, #14377, #14379, #14380, #14407, #14550, #14558, #15230 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15773 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #14384, #14406 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14392, #14404 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15301 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #14398, #15515, #15758 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14405 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15788 `Ca <- (Al<=0.7, ID<=1, K<=1.2, Si<=0.4) [RHS<=1]` | #14410, #15521 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14939, #14975 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14974 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14415 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14924, #14958 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14441, #14970 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14418, #14912, #14942 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14932 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #14419, #15479 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14977 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #14422 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14435 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #14423, #14433, #14434 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14424, #14425, #14937, #14945, #14949, #14968, #15817 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15700 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=1]` | #14426, #14436, #14440, #15702 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14427, #14428, #14960 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14429, #14940, #14956 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14989, #15532, #15705, #15811 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15376 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.8) [RHS<=1]` | #14439, #14447, #14967, #14988, #14990, #15373, #15380, #15478, #15486, #15645 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14906 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.1, Si<=0.2) [RHS<=1]` | #14442 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15861 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14448 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #14877, #15089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856, #14878 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15538, #15633, #15648, #15649 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14459 `Ca <- (Ba<=1, K<=0, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=1]` | #14670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14461 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #14465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14483, #14737, #14745, #14828, #14829, #15862 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14487, #14649, #14917 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14499 `Ca <- (Ba<=0, ID<=4, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14506, #14590 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #14510, #15510, #15511 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #15351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14540 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #14725, #14726, #15915 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14542 `Ca <- (ID<=12, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14541, #14544, #14545 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14717, #14718, #14719, #14720, #15907, #15908, #15914 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14547 `Ca <- (ID<=7, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15203 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14548, #15179, #15201 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14552 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14554, #14647, #14654, #14672, #15172, #15180, #15552 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562, #14682 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14563 `Ca <- (Al<=0.2, ID<=7, K<=1.2, Mg<=0.9, Na<=0.8, Si<=1.2) [RHS<=1]` | #14631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14564, #14565, #14566, #14567, #14648, #15329, #15454, #15617 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14663 `Ca <- (Al<=0.4, ID<=11, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14568, #14664, #15202 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #14581, #14582, #15721 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14572 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=1]` | #15326 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14575, #14621 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15219 `Ca <- (ID<=7, K<=0.4, Mg<=0, Na<=1.2, Si<=0.5) [RHS<=1]` | #14576, #15181, #15183 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14587 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #14636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14588, #15210 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14589, #14602 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15241 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14596, #15248, #15249 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14597 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15225 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14599 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15211 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14600, #15206, #15224 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14689 `Ca <- (Al<=0.5, ID<=10, K<=1.2, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14608, #14612 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14690 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14609, #14613, #14632 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14611, #15212 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14677 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14615 `Ca <- (Al<=1.2, ID<=10, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.5) [RHS<=1]` | #14617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14630 `Ca <- (Al<=0.3, ID<=7, K<=1.2, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #15327 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14633 `Ca <- (Al<=0.3, ID<=6, K<=1.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14656 `Ca <- (Al<=0.7, ID<=12, K<=0, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14642 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14646 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14666 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #14696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15780 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #14680 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15609, #15611 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14694 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.2, Si<=0.3) [RHS<=1]` | #15214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14695 `Ca <- (Al<=0.7, ID<=6, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #15227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14698 `Ca <- (Al<=0.5, ID<=2, K<=1.2, Mg<=0.2, Si<=0.4) [RHS<=1]` | #14699, #15220 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15574 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14711, #14712, #15575, #15613, #15675, #15687 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14793 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #14728, #14818 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14729, #14840, #14843 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14735 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #14743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14741, #14976, #15031, #15065 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14752 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #14770, #14771, #14772, #15895 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14779, #14783, #14817, #15063, #15064, #15067 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14811, #14987, #15039 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14844 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #14757, #15894 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14761, #15891, #15900, #15905 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14764 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #14834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #15066 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #15404 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14803, #14814 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15642 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14807 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14813, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14812 `Ca <- (Al<=0.6, K<=1.2, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #14831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14816 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15656, #15657 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15414, #15418, #15421, #15655 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15845 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #14851, #14866, #14868, #14885, #15397, #15639 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14855, #15368 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15161 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #14862, #14863, #14865, #14872, #15362, #15364, #15375, #15708, #15709, #15833, #15834, #15874, #15876, #15887, #15898, #15901 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14867, #14884, #15365 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14871, #15466, #15659, #15863 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14873 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14875, #14883, #15008, #15278, #15308, #15467, #15592, #15711, #15830 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14888 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #14889, #14894, #15463 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901, #15464, #15491 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14897, #14918, #14935, #15474, #15476, #15477, #15482 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15816 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #14898, #14921, #15706, #15815 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #14902, #15484 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14903 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14905 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14929, #14973 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14923, #14934 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14910 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #15481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15400 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14913 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #14920, #15468, #15470, #15636 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15807 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14933, #14955, #14964 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15806 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14938, #14952, #14953, #15396 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14944 `Ca <- (Al<=0.5, Ba<=0, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=1]` | #14951, #14957, #14978 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15401 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #14946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14950, #14954 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15317 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #14963, #15407 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15790 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14971 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14986, #15489, #15490 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15570, #15571, #15579, #15904 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #14996, #15005, #15080, #15102, #15106, #15110, #15120 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14999 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15069, #15094, #15621 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15000, #15001, #15076, #15081, #15583 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15035, #15121 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15013 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15023, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107, #15582 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15086, #15087, #15875, #15886 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15128, #15897, #15899 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #15018, #15021 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15104 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105, #15108 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15028, #15199 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15030 `Ca <- (Al<=0.8, Ba<=0, Fe<=0, ID<=1, Si<=0.4) [RHS<=1]` | #15423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15034 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15037, #15082 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15041, #15042, #15044, #15045, #15050, #15133, #15623, #15624, #15626 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15587 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15046, #15134, #15586, #15627 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15884 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #15048, #15049, #15073, #15870, #15880 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15056 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15054 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #15055, #15631 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15068, #15091, #15113 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15630, #15638 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15077 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15078 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15867 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #15124 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15137 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #15837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15151 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #15860 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15159 `Ca <- (Al<=0.2, K<=0, Mg<=1.2, Si<=0.1) [RHS<=1]` | #15444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15223 `Ca <- (ID<=6, K<=1.2, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #15269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15564 `Ca <- (Al<=0.5, ID<=3, K<=1.2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15242, #15565 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15243 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #15264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15244, #15742, #15747, #15751 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #15253, #15428, #15562, #15576 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #15704, #15801 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15591 `Ca <- (K<=0.3, Mg<=1.2, Na<=0.1, Si<=0) [RHS<=1]` | #15294, #15764, #15847, #15852, #15856 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15331 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #15658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15596 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #15337 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15348 `Ca <- (ID<=1, K<=1.2, Mg<=0.4, Na<=0.8) [RHS<=1]` | #15505, #15772 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15381, #15387, #15388, #15389, #15402, #15541, #15644 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15384, #15618 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15386 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15395, #15824 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #15399, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15435 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15437, #15500 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15779 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #15506, #15665 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15869 `Ca <- (Al<=0.1, K<=1.2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15529, #15537, #15890 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15667 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0) [RHS<=1]` | #15533, #15831, #15832, #15843 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15536 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #15534, #15535, #15540, #15629, #15877, #15879, #15883, #15889 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15581 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #15906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15603 `Ca <- (Al<=0.7, Ba<=1, ID<=12, K<=0, Mg<=1.2, Si<=0.4) [RHS<=1]` | #15614, #15713 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15604 `Ca <- (Al<=0.7, Ba<=0, ID<=12, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #15616, #15738, #15739 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15608 `Ca <- (Al<=0.8, Ba<=1, ID<=12, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15634 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15661 `Ca <- (ID<=2, K<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #15763, #15768, #15769, #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15692 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15725, #15726, #15728, #15734 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15699 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #15701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15799 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #15703 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15730 `Ca <- (Al<=0.9, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=0.8, Si<=0.6) [RHS<=1]` | #15714, #15729, #15732, #15733, #15740, #15741 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #15718 `Ca <- (Al<=1.2, Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #15724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15722 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15826 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #15839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15873 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15882, #15902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #15920, #15969, #16051 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #15978, #15986, #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16030, #16189, #16271 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15985, #16458, #16466 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16133 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #15957, #15979, #16330, #16426 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #15960 `Ca <- (Al<=0.1, ID<=3, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #16279, #16494 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15967 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16368, #16441, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #15980, #16338 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15996 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #15997, #16035, #16036, #16039, #16041, #16042, #16043, #16048, #16049, #16058, #16079, #16080, #16081, #16082, #16083, #16084, #16085, #16086, #16094, #16100, #16102, #16103, #16105, #16116, #16117, #16119, #16120, #16141, #16156, #16216, #16217, #16218, #16224, #16226, #16229, #16280, #16286, #16287, #16288, #16289, #16290, #16333, #16335, #16336, #16339, #16346, #16362, #16367, #16382, #16386, #16389, #16404, #16411, #16443, #16444, #16448 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 0 | #15998 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16050, #16062, #16121 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16188 `Ca <- (Al<=0.3, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16191 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16090 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #16029, #16098, #16192 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16052 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16151, #16164, #16215, #16405, #16431, #16435 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16060 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16350 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16291 `Ca <- (ID<=1, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16092, #16292, #16473, #16476 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16402, #16486 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16409 `Ca <- (ID<=12, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #16140, #16201, #16307 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16220 `Ca <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #16142, #16187, #16211, #16326 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #16235 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16143, #16145, #16167, #16173, #16177, #16185, #16299, #16490 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16228 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #16148 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16149 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #16190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16150, #16155, #16225, #16237 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 0 | #16153 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #16160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16154 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16416 `Ca <- (ID<=10, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0) [RHS<=0]` | #16157, #16197, #16312, #16313, #16340 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16162, #16163, #16429 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16170 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16174 `Ca <- (Al<=0.1, ID<=12, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #16194, #16357, #16366 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16421 `Ca <- (ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #16199, #16208, #16297, #16327 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #16445 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #16236, #16246, #16450 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16239 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #16412, #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16295 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #16408, #16415, #16417, #16440, #16455, #16456 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #16331 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #16332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16344 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #16379 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16352 `Ca <- (Ba<=0, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #16355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16359 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16395 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16430 `Ca <- (ID<=3, K<=0, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=0]` | #16436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #16480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16500, #16501, #16502, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 3 | #16497 `Ba <- (Na<=1.2) [RHS<=3]` | #16499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16743 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #16507 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508, #16528 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16568, #16604 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16769 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #16515, #16519, #16593, #16636, #16644, #16645, #16764, #16790, #16792, #16851 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16520, #16521, #16523 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16573 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #16522, #16571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16826 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #16529, #16599, #16679, #16829 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16603 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16533 `Ba <- (Al<=0, Si<=1.2, Type<=1) [RHS<=2]` | #16638, #16774 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16534 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #16773 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16535 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=2]` | #16646, #16754, #16808 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16752 `Ba <- (K<=1, Mg<=1.2, Na<=1, Si<=1.2) [RHS<=2]` | #16536, #16594, #16637, #16651, #16755, #16781, #16786 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16537 `Ba <- (Ca<=3, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #16542, #16639, #16665 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16575, #16627, #16642, #16647, #16749, #16782, #16807, #16811 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16543 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #16544, #16751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16545 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16547 `Ba <- (Al<=0, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16657 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16697 `Ba <- (Al<=0.4, K<=1.2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16548 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16549 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.2, Type<=3) [RHS<=2]` | #16557, #16560, #16561, #16721, #16724 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16710 `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16576, #16655 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16563 `Ba <- (Al<=0.6, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16623 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16555 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #16722 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16661, #16698, #16772 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16577, #16633, #16656, #16730 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16605, #16818 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16675, #16716 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16581, #16763, #16778, #16805, #16831 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16582, #16620 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16690 `Ba <- (Al<=0.2, K<=0.7, Na<=1.2, Si<=0.2) [RHS<=2]` | #16586, #16687 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16628 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16589 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #16621 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16597 `Ba <- (Ca<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16663 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16746 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.2) [RHS<=2]` | #16598, #16659, #16678, #16684, #16719, #16720, #16756, #16767, #16791, #16809, #16810, #16827, #16830 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16728 `Ba <- (K<=1.2, Si<=0.2, Type<=1) [RHS<=2]` | #16600 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16601, #16606, #16608, #16731, #16819 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16750 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=2]` | #16607, #16785 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16614, #16618, #16715, #16841 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16713 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16779 `Ba <- (Mg<=1.2, Si<=0) [RHS<=2]` | #16619, #16670, #16815 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16762 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.2) [RHS<=2]` | #16632, #16654, #16658, #16685, #16689 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16635, #16753, #16784, #16787 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16640 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.2, Si<=0.3) [RHS<=2]` | #16806, #16824 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16643 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16650 `Ba <- (Al<=0.2, K<=0, Type<=2) [RHS<=2]` | #16771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16660 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #16702, #16776 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16804, #16816 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677, #16683, #16761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16680 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16691, #16692 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16693 `Ba <- (Al<=0.2, K<=1.2, Na<=0.7, Si<=0.7) [RHS<=2]` | #16695, #16696 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16712 `Ba <- (K<=1.1, Na<=0.8, Si<=1.2, Type<=4) [RHS<=2]` | #16705, #16706 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16714, #16733 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16717, #16738, #16747 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16745, #16758 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16788, #16852 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795, #16796 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16853 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #16854, #16893, #16946, #17335, #17424, #17456, #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16858, #16990, #17228, #17578 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17065 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17232, #17240, #17305 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #17058, #17247, #17546 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16865, #16879, #16934, #16968, #17060, #17073, #17250, #17281, #17298, #17341, #17395, #17484 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16867, #16869, #16931, #16932, #16933, #17352, #17539, #17542 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16868 `Ba <- (Al<=0.7, ID<=12, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #17526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #17153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16872, #17332, #17569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16875 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #17091, #17109, #17386, #17510 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16876 `Ba <- (Al<=0, Na<=0, Si<=1) [RHS<=1]` | #16917, #16918, #17026, #17036, #17172, #17200, #17223, #17433, #17438, #17563 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #16956, #17059, #17072, #17230, #17285, #17455 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17284 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16882, #17338, #17396 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17516 `Ba <- (Ca<=0, K<=0.1, Mg<=1.2) [RHS<=1]` | #16884, #16885, #16887, #16927, #17013, #17034, #17118, #17119, #17122, #17160, #17161, #17167, #17168, #17169, #17170, #17173, #17178, #17182, #17195, #17345, #17359, #17361, #17363, #17364, #17365, #17366, #17367, #17369, #17371, #17372, #17373, #17375, #17377, #17379, #17380, #17421, #17445, #17446, #17447, #17452, #17457, #17458, #17497 | condizione ridondante × 39; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16886, #16907, #16972, #17027, #17029, #17030, #17032, #17037, #17039, #17043, #17120, #17121, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17162, #17163, #17164, #17165, #17166, #17176, #17179, #17180, #17181, #17194, #17196, #17198, #17199, #17266, #17267, #17268, #17300, #17325, #17358, #17360, #17362, #17368, #17378, #17465, #17466, #17467, #17472, #17520 | condizione ridondante × 50; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17078 `Ba <- (Al<=0.1, Ca<=0, K<=0.2, Mg<=0.9) [RHS<=1]` | #16891, #17498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #16892, #17028, #17031, #17124, #17175, #17177, #17202, #17355, #17356, #17374, #17376, #17415, #17436, #17518 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17191, #17192 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #17552 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17205 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17110 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #17004, #17589 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #17010 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17209 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #16909, #16914, #17112, #17113, #17490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17506 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17213 `Ba <- (Al<=1.2, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #16915 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17314 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17320 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #17271, #17471 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #17197, #17269, #17553, #17554 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16922, #16942, #16945, #17003, #17008, #17311, #17481 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17315 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16924, #16941, #16943, #17270 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17001, #17009 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17015 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #16928, #17443, #17461, #17573 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17340, #17384, #17392, #17394 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17538 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.2) [RHS<=1]` | #16930 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17187, #17211, #17282, #17342, #17429, #17530, #17532 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17317 `Ba <- (Al<=1.2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #16944, #16973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #16950, #17064, #17231, #17253, #17511, #17521, #17575 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17235, #17543 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17237, #17544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17224 `Ba <- (Al<=1.2, Ca<=2, ID<=4, Na<=0.5) [RHS<=1]` | #16953, #17068, #17226, #17233 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16955, #17052, #17069, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17337 `Ba <- (Al<=0.2, ID<=12, K<=0.7, Na<=0.3) [RHS<=1]` | #16958, #17243 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17339 `Ba <- (Al<=0.1, ID<=11, K<=0.7, Na<=0.5) [RHS<=1]` | #16961, #16962, #17246 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16963 `Ba <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #17252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17488 `Ba <- (ID<=9, K<=1.2, Na<=0.8, Si<=0.9) [RHS<=1]` | #16976, #17189, #17489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17514 `Ba <- (Ca<=1, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986, #17388 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #16982, #17054, #17150, #17152, #17306, #17351 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17254 `Ba <- (Al<=0.7, Ca<=1, ID<=12, Si<=0.4) [RHS<=1]` | #16991, #17067 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16992, #17056, #17057, #17074, #17075, #17076, #17096, #17259, #17260, #17261, #17477, #17579 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16994 `Ba <- (Ca<=2, ID<=12, K<=0.4, Si<=0.2) [RHS<=1]` | #17275 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16995, #17479 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249, #17525 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16998 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16999 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17000 `Ba <- (Al<=1.2, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #17002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17287, #17418 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17006 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #17011, #17103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17018 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #17184 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17020 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17318 `Ba <- (Al<=0.4, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=1]` | #17021, #17145, #17215 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17022 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #17135, #17140, #17185, #17381 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17024 `Ba <- (Al<=0.3, Ca<=0, Na<=1.2, Si<=0.5) [RHS<=1]` | #17117, #17123, #17125, #17126, #17448 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17025, #17033, #17116, #17174, #17201, #17474, #17562 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17035 `Ba <- (Al<=0.6, Ca<=0, Na<=1, Si<=0.2) [RHS<=1]` | #17171, #17370, #17439, #17470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17459 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #17038, #17041, #17042, #17301, #17302, #17324, #17420, #17444, #17449, #17450, #17560 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17327 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #17040, #17451 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17050 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17049 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17051, #17493 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062, #17264, #17513 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17061 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5, Si<=1.2) [RHS<=1]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #17239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17503 `Ba <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17088, #17106 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17111, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17157 `Ba <- (K<=0, Na<=1.2, Si<=0) [RHS<=1]` | #17093, #17293, #17387, #17571 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17295 `Ba <- (ID<=12, K<=1.2, Si<=0.1) [RHS<=1]` | #17094, #17400 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #17136, #17469 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17154 `Ba <- (K<=0.9, Na<=0.6, Si<=0) [RHS<=1]` | #17141, #17333, #17422, #17565 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17147 `Ba <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #17206, #17309, #17508, #17564 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17478 `Ba <- (Ca<=4, ID<=8, K<=0) [RHS<=1]` | #17148, #17220, #17272, #17534 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17219, #17527, #17528, #17533, #17551 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17313, #17334 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17183 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17186 `Ba <- (Ca<=2, ID<=12, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17390, #17393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17496, #17517 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17294 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #17214, #17319 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17256 `Ba <- (Al<=0.3, Ca<=3, ID<=10, Si<=1.2) [RHS<=1]` | #17524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17576, #17577 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17286, #17391, #17547, #17548 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17288 `Ba <- (Al<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #17437, #17473, #17556 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17485 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17398 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #17536, #17537 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #17541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17637, #17659, #17660, #17661, #17662, #17663, #17673, #17674, #17675, #17676, #17698, #17699, #17700, #17703, #17737, #17738, #17739, #17789, #17790, #17791, #17792, #17793, #17799, #17800, #17801, #17802, #17811, #17812, #17813, #17814, #17850, #17878, #17884, #17885 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17595 `Ba <- (Al<=0.3, ID<=2, Na<=0) [RHS<=0]` | #17601, #17609, #17632, #17633, #17644, #17656, #17686, #17741, #17742, #17748, #17749, #17760, #17761, #17842, #17858, #17859, #17861, #17862, #17864, #17867, #17872, #17874 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17868 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17596, #17597, #17612, #17690, #17693, #17696, #17788, #17805, #17810, #17883 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #17695 `Ba <- (Al<=0.3, ID<=6, K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17598, #17667, #17672, #17689, #17692, #17732, #17734, #17787 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17599 `Ba <- (Al<=0.2, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #17670, #17731, #17735 | sbilanciata × 3 |
| RHS=Ba, soglia 0 | #17602 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #17838 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17819 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #17603, #17605, #17606, #17607, #17608, #17622, #17623, #17626, #17627, #17628, #17629, #17630, #17639, #17640, #17641, #17642, #17643, #17646, #17647, #17648, #17649, #17651, #17653, #17654, #17655, #17669, #17679, #17681, #17683, #17697, #17706, #17712, #17720, #17722, #17725, #17727, #17745, #17752, #17758, #17765, #17768, #17770, #17772, #17782, #17785, #17803, #17804, #17807, #17809, #17821, #17826, #17828, #17830, #17835, #17844, #17875, #17876, #17877, #17889 | condizione ridondante × 59 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17715, #17729, #17766, #17779, #17840 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17634 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17746, #17747, #17759 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17624, #17714, #17757, #17774, #17778 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17617 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #17620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17619, #17687, #17707, #17834, #17841, #17853 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17621 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #17723, #17762, #17818, #17837 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17635 `Ba <- (Al<=0.1, ID<=10, K<=0, Na<=1) [RHS<=0]` | #17843, #17890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17848 `Ba <- (Al<=0, ID<=12, K<=0.3) [RHS<=0]` | #17638, #17845, #17846, #17847, #17851 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17797 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17751 `Ba <- (Ca<=0, ID<=2, Si<=0.1) [RHS<=0]` | #17658, #17664, #17671, #17680, #17682, #17691, #17702, #17710, #17719, #17721, #17724, #17726, #17753, #17763, #17767, #17769, #17771, #17773, #17784, #17796, #17806, #17808, #17816, #17820, #17825, #17827, #17829, #17831, #17839, #17865, #17882 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17694 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17665, #17666, #17730, #17786, #17856 | sbilanciata × 5 |
| RHS=Ba, soglia 0 | #17668 `Ba <- (Al<=0.3, ID<=9, K<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17733, #17855 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17815 `Ba <- (Al<=0, ID<=12, K<=1.2, Si<=0.5) [RHS<=0]` | #17677, #17701, #17740, #17794, #17880 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17684 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #17685, #17886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17833 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #17688, #17783, #17852, #17854 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17832 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #17705, #17709, #17728, #17822, #17823 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17780 `Ba <- (Al<=0.1, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #17708, #17754, #17817, #17824, #17887 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17881 `Ba <- (Al<=0.1, Ca<=1, ID<=12, Si<=0.1) [RHS<=0]` | #17795 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17863, #17869 | sbilanciata × 2 |
| RHS=Fe, soglia 1 | #17894 `Fe <- (Ca<=12) [RHS<=1]` | #17892, #17893, #17896, #17897, #17898, #17900 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #17902, #17982, #17991, #18015, #18139 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #18017 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18102 `Fe <- (ID<=5, K<=1.2, Na<=0.3) [RHS<=0]` | #17905, #18164 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17944 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #17910, #17962, #17978, #18022, #18107, #18147 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17913, #17979, #18117 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17940 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17945 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18113 `Fe <- (Mg<=0.1, Si<=1.2) [RHS<=0]` | #17917, #18090, #18140 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17980, #18004, #18036 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17947 `Fe <- (Al<=0.7, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942, #18131 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17943 `Fe <- (Al<=0.2, Mg<=1.2, Si<=1.2) [RHS<=0]` | #17921, #17925, #17974, #18005, #18019, #18021 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18093 `Fe <- (ID<=9, Mg<=0.5, Na<=1.2) [RHS<=0]` | #17922, #17950, #17951, #17995, #18014, #18047, #18057, #18092, #18112 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17946 `Fe <- (Al<=0.4, Mg<=1.2, Si<=0.2) [RHS<=0]` | #17928, #17941 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #17969 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17932, #17933, #17963, #17965, #18116 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #17934, #18087 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #18059, #18069, #18138 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949, #17968 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18079 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #17953, #18018 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115, #18136 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17956 `Fe <- (Ca<=2, ID<=8, K<=0.7, Si<=0.7) [RHS<=0]` | #17971, #18103, #18122, #18126 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17957, #17970, #18045, #18123, #18128, #18173 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #17958, #18127, #18172 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17961, #17972, #17973, #18023, #18046, #18142 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #17960 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #18024, #18025, #18144 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17967 `Fe <- (Al<=0.8, Ca<=1, Na<=0, Si<=0.7) [RHS<=0]` | #18032, #18082 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18083 `Fe <- (ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17975, #18075 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17976, #17987, #18130, #18133, #18134, #18148, #18149 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17986 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17989 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=1.2) [RHS<=0]` | #18013, #18097, #18106, #18108 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18030, #18070 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18012 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #18101 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18028, #18091, #18121 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #18041, #18054, #18104 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18067, #18129, #18135 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18044, #18157 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18051, #18124, #18143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #18165 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18163 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18073 `Fe <- (Al<=0.3, ID<=12, Si<=0.4) [RHS<=0]` | #18171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18158 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #18160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18177, #18180, #18181, #18182, #18183, #18184 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #18187 `Type <- (Al<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18185, #18193, #18196 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 5 | #18197 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18186, #18188, #18195, #18200 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18235, #18238, #18248, #18262, #18264, #18280, #18287, #18291, #18298 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18263 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #18286, #18288 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18273 `Type <- (K<=0, Mg<=0, Na<=0) [RHS<=2]` | #18270, #18302, #18304 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18314 `Type <- (Al<=1.2, ID<=3, Na<=0.8) [RHS<=1]` | #18308, #18309, #18324, #18332, #18335, #18346, #18409, #18434, #18454 | sbilanciata × 9 |
| RHS=Type, soglia 1 | #18329 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #18310, #18344, #18431, #18455 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18330 `Type <- (ID<=8, K<=1.2, Na<=0.3) [RHS<=1]` | #18311, #18345, #18432, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336, #18433 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18313, #18328, #18340, #18343, #18421, #18425, #18430 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18321, #18417, #18440 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18376, #18395, #18398, #18441 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18327, #18352, #18357 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18371, #18444 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18333 `Type <- (ID<=12, K<=1.2, Na<=0) [RHS<=1]` | #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18334, #18396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18360, #18366, #18368, #18394, #18410, #18426, #18437, #18439, #18449 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18406 `Type <- (Al<=1.2, ID<=1) [RHS<=1]` | #18341, #18364, #18385, #18420 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18443 `Type <- (Al<=0.9, ID<=8, Na<=0.5, Si<=1.2) [RHS<=1]` | #18349, #18361 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411, #18412 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18438 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18359, #18367 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424, #18456 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18373, #18392, #18442 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18375 `Type <- (Al<=0.2, ID<=12, K<=0, Na<=0.7) [RHS<=1]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18377 `Type <- (Al<=0.1, ID<=12, K<=0, Na<=1.2) [RHS<=1]` | #18388, #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18378 `Type <- (Al<=0.4, ID<=12, K<=0, Na<=0.5) [RHS<=1]` | #18393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18399 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18401 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18427 `Type <- (Al<=0.4, Ca<=2, ID<=12, Si<=0.4) [RHS<=1]` | #18403 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18413 `Type <- (Al<=0.5, ID<=12, Si<=0) [RHS<=1]` | #18453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18429, #18445 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18450 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #18451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18610, #18629, #18638, #18712, #18738 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18630, #18714, #18740 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18596, #18631, #18715, #18741 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18639, #18743 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18470, #18567 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #18468 `Type <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #18607 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18594 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18477 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18502, #18582, #18693 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18600 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18485 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #18484, #18491 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18493 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #18622 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18494 `Type <- (ID<=7, K<=0, Mg<=0, Na<=1.2) [RHS<=0]` | #18523, #18524, #18532, #18684, #18686 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18495 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #18498, #18561, #18660, #18665, #18683 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18626 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #18496, #18579, #18648, #18704, #18723 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18499, #18531, #18534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18500 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18503 `Type <- (ID<=3, K<=0.4, Mg<=0, Na<=1.2) [RHS<=0]` | #18732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18719 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #18507, #18543, #18545, #18548, #18616, #18680, #18722 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18729 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #18508, #18625 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18624, #18689, #18690 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18526 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #18691 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18528 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #18533 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18530 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=0]` | #18539, #18540, #18541, #18604, #18677 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18535 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #18609, #18614 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18710 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #18536 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18577 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18542 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18544 `Type <- (Al<=0.6, ID<=12, K<=0, Mg<=0, Na<=0.3) [RHS<=0]` | #18549, #18606 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18547 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18550 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #18605 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554, #18556, #18557, #18569 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18555 `Type <- (Al<=0.4, ID<=5, K<=0, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18618, #18621, #18688 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18566 `Type <- (Al<=0.4, ID<=6, K<=0, Na<=0.7, Si<=0.1) [RHS<=0]` | #18619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18580 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #18581, #18726, #18727, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18731 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18634 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #18656, #18694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18657, #18701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18658 `Type <- (ID<=6, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #18687 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18672 `Type <- (Al<=0.3, ID<=8, Mg<=0.2, Si<=0) [RHS<=0]` | #18700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 2571 |
| 16502 | `Ba <- (Fe<=12) [RHS<=3]` | 3477 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.24%; il minimo è 74.24%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9485 regole riduce il termine quadratico di circa **3.9 volte** ((18747/9485)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5290 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_1/soglia_12/rfd_potate_glass_107_1_soglia_12.csv`
