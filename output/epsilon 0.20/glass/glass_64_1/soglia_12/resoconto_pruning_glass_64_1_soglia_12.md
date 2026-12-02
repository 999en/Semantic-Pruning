# Potatura semantica delle RFD — glass_64_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_64_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 8526 |
| RFD rimosse | 10221 |
| Riduzione | 54.5% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 8526 |
| Cluster con più di una RFD | 2537 |
| Cluster da una sola RFD | 5989 |
| RFD con donor set vuoto (non fuse) | 4699 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.83x |

## Lettura del risultato

La riduzione è 54.5% (10221 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2537 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 5 regole; rappresentante scelta: #11484 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11308 | `Ca <- (Ba<=2, K<=0.9, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | 5 | 590 | 0.1350 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11334 | `Ca <- (Al<=1, Ba<=0, Mg<=0.7, Si<=1.2) [RHS<=4]` | 4 | 516 | 0.1986 | 0.0665 | sbilanciata (somma distanze 0.1986 contro 0.1344) |
| 11484 | `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | 4 | 617 | 0.1344 | 0.0000 | **rappresentante** |

La regola #11308 ha 5 attributi LHS contro 4 di #11484, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 20 regole; rappresentante scelta: #12897 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12870 | `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.9, Si<=0.3) [RHS<=2]` | 5 | 234 | 1.1035 | 0.0254 | sbilanciata (somma distanze 1.1035 contro 1.0465) |
| 12897 | `Ca <- (Al<=0.7, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | 5 | 236 | 1.0465 | 0.0000 | **rappresentante** |
| 14069 | `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | 5 | 198 | 3.2002 | 0.1732 | sbilanciata (somma distanze 3.2002 contro 1.0465) |
| 14085 | `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.3, Type<=3) [RHS<=2]` | 5 | 197 | 3.2489 | 0.1775 | sbilanciata (somma distanze 3.2489 contro 1.0465) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #12897 ha la somma di distanze minima (1.0465). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #14085 (3.2489). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #127, #175, #201, #217 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #16 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #51 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #17 `Na <- (Al<=0, K<=0, Si<=0.4) [RHS<=1.2]` | #18, #21, #68, #105, #140, #166, #180, #186, #187, #191, #239, #250, #255, #271, #289 | condizione ridondante × 15 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #22, #45, #94, #109, #112, #232, #240, #256, #258 | condizione ridondante × 9 |
| RHS=Na, soglia 1.2 | #95 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #23, #25, #31, #111, #123 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #35 `Na <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #24, #32, #50, #93, #108, #110, #115, #120, #121, #133, #236 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #65 `Na <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #26, #27, #59, #78, #82, #83, #104 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #207 `Na <- (Al<=0.8, Ca<=2, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #29 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #46, #234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #235 `Na <- (Al<=0.7, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #34, #130 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #64, #116, #134, #246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #55, #117, #128, #245 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #41 `Na <- (Al<=0.9, Ca<=1, ID<=12, K<=0.4, Si<=0.1) [RHS<=1.2]` | #47, #56, #113, #122, #278 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48, #219 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #52 `Na <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1.2]` | #135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #293 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #70, #161, #164, #178, #183, #199 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #79 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #153, #169, #184, #222, #237, #262, #263, #288 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #124, #230, #233, #253 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #148, #159, #197, #276, #290 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #126, #200, #210 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #165 `Na <- (Al<=0, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=1.2]` | #142, #193, #269, #273, #286 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #155, #158, #287 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #149 `Na <- (K<=0, Mg<=0.5, Si<=0, Type<=4) [RHS<=1.2]` | #151, #181, #188, #291 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #170 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #202 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #177 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #212 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #209, #259, #280 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #267 `Na <- (Al<=0, Ca<=2, Mg<=1, Si<=0.1) [RHS<=1.2]` | #285 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #270 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #284, #292 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #373 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #298, #300, #341, #374, #380, #383, #384 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #344 `Na <- (ID<=11, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #299, #354, #355, #356, #379, #381, #399 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #326, #336, #386, #396 | condizione ridondante × 8 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #343, #376, #377 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #342, #378 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #310 `Na <- (ID<=5, Si<=0) [RHS<=1.1]` | #316, #321, #332, #362, #366, #389, #398, #402 | condizione ridondante × 8 |
| RHS=Na, soglia 1.1 | #312 `Na <- (Al<=0, K<=0, Si<=0.1) [RHS<=1.1]` | #318 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #364 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #325 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #358 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #372, #393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #365 `Na <- (Al<=0.1, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #404 `Na <- (Al<=0.4, K<=0.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #371 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #405 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #431, #437, #438, #440, #441, #442, #444, #446, #450, #451 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Na, soglia 1 | #453 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434 | condizione ridondante × 4 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #414, #417, #430, #435, #447 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #420 `Na <- (Ca<=2, ID<=5, K<=0, Si<=0.1) [RHS<=1]` | #416, #454 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #439, #443, #449, #452, #455 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #482 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #463, #464, #465, #466, #470, #490 | condizione ridondante × 6 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #471 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #495 `Na <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.1) [RHS<=0.9]` | #478, #498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #515 `Na <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #521 `Na <- (Al<=0.8, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=0.8]` | #522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #524 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #534, #549 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #528 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #558 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #587 `Na <- (Al<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #576, #580 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #596 `Na <- (Al<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #614, #621, #633 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #599 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #664 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #642, #644, #646, #648, #649, #650, #655, #658, #661, #673, #674, #676 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #712 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #706, #713, #714, #728, #730, #731, #755, #758, #759, #789, #790, #791, #793, #794, #797, #807 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.2 | #804 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #707, #753, #754, #781, #786 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #708, #734, #760 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #717 `Mg <- (Ca<=1, K<=0, Na<=0.3, Si<=0) [RHS<=1.2]` | #710, #711, #715, #719, #720, #721, #722, #725, #727, #733, #735, #736, #737, #738, #739, #740, #741, #743, #744, #745, #757, #761, #762, #763, #765, #770, #771, #775, #779, #788, #792, #795, #796, #798, #799, #805, #806 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.2 | #718 `Mg <- (Al<=0.1, K<=0, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1.2]` | #752, #782, #808 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #732 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #723, #749, #774, #783, #787 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #747, #801 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #726 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #746, #780, #802 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #800 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #742, #756, #803 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #767, #768, #769, #773, #777, #778 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #776 `Mg <- (Al<=0.1, Ca<=3, K<=0.1, Na<=0.7, Si<=0, Type<=2) [RHS<=1.2]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #809 `Mg <- (Al<=0, Ba<=0, K<=0, Na<=1.1, Type<=0) [RHS<=1.2]` | #785 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #836 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #810, #813, #814, #815, #834, #835, #839, #870, #872, #873, #874, #878, #895, #896 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #816 `Mg <- (ID<=2, Si<=0) [RHS<=1.1]` | #811, #812, #817, #818, #819, #820, #821, #823, #825, #826, #827, #829, #838, #841, #842, #843, #845, #847, #852, #853, #854, #855, #856, #865, #868, #871, #877, #879, #882, #883, #886, #889, #893, #897, #899, #909, #910, #911, #914, #917 | condizione ridondante × 40 |
| RHS=Mg, soglia 1.1 | #822 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #824, #848, #849, #850, #851, #890 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #864 `Mg <- (Al<=0.3, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.1]` | #830, #891 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #916 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #859, #860 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #862 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=1.1) [RHS<=1.1]` | #913 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #887 `Mg <- (Al<=0, Ca<=1, Na<=0) [RHS<=1.1]` | #866, #869, #875, #880, #884, #888, #900, #901, #903, #904, #905, #907, #908, #912, #915 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #876 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #881, #885, #898 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #921 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #999, #1040 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #922, #923, #986, #991, #1072 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #924, #925, #926, #928, #931, #932, #933, #934, #936, #938, #940, #942, #944, #947, #949, #950, #951, #952, #953, #960, #963, #964, #966, #968, #970, #971, #972, #973, #975, #976, #977, #978, #979, #980, #983, #988, #990, #1004, #1006, #1008, #1019, #1022, #1027, #1031, #1038, #1043, #1045, #1047, #1049, #1051, #1057, #1059, #1062, #1074, #1077, #1082, #1084, #1086, #1089, #1090, #1091, #1092, #1093, #1097, #1103, #1106, #1107, #1113 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #927, #929, #945, #965, #969, #974, #985, #1073, #1101, #1102, #1115 | condizione ridondante × 11 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #937, #967, #1054, #1055, #1056 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #935 `Mg <- (Al<=0.5, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #939, #941, #959, #961, #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #948 `Mg <- (Al<=0.2, Ca<=0, Na<=0.8, Si<=0.1) [RHS<=1]` | #962 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #954 `Mg <- (Al<=0.8, Ca<=0, ID<=12, Na<=0.6, Si<=0.6) [RHS<=1]` | #955, #956, #1041 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1000, #1014, #1033, #1034 | condizione ridondante × 6 |
| RHS=Mg, soglia 1 | #1116 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #958, #1016, #1017, #1018, #1021, #1024, #1025, #1068, #1069, #1070, #1078, #1079, #1080, #1087, #1108, #1120 | condizione ridondante × 16 |
| RHS=Mg, soglia 1 | #1075 `Mg <- (Ca<=0, K<=0.1, Na<=0, Type<=2) [RHS<=1]` | #981, #984, #989, #993, #1003, #1005, #1007, #1012, #1026, #1029, #1042, #1044, #1046, #1048, #1050, #1052, #1058, #1060, #1065, #1099, #1105, #1110 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #982 `Mg <- (Al<=0, Ba<=0, K<=0, Si<=0.1) [RHS<=1]` | #992, #1053 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #994 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #996, #1039, #1066, #1118 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1002 `Mg <- (Al<=0, ID<=4, Na<=0.1, Si<=1.1) [RHS<=1]` | #1011, #1020, #1023, #1028, #1032, #1071, #1076, #1081, #1083, #1085, #1088, #1100, #1109, #1114, #1117, #1119 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1035 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1067 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #1111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1131 `Mg <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.9]` | #1121, #1122, #1123, #1124, #1127, #1129, #1130, #1135, #1136, #1138, #1141, #1144, #1147, #1150, #1151, #1152, #1153, #1154, #1155, #1156, #1158, #1161, #1163, #1183, #1194, #1273, #1389, #1390, #1391, #1392, #1395, #1409, #1434 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1132 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1160, #1166, #1232, #1289, #1375, #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1133 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #1126, #1169, #1233, #1244, #1413 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1134 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1140, #1143, #1146, #1149, #1229, #1290, #1431 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1341 `Mg <- (Al<=0, Ba<=0, Ca<=0, Si<=0.3) [RHS<=0.9]` | #1139, #1142, #1145, #1148, #1228, #1236, #1242, #1433 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.9 | #1185 `Mg <- (Al<=0, Na<=0, Type<=0) [RHS<=0.9]` | #1157, #1159, #1162, #1182, #1184, #1191, #1192, #1195, #1197, #1200, #1201, #1202, #1203, #1208, #1210, #1211, #1212, #1213, #1214, #1230, #1231, #1234, #1235, #1237, #1238, #1240, #1245, #1246, #1247, #1248, #1249, #1250, #1251, #1252, #1253, #1254, #1255, #1256, #1257, #1258, #1259, #1260, #1261, #1262, #1263, #1266, #1267, #1268, #1269, #1272, #1274, #1275, #1278, #1279, #1280, #1281, #1282, #1283, #1284, #1285, #1286, #1287, #1298, #1302, #1303, #1305, #1306, #1307, #1310, #1320, #1322, #1323, #1326, #1331, #1332, #1333, #1334, #1335, #1336, #1337, #1338, #1340, #1342, #1343, #1344, #1345, #1346, #1347, #1352, #1353, #1354, #1355, #1356, #1357, #1358, #1359, #1360, #1361, #1363, #1364, #1365, #1366, #1367, #1368, #1369, #1370, #1371, #1372, #1373, #1377, #1378, #1380, #1382, #1386, #1387, #1388, #1401, #1402, #1405, #1406, #1407, #1410, #1411, #1412, #1415, #1416, #1417, #1418, #1419, #1422, #1425, #1426, #1427, #1428, #1436, #1438, #1440, #1441 | condizione ridondante × 137; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1186 `Mg <- (Al<=0.2, Ca<=0, ID<=12, K<=0.3, Na<=0.6) [RHS<=0.9]` | #1170, #1171, #1172, #1173, #1175, #1187, #1291, #1292, #1293, #1294, #1295, #1297, #1299 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #1296 `Mg <- (Al<=0.8, Ca<=0, ID<=12, Na<=0.3, Si<=1.1) [RHS<=0.9]` | #1174, #1349, #1350, #1351, #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1209 `Mg <- (Al<=0.2, ID<=12, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1177, #1221, #1222, #1239, #1243, #1429 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1189 `Mg <- (Al<=0, Ca<=1, ID<=12, K<=0.3, Na<=1.2) [RHS<=0.9]` | #1190, #1288, #1304, #1432 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1430 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.5) [RHS<=0.9]` | #1196, #1198, #1199, #1225, #1226, #1227, #1264, #1265, #1327, #1328, #1329, #1330, #1374, #1435 | condizione ridondante × 14 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1205, #1215, #1311 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1217, #1319, #1423 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1218 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #1219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1220, #1439 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1224 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #1276, #1277, #1393, #1394, #1408 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #1381 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1241, #1414 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1270 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Na<=0.2, Si<=0.1, Type<=1) [RHS<=0.9]` | #1271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1309, #1314 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1313 `Mg <- (Al<=0.6, Ca<=1, ID<=6, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1397 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #1316, #1396 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1317 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1442 `Mg <- (Al<=0, ID<=12, Na<=0) [RHS<=0.8]` | #1443, #1445, #1446, #1447, #1448, #1449, #1450, #1451, #1452, #1453, #1454, #1455, #1456, #1457, #1458, #1459, #1460, #1461, #1462, #1463, #1464, #1466, #1470, #1482, #1483, #1487, #1488, #1491, #1492, #1493, #1494, #1495, #1496, #1499, #1500, #1501, #1502, #1503, #1504, #1505, #1509, #1510, #1511, #1512, #1513, #1514, #1515, #1516, #1517, #1519, #1530, #1531, #1532, #1533, #1534, #1536, #1537, #1538, #1539, #1540, #1541, #1543, #1544, #1545, #1546, #1547, #1548, #1549, #1550, #1551, #1552, #1553, #1554, #1555, #1556, #1558, #1567, #1568, #1571, #1572, #1573, #1574, #1576, #1577, #1581, #1584, #1586, #1587, #1591, #1592, #1593, #1594, #1595, #1598, #1599, #1601, #1602, #1603, #1604, #1605, #1606, #1607, #1608, #1609, #1611, #1612, #1613, #1614, #1615, #1616, #1617, #1618, #1619, #1620, #1621, #1622, #1624, #1627, #1628, #1629, #1630, #1631, #1633, #1634, #1636, #1637, #1638, #1640, #1641, #1644, #1645, #1646, #1647, #1648, #1651, #1652, #1659, #1660, #1661, #1662, #1663, #1664, #1665 | condizione ridondante × 135; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1518, #1590, #1596, #1632 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1484, #1522, #1589 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1485 `Mg <- (Al<=0.1, Ca<=0, ID<=12, K<=0.3, Na<=1) [RHS<=0.8]` | #1468, #1469, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1480, #1481, #1486, #1497, #1559, #1563, #1564 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.8 | #1557 `Mg <- (Al<=0.3, Ca<=0, ID<=9, Na<=0.3, Si<=1.1) [RHS<=0.8]` | #1479, #1560, #1561, #1562, #1610 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1489, #1657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1490, #1542, #1565, #1588, #1635, #1658 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1498 `Mg <- (Al<=0.5, Ca<=0, Fe<=0, ID<=9, K<=0.2, Na<=0.5) [RHS<=0.8]` | #1523, #1524, #1525, #1526, #1527, #1528, #1529, #1578, #1579, #1580, #1582, #1583, #1585 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.8 | #1623 `Mg <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1535 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1655 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1566, #1570, #1575, #1654 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1569 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #1597, #1600, #1625, #1626, #1639, #1643 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #1649 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #1656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1673 `Mg <- (ID<=3, K<=0.1, Si<=0) [RHS<=0.7]` | #1666, #1667, #1670, #1671, #1674, #1676, #1680, #1683, #1684, #1686, #1690, #1691, #1700, #1701, #1703, #1704, #1705, #1706, #1707, #1708, #1709, #1714, #1763, #1770, #1773, #1776, #1777, #1778, #1787, #1797 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1675, #1719 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1793 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #1677, #1678, #1679, #1681, #1682, #1687, #1689, #1692, #1693, #1694, #1695, #1733, #1734, #1735, #1737, #1739 | condizione ridondante × 16 |
| RHS=Mg, soglia 0.7 | #1794 `Mg <- (Al<=0.9, Ca<=0, ID<=3, Na<=0.3) [RHS<=0.7]` | #1685, #1688, #1697, #1729, #1730, #1731, #1732 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.7 | #1696 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0, Na<=0.3) [RHS<=0.7]` | #1720 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1783 `Mg <- (Al<=0.1, ID<=2, Na<=0.8, Si<=0.4) [RHS<=0.7]` | #1698 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1780 `Mg <- (Al<=0, ID<=4, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #1699, #1721, #1789, #1791 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1712 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #1724, #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1713 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #1738, #1766, #1775 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.7 | #1715 `Mg <- (Al<=0.2, ID<=3, Si<=0) [RHS<=0.7]` | #1717, #1725, #1727, #1736, #1742, #1745, #1756, #1759, #1761, #1767, #1774, #1786, #1796 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1716 `Mg <- (Al<=0, ID<=5, Si<=0.2) [RHS<=0.7]` | #1726, #1728, #1741, #1743, #1746, #1757, #1760, #1762, #1768, #1785, #1788, #1799, #1800 | condizione ridondante × 13 |
| RHS=Mg, soglia 0.7 | #1722 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, ID<=3, Na<=1) [RHS<=0.7]` | #1718, #1723, #1749, #1750, #1751, #1752, #1753, #1754, #1764 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1758 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #1748 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1792 `Mg <- (Al<=0.1, Ca<=1, ID<=1, Na<=1.2) [RHS<=0.7]` | #1769, #1771, #1772, #1782 | sbilanciata × 4 |
| RHS=Mg, soglia 0.6 | #1802 `Mg <- (Ca<=0, ID<=8, K<=0.1, Na<=0) [RHS<=0.6]` | #1801, #1803, #1804, #1808, #1809, #1810, #1811, #1812, #1813, #1816, #1817, #1818, #1820, #1821, #1822, #1829, #1833, #1836, #1837, #1840, #1841, #1842, #1843, #1844, #1845, #1847, #1848, #1849, #1850, #1851, #1852, #1854, #1855, #1856, #1858, #1859, #1860, #1861, #1862, #1863, #1864, #1865, #1868, #1872, #1873, #1874, #1875, #1876, #1877, #1878, #1879, #1880, #1881, #1883, #1884, #1885, #1886, #1887, #1889 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 24 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1832, #1866, #1871 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.6 | #1882 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #1806, #1807, #1814, #1815, #1819, #1823, #1824, #1825, #1827, #1846, #1857 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.6 | #1826 `Mg <- (Al<=0.2, Ca<=0, ID<=8, K<=0.3, Na<=0.3) [RHS<=0.6]` | #1853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1838 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=3, Na<=1) [RHS<=0.6]` | #1828, #1831, #1834, #1835, #1869, #1870 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.6 | #1830 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4, Si<=0.7) [RHS<=0.6]` | #1839, #1867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1890 `Mg <- (Al<=0, ID<=6, Na<=0) [RHS<=0.5]` | #1891, #1892, #1893, #1895, #1897, #1898, #1899, #1900, #1901, #1902, #1903, #1904, #1905, #1908, #1909, #1912, #1913, #1914, #1915, #1917, #1918, #1919, #1920, #1921, #1924, #1925, #1926, #1928, #1932, #1936, #1941, #1943, #1944, #1945, #1948, #1949, #1950, #1951, #1955, #1960, #1962, #1964, #1965, #1966, #1967, #1969, #1971, #1972, #1976, #1977, #1978, #1979, #1980, #1984, #1987, #1990, #1991, #1993, #1994, #1995, #1996, #1999, #2000, #2001, #2002, #2005, #2012, #2015, #2016, #2020, #2021, #2022, #2023, #2024, #2025, #2026, #2027, #2029, #2030, #2031, #2032, #2033, #2034, #2035, #2036, #2037, #2049, #2050, #2053, #2054, #2058, #2059, #2060, #2062, #2063, #2064, #2065, #2066, #2067, #2068 | condizione ridondante × 89; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2044, #2056 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #2039 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #1906, #1907, #1910, #1911, #1916, #1922, #1927, #1929, #1930, #1933, #1937, #1939, #1940, #1970, #1973, #1974, #1982, #1985, #1986, #1988, #2040, #2045 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #2061 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #1923, #1938, #1975, #1981, #1983, #1989, #2028, #2038, #2046, #2047 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.5 | #2042 `Mg <- (Al<=0, Ca<=1, ID<=3, Na<=0.2) [RHS<=0.5]` | #1931, #1954, #1959, #1961, #1968, #1992, #2004, #2011, #2013, #2018, #2057 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1935, #1946, #2052 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1963 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, ID<=3, Na<=1) [RHS<=0.5]` | #1942, #1952, #1953, #1956, #1957, #1958, #2006, #2007, #2008, #2009, #2010, #2019 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2071 `Mg <- (ID<=6, K<=0, Na<=0) [RHS<=0.4]` | #2069, #2070, #2072, #2073, #2074, #2075, #2076, #2077, #2078, #2079, #2080, #2081, #2082, #2083, #2084, #2085, #2087, #2088, #2089, #2090, #2091, #2092, #2094, #2095, #2096, #2097, #2098, #2099, #2100, #2101, #2102, #2103, #2104, #2106, #2108, #2109, #2110, #2113, #2114, #2115, #2116, #2120, #2121, #2122, #2123, #2124, #2125, #2126, #2127 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2086, #2119 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2105 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #2107 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2117 `Mg <- (ID<=2, Na<=0.1, Si<=0.3) [RHS<=0.4]` | #2111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2133 `Mg <- (ID<=1, Si<=0) [RHS<=0.3]` | #2128, #2129, #2130, #2131, #2134, #2135, #2136, #2137, #2138, #2139, #2140, #2141, #2142, #2143, #2144, #2145, #2146, #2147, #2148, #2149, #2150, #2152, #2153, #2156, #2159, #2161, #2162, #2163, #2164, #2165, #2167, #2169, #2173, #2175, #2177, #2179, #2181, #2183, #2185, #2187, #2190, #2194, #2199, #2201, #2207, #2210, #2214, #2217, #2220, #2222, #2224, #2226, #2228, #2229, #2230 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2191 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2206 `Mg <- (Al<=0, ID<=2, Si<=0.3) [RHS<=0.3]` | #2151, #2155, #2166, #2168, #2172, #2174, #2176, #2178, #2180, #2182, #2184, #2186, #2188, #2192, #2195, #2200, #2209, #2213, #2221, #2223, #2225, #2227 | condizione ridondante × 22 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2158, #2196 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2211 `Mg <- (Al<=0.6, ID<=2, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2160, #2170, #2171, #2189, #2198, #2208, #2212, #2231 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2193, #2197, #2216 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #2218 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2202, #2203 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #2232 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2301 `Mg <- (ID<=1, Na<=0.5, Si<=0) [RHS<=0.2]` | #2235, #2236, #2237, #2238, #2239, #2240, #2241, #2242, #2243, #2244, #2245, #2246, #2247, #2248, #2249, #2250, #2252, #2253, #2254, #2255, #2256, #2257, #2258, #2260, #2261, #2262, #2263, #2264, #2266, #2267, #2268, #2269, #2270, #2271, #2272, #2273, #2274, #2275, #2276, #2277, #2278, #2279, #2280, #2281, #2282, #2283, #2284, #2285, #2286, #2288, #2289, #2290, #2291, #2292, #2293, #2294, #2295, #2296, #2297, #2298, #2300, #2302, #2303, #2304, #2305, #2307, #2308, #2310, #2311, #2312, #2313, #2314, #2315, #2316 | condizione ridondante × 72; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #2309 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #2251, #2259, #2265, #2287, #2299 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.1 | #2320 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2317, #2318, #2319, #2321, #2322, #2323, #2324, #2325, #2326, #2327, #2328, #2329, #2330, #2331, #2332, #2333, #2334, #2335, #2336, #2337, #2338, #2339, #2340, #2341, #2342, #2343, #2344, #2345, #2346, #2347, #2348, #2349, #2350, #2351, #2352, #2353, #2354, #2355, #2356, #2357, #2358, #2359, #2360, #2361, #2362, #2363, #2364, #2365, #2366, #2367, #2368, #2369, #2370, #2371, #2372, #2373, #2374, #2375, #2376, #2377, #2378, #2379, #2380, #2381, #2382, #2383, #2384, #2385, #2386, #2387, #2388, #2389, #2390, #2391, #2392, #2393 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0 | #2395 `Mg <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #2394, #2396, #2397, #2398, #2399, #2400, #2401, #2402, #2403, #2404, #2405, #2406, #2407 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2443 `Al <- (Ca<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #2410, #2414, #2460, #2511 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2425, #2446, #2458, #2488, #2492 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2517 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #2412 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2487 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2420, #2499, #2509 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2428, #2477, #2502 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2470 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #2422, #2504 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501, #2510 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2466, #2493, #2527 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2482 `Al <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #2435 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437, #2468, #2480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2447 `Al <- (Ca<=2, Mg<=0.5, Na<=0, Si<=0.2) [RHS<=1.2]` | #2531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2449 `Al <- (Ca<=0, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2450, #2461, #2463, #2494, #2516 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2529 `Al <- (Ca<=3, ID<=10, Na<=0.1) [RHS<=1.2]` | #2476, #2478 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2508 `Al <- (Ba<=0, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1.2]` | #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2648, #2682, #2695 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2582, #2621, #2647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2583 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2537, #2541, #2542, #2545, #2547, #2551, #2594, #2600, #2615, #2622, #2623, #2675, #2701, #2713, #2718 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2717 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #2543 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2635 `Al <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2548, #2550, #2570, #2571 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2593 `Al <- (Ba<=0, Ca<=0, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2549, #2569, #2603 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2575, #2595, #2601, #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2690 `Al <- (Ca<=1, ID<=12, Na<=0.3, Type<=0) [RHS<=1.1]` | #2556, #2580, #2631, #2632, #2668, #2669, #2699 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2651, #2705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2670 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2562, #2579, #2588, #2607, #2653, #2655, #2657, #2671, #2719 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2694, #2696 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2565, #2616, #2630, #2645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2650, #2709, #2727 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2567, #2646, #2652, #2683 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2737 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2659, #2661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2576 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2612 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2577, #2640, #2681, #2729 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2578 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #2613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581, #2697, #2730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2592, #2642, #2643 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2629 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=0, Na<=0.3) [RHS<=1.1]` | #2644, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2985 `Al <- (Ca<=2, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2739, #2952, #2958, #2968 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2794, #2861, #2967, #2984, #3001 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838, #2894, #2986 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2842, #2868, #2927, #2941, #3006 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2882 `Al <- (Ca<=1, ID<=11, K<=0.7, Na<=0.3) [RHS<=1]` | #2744, #2801, #2836, #2859, #2867, #2997 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797, #2938, #3005 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2805, #2845, #2852, #2858, #2947, #2949 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2930 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #2750, #2826, #2999 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2752 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2754, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #3022 `Al <- (ID<=8, Na<=0.8, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784, #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2773, #2787, #2878, #2904, #3014 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2766 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2778, #2818, #2977, #3015 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2777 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2779 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=1]` | #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2857, #2866, #2922 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2791, #2792, #2823, #2915 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2793 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2831, #2853, #2893, #2959, #3000 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2855, #2897, #2919, #2950, #2972 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2804 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2948 `Al <- (Ca<=2, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2807, #2851, #2865 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2812 `Al <- (Ca<=0, ID<=12, Si<=0.6) [RHS<=1]` | #2909, #2988, #3025 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3010 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #2833, #2840, #2963 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2846 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.2, Type<=3) [RHS<=1]` | #2848, #2901, #2902 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2849, #2850, #2903, #2910, #2933, #2956, #2957, #2981, #2998 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2862 `Al <- (Ba<=1, Mg<=0.2, Na<=0, Si<=0.2) [RHS<=1]` | #2863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2954 `Al <- (Ca<=1, Na<=0.1, Type<=0) [RHS<=1]` | #2870, #2905, #2932, #2934, #2935, #2992, #2994 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2884, #2890 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2885 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2898, #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3002 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2924 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926, #2939, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2955 `Al <- (Ca<=0, Na<=0.2, Type<=0) [RHS<=1]` | #2944 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3020, #3023 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2987 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2969, #2971, #3026 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3064, #3166, #3172, #3188, #3253, #3396 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3403 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3379 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3032 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #3033, #3182 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3034, #3113, #3178, #3181, #3204, #3371 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3441 `Al <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.9]` | #3036, #3037, #3127, #3158, #3163, #3177, #3224, #3254, #3256, #3257, #3258, #3259, #3301, #3318, #3397, #3398, #3399, #3401 | condizione ridondante × 18 |
| RHS=Al, soglia 0.9 | #3432 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #3038, #3233 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3237 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3039, #3193, #3243, #3338 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3042, #3053, #3125, #3279, #3320, #3346, #3428, #3445 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3215, #3280, #3297, #3309, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3112 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3058, #3060, #3115, #3275, #3312, #3314 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3281, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3061, #3315 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3123, #3305, #3378 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3066 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3171, #3272 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3068 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069, #3106, #3366 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3392 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #3071 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3076 `Al <- (Ca<=0, Mg<=1.2, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #3078, #3079, #3103, #3363, #3435, #3436, #3437 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3082 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3119, #3156, #3209, #3341, #3368 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3219, #3324 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3136, #3137, #3138, #3229, #3386 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383, #3388, #3389 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3121 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3122, #3278, #3307 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408, #3421 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3442 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #3129, #3225, #3230, #3423 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3358 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3131, #3360, #3418 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3132 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0) [RHS<=0.9]` | #3376, #3402, #3405 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3135 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3134, #3252, #3381, #3382 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3139, #3140, #3180, #3288, #3319, #3387 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3212 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3202 `Al <- (Ba<=1, ID<=12, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3142, #3203 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214, #3304 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3157 `Al <- (Ca<=1, K<=0, Mg<=1.2, Si<=0.2) [RHS<=0.9]` | #3221, #3438 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3167, #3168 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3270 `Al <- (Ca<=2, ID<=7, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3170, #3175 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3176, #3239, #3340 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3446 `Al <- (ID<=12, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3179, #3183, #3185, #3191, #3263, #3265, #3337, #3339, #3448 | sbilanciata × 9 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3199, #3266 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3333, #3334 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3192, #3335, #3336 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3194 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3197 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3207 `Al <- (Ca<=2, K<=0.2, Na<=0, Si<=0.5, Type<=4) [RHS<=0.9]` | #3283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3216 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #3286, #3350, #3351, #3411 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3218 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #3413 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3223 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3353, #3354, #3355, #3385 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3242, #3356 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3329 `Al <- (ID<=8, Mg<=0.6, Si<=0) [RHS<=0.9]` | #3234, #3425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3238 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3332 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3276, #3290, #3295, #3306 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3308 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.2, Si<=0.2) [RHS<=0.9]` | #3260, #3447 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3273, #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3317 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3285 `Al <- (Ca<=0, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.9]` | #3313, #3384 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3345 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3372 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3750 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3450, #3535, #3576, #3587 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3453, #3558, #3589 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3538, #3543, #3622, #3665 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3471 `Al <- (ID<=9, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #3457, #3655 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3460, #3462, #3463, #3469, #3473, #3600, #3636, #3657, #3712, #3713, #3714, #3754 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3459 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3472, #3521, #3583 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3466 `Al <- (Ca<=0, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3481, #3483, #3578, #3626 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3502, #3504, #3541, #3598, #3607, #3617, #3669, #3732, #3747 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3684 `Al <- (Ba<=0, ID<=1, K<=0.4, Si<=0.6, Type<=0) [RHS<=0.8]` | #3476, #3563 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3658 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3478, #3701, #3720 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3695 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #3484, #3573, #3647, #3678, #3689 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3487, #3509, #3510, #3525, #3526, #3591, #3592 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3489, #3513, #3515, #3531, #3560, #3593, #3595 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3516, #3532, #3596 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3494 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3533, #3562, #3594 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3730 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3501 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3505 `Al <- (K<=1.2, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3508, #3539, #3574, #3575, #3577, #3623, #3649, #3650, #3681, #3698 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3506, #3507, #3565 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3518 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #3517, #3520, #3566, #3569, #3746 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3523 `Al <- (Ca<=0, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=0.8]` | #3585, #3676 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3524 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #3700, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3536, #3618, #3659, #3699, #3710, #3721 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3610, #3674 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3555 `Al <- (Ca<=0, Mg<=1.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3581, #3740, #3742 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3556 `Al <- (Ca<=0, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3624, #3673, #3677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3753 `Al <- (Ba<=1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3570 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3571 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #3604, #3717 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3602 `Al <- (Ba<=0, ID<=12, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.8]` | #3719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3603 `Al <- (Ba<=0, ID<=4, K<=1.2, Mg<=0, Na<=0.3) [RHS<=0.8]` | #3729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3611 `Al <- (K<=0.2, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=0.8]` | #3635, #3641 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664, #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3733 `Al <- (Ba<=1, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3628, #3663 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3666 `Al <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3629, #3656, #3736 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3662, #3737 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3646 `Al <- (K<=1.2, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3631, #3675 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3648 `Al <- (K<=0.4, Mg<=0.1, Na<=0.3, Si<=0, Type<=1) [RHS<=0.8]` | #3634, #3679 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3642 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3651 `Al <- (K<=0.3, Mg<=1.2, Na<=0.3, Si<=0, Type<=1) [RHS<=0.8]` | #3652, #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3653 `Al <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3680, #3715 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3724 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.8]` | #3671 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3728 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3672, #3723 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3709 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3706, #3707 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3735 `Al <- (Ba<=1, ID<=1, Na<=1.2, Si<=0.1) [RHS<=0.8]` | #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3758, #3777, #3778, #3780, #3814, #3815, #3834, #3871, #3896, #4059 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #4021 `Al <- (ID<=3, K<=1.2, Na<=0) [RHS<=0.7]` | #3764, #3810, #3822, #3841, #3920, #4030, #4082, #4083, #4092 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3765 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3868, #3917, #3931, #3956, #4013 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3960 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #3766, #3774 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3879 `Al <- (ID<=12, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3767, #3773, #3775, #3963, #3965 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3768 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #3927 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3986 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3785, #3951 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3792 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.7]` | #3865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3808 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #3795, #3807, #3820, #3859, #3861 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3946, #3947, #4007 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3900 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3803, #3976 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3909 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3804 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3805, #3862, #4058 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3806 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.7]` | #3855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3988 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #3813, #3816, #3869, #3882, #3895, #3908, #3941, #4034, #4071, #4075, #4080 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #3989, #4050, #4078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3823 `Al <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3898, #3942, #3954, #3962, #3968, #4005 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4087 `Al <- (Ba<=1, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3824, #4043 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #4049 `Al <- (ID<=10, K<=1.2, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3825, #4090 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #4086 `Al <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3826, #3911, #4047 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #4048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #3870, #3907, #3964, #4038, #4085 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4044 `Al <- (ID<=9, K<=1.2, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3833, #4040, #4088 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3837 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #3839, #3888, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #4039, #4042 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3843, #3880, #3897, #3939, #3999, #4035 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3958, #4081 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3874 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3899, #3959 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3953 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3876, #3948, #3955, #3987, #4033 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3894 `Al <- (ID<=8, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3878, #3974 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3975 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3890, #3970 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3901 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.7]` | #4014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3903 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3910 `Al <- (Ba<=1, ID<=1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #4076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3924 `Al <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4011 `Al <- (Ba<=0, ID<=12, K<=0.4, Mg<=0, Na<=0.2) [RHS<=0.7]` | #3929 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3944 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #3950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3990 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #3952, #3994, #4003 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3957 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #3992, #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4024 `Al <- (Ca<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #4066, #4068 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4100 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4102 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4104 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4373 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #4105, #4162, #4165, #4218, #4220, #4226 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4290 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4107, #4189, #4200, #4201, #4215, #4299, #4382, #4393 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4109, #4110, #4163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4188 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #4116, #4117, #4193, #4214, #4246, #4345, #4402, #4457 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4125, #4130, #4157, #4439 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4159 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4134 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #4195, #4323, #4390 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4138 `Al <- (Ca<=2, ID<=4, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4381, #4405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4139 `Al <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4198, #4199, #4202, #4213 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4158 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #4436 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396, #4441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4169 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4190, #4317, #4473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4308 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #4179, #4334, #4346 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4196 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4180, #4309, #4342 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4315 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4181, #4240, #4310, #4339 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183, #4335 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4337 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4184, #4187, #4343 | sbilanciata × 3 |
| RHS=Al, soglia 0.6 | #4230 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.6]` | #4185, #4235, #4336, #4358 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4292 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #4191, #4273, #4274, #4397, #4471 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4216 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4225 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4398 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4224 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4422 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4231, #4311, #4359, #4368, #4459 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4232 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #4238, #4362, #4370 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4268 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4234 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #4316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4249 `Al <- (Ba<=0, ID<=4, K<=0.4, Mg<=0, Na<=0.2) [RHS<=0.6]` | #4236, #4250, #4314, #4340, #4347, #4348, #4419, #4431, #4432, #4433, #4461, #4463 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #4239 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #4267 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4241 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.6]` | #4341, #4349, #4350, #4462 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4303, #4352, #4458, #4460 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4244 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #4306, #4429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4245 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0, Na<=0.3) [RHS<=0.6]` | #4354, #4365 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4363 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4275 `Al <- (Ca<=2, ID<=5, Na<=0, Si<=0.5) [RHS<=0.6]` | #4293, #4388, #4444 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4281 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0) [RHS<=0.6]` | #4298, #4449, #4451 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4305 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4407 `Al <- (Ba<=0, ID<=6, Mg<=0, Na<=0.5, Si<=0.5) [RHS<=0.6]` | #4312, #4313, #4430, #4442 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4399 `Al <- (Ba<=0, ID<=1, Mg<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #4355, #4427, #4452, #4469 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4447 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4435 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4590 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #4480, #4483, #4603 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4635 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0) [RHS<=0.5]` | #4482, #4537, #4591, #4640, #4655, #4712, #4727, #4748, #4761 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4551 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #4488, #4493, #4494, #4561, #4562, #4575, #4577, #4580, #4588, #4597, #4616, #4644, #4645, #4648, #4649, #4653, #4656, #4658, #4667, #4668, #4675, #4676, #4678, #4689, #4690, #4714, #4716, #4720, #4768, #4769, #4777 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4731 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4529 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0, Si<=0.5) [RHS<=0.5]` | #4558, #4706 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4634 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #4536, #4662, #4722, #4747, #4763 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4651 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4538, #4574, #4609, #4691, #4713, #4734, #4759, #4772 | condizione ridondante × 8 |
| RHS=Al, soglia 0.5 | #4540 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #4710, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4541 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #4703, #4752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4544 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4661 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #4573, #4666, #4685, #4718, #4787 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #4592 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #4611, #4612, #4615, #4671, #4672, #4673, #4707, #4738, #4743, #4744, #4749, #4767, #4771 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.5 | #4593 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #4608 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4610 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #4693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4639 `Al <- (Ba<=0, Ca<=2, ID<=1, Na<=1, Si<=0.1) [RHS<=0.5]` | #4730, #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4650 `Al <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4762, #4789 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4680, #4684, #4786 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4765 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4735, #4757 | condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4846, #4889, #4891, #4898, #4914, #4916, #4917, #4955 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #4807 `Al <- (Ca<=2, ID<=10, Mg<=0.4, Na<=0.1, Si<=0) [RHS<=0.4]` | #4922, #4940 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4836 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.4]` | #4842, #4847, #4912, #4925, #4926, #4956 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #4859 `Al <- (Ca<=2, ID<=8, Na<=0.1, Si<=0) [RHS<=0.4]` | #4864, #4874, #4941, #4944, #4949, #4951 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4881 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #4888, #4892, #4959 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4903 `Al <- (ID<=10, K<=0.2, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.4]` | #4884, #4911 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4906 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4930, #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #4991 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.3]` | #5012, #5017, #5020, #5022 | condizione ridondante × 4 |
| RHS=Al, soglia 0.2 | #5097 `Al <- (Ba<=0, ID<=6, K<=0.1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #5042, #5100, #5101 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5324, #5363, #5423, #5449 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227, #5407, #5477 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5334 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #5128, #5328, #5374, #5493 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335, #5381 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5302 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5131, #5303, #5392 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5201, #5304 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5420 `Si <- (ID<=12, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5133, #5196, #5255, #5388, #5442, #5471 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5301, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5138 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5142, #5375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5167 `Si <- (Al<=0, K<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #5141, #5145, #5217, #5262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5146, #5156, #5181, #5429, #5458, #5491 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5316, #5448, #5487 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5233 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5163 `Si <- (Ba<=0, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5179 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #5169, #5454, #5456 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5170, #5171, #5377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5174 `Si <- (Al<=1.2, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5228, #5500 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5190, #5308 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317, #5523 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5318, #5437, #5524 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5264 `Si <- (Al<=1.1, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5214, #5257, #5265, #5387 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5221, #5268 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5269 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #5222, #5223, #5224, #5413 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5469 `Si <- (Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5236, #5468 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5237, #5248, #5296, #5340, #5368, #5470, #5507, #5518 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5251 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5246, #5438, #5440 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5247 `Si <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5259 `Si <- (Al<=0.4, K<=0.3, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5273, #5519 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5267 `Si <- (Al<=0.5, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5344, #5534 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5294, #5474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5307 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5298, #5393 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5339 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5345, #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5348 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5384 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445, #5461 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5364, #5367 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5401 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.4, Type<=1) [RHS<=1.2]` | #5479 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5404 `Si <- (Al<=0.2, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5436, #5476 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5421 `Si <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=1.2]` | #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5488 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #5446, #5463 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5546, #5608, #5728, #5755, #5763, #5806, #5843 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5553 `Si <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=0, Type<=3) [RHS<=1.1]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5715, #5807, #5847 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5850 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5621 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5595, #5743 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735, #5796 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5594, #5598, #5688, #5733, #5741, #5748, #5838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5742 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #5808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5730 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #5622 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5854 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #5624 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627, #5853 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5634, #5638, #5696 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5643, #5644, #5703, #5749, #5818 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5783, #5784 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5698 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5816, #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753, #5799, #5815 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5723 `Si <- (Al<=0.6, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.1]` | #5724, #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5797, #5826, #5836 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5777 `Si <- (Ba<=2, Ca<=1, ID<=12, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #5814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5842 `Si <- (Al<=0.1, Ca<=1, ID<=5, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #5795 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5802 `Si <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5803 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5987, #6119 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5891 `Si <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0) [RHS<=1]` | #5859, #5866, #5941, #5995, #6079, #6187, #6223, #6270 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #5867, #6130, #6135 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #6014, #6253 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5934, #6011, #6218 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #5882, #5999, #6137 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #5912, #6006, #6101, #6102, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5897 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5922, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5904 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5907 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6246 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6238 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921, #5947, #6092, #6254 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6168 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #5923, #6061, #6066, #6169 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6010 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5928, #6128, #6131, #6133, #6138, #6160, #6219 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189, #6212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #5951, #6185, #6211, #6262, #6278 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6279 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.3) [RHS<=1]` | #5954 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5983 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6232 `Si <- (Al<=0.6, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5993, #6033, #6049, #6197 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6007 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6018 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1]` | #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6237 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6091, #6236, #6252 | sbilanciata × 3 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6271 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=1]` | #6139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6141, #6217 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6295, #6300, #6302, #6310 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6385, #6386 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6312, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6313 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317, #6419, #6420, #6427, #6478 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #6334 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6354, #6398, #6440, #6505 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6522 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6373 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6374, #6415, #6425, #6483, #6561 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6399 `Si <- (Ba<=0, Ca<=1, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6411 `Si <- (Al<=0.8, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6417 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6461 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #6464, #6521, #6524, #6528, #6529 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6506 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6575 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.8]` | #6595, #6692, #6721 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6590 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598, #6724, #6805 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6594 `Si <- (Ca<=1, ID<=12, Mg<=0.9, Na<=0) [RHS<=0.8]` | #6779, #6869 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6877 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #6623 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6625 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6691, #6723, #6835 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6626 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6694, #6836 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6879 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #6629, #6708 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6633, #6782, #6784, #6786, #6802 | condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6729, #6783, #6785, #6799 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #6744 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6667 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6707, #6874 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6722 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6795 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6727 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6798 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6872 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6796 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #6839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6887 `Si <- (Al<=0.1, ID<=12, Na<=0) [RHS<=0.7]` | #6951, #6959, #6974, #6975 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #6911 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #6899, #6900, #6903, #6904, #6964, #6965 | condizione ridondante × 6 |
| RHS=Si, soglia 0.6 | #7015 `Si <- (Al<=0.1, Ba<=0, ID<=12, Na<=0) [RHS<=0.6]` | #6994, #7001, #7012, #7032, #7046, #7048, #7054 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #7044 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #7045, #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7075 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #7076, #7091, #7138, #7140 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7272 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3) [RHS<=1.2]` | #7266 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7299 `K <- (Al<=0.8, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7273, #7286 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7278 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=1.2) [RHS<=1.2]` | #7292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7288 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7310 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #7329, #7427 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7312 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.1]` | #7392, #7413 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7372, #7376, #7389, #7410 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7390, #7414 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7385 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7336 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7340, #7404, #7425, #7429 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7379 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=1.2, Na<=0.9) [RHS<=1.1]` | #7344, #7377 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7350, #7398, #7400 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7349 `K <- (Al<=0.4, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7381 `K <- (Al<=0.5, Ba<=2, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7355 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7406 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7411 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7384 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7367 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7380 `K <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=1.1]` | #7387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7405 `K <- (Al<=0.4, Ba<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7433 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=1.2) [RHS<=1]` | #7434, #7498, #7500, #7548, #7565, #7568 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7455, #7464, #7483, #7484, #7490, #7520, #7529, #7530, #7531, #7532, #7534, #7535, #7546, #7550, #7553, #7554, #7569 | condizione ridondante × 19 |
| RHS=K, soglia 1 | #7587 `K <- (Ba<=0, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7586 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7437, #7477, #7524, #7541 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7439, #7456, #7466, #7527, #7536, #7556 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7440 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7465, #7491 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7443, #7444, #7470, #7494, #7537, #7561, #7563 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7472, #7501, #7566 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7571 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7450 `K <- (Al<=1.2, Ca<=2, Si<=0) [RHS<=1]` | #7590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7581, #7592 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7507, #7509, #7555, #7557 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1 | #7471 `K <- (Ba<=1, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #7475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7476, #7499, #7514, #7517, #7567 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7515, #7516, #7578, #7583 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7482 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7573, #7574, #7595 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7488 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | #7489, #7551, #7552 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503, #7518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7579, #7591 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7540 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=1]` | #7542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7635 `K <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.1, Si<=1.2) [RHS<=0.9]` | #7596, #7643, #7645, #7646, #7648, #7672, #7680, #7683, #7726 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7671 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1, Si<=1) [RHS<=0.9]` | #7597, #7644, #7649, #7650, #7673, #7678, #7701, #7703, #7705 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7743 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #7602, #7608 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7604 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=3) [RHS<=0.9]` | #7670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7607, #7610, #7612, #7614, #7615, #7624, #7654, #7655, #7686, #7687, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7744, #7755, #7756 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7609 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=0.7, Type<=3) [RHS<=0.9]` | #7617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7690, #7745, #7750 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7613 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #7657, #7712, #7718 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7662, #7707, #7746 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7627, #7676, #7747 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7661 `K <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=0.9]` | #7622, #7623, #7685, #7692, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.9 | #7628 `K <- (Al<=1.2, Ba<=0, Ca<=1, Mg<=1.2, Si<=0.9) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7630, #7668, #7696 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7634 `K <- (Al<=0.4, Ba<=1, Ca<=1, Na<=1.2, Si<=1.1) [RHS<=0.9]` | #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7636 `K <- (Al<=1.2, Ba<=1, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #7637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7739 `K <- (Ba<=1, Ca<=1, Na<=0.8, Si<=1) [RHS<=0.9]` | #7638, #7640, #7741 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7647 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=0.9]` | #7681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7652, #7653 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7656 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7663 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.9]` | #7720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7697 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7698, #7699 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7682 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #7702, #7704 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7730 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #7722, #7731 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7727 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733, #7738 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7800 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #7760, #7761, #7762, #7787, #7829, #7888, #7893, #7935, #7957, #7958, #7969, #7996 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8030 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #7763, #8099 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8003 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7881, #7894 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7869 `K <- (Al<=1.1, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.8]` | #7767, #7870, #7874, #7890, #8004, #8026, #8027 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7768, #7866, #7941 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7877 `K <- (Ca<=0, ID<=8, Si<=1.2) [RHS<=0.8]` | #7770, #7868 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7931 `K <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=0.8]` | #7771, #7830, #7889 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7812, #7840, #7843, #7912, #7915, #7918, #7985, #8045, #8091, #8131 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7838 `K <- (Ba<=0, Ca<=2, ID<=12, Si<=0.6) [RHS<=0.8]` | #7773, #7774, #7919, #7920, #8046, #8063, #8092, #8093, #8098 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8042 `K <- (Al<=0.5, Ca<=0, Mg<=0.5) [RHS<=0.8]` | #7778, #7803, #7851, #7873, #7927, #7940, #8054, #8058, #8064, #8107, #8112, #8117, #8127, #8130, #8154 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #7779 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7780 `K <- (Ca<=1, ID<=12, Mg<=1.2, Na<=1) [RHS<=0.8]` | #8119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7781, #7913, #7914, #7986, #7987, #7989, #8044, #8051, #8062, #8097, #8115, #8116 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #7908 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #7782, #7836, #7906, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7785 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=1.2, Type<=3) [RHS<=0.8]` | #7792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7959 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=0.8]` | #7786, #7892, #7974, #8006 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7788 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #7998, #8074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7790 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=0.8]` | #7900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7795, #8080, #8109 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8056 `K <- (Al<=0, Ca<=1, ID<=12) [RHS<=0.8]` | #7793, #7956 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824, #7834 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7934, #7966, #8000 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7828, #7967, #7975, #7978, #7979, #7984, #7994, #8001, #8016, #8017 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7905, #7973 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7807, #8021, #8104, #8105, #8143, #8144 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #7808 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #7809 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7916 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #7810 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7841 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #7811, #7847, #8096 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #8066, #8150 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8102 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7995 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=0.8]` | #7820, #7821, #7835 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #7992 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7826, #7963, #7993, #7999, #8015, #8070 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7878 `K <- (Ca<=1, ID<=12, Si<=0.5) [RHS<=0.8]` | #7837 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7839, #7853, #7988, #7990, #8095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8060, #8061 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7879 `K <- (Ca<=1, ID<=7, Si<=1.2) [RHS<=0.8]` | #7852, #8157, #8158 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7964 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1, Si<=1) [RHS<=0.8]` | #7854, #7960, #7965, #7968, #8002, #8067, #8072 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7856, #8146 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7860 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7928 `K <- (Al<=0.4, Ca<=1, ID<=12, Na<=1) [RHS<=0.8]` | #7862, #7929, #7939, #8133 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8094 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7865, #7904 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7871, #8033 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7961 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=0.8]` | #7882, #7887, #7895, #7896, #8010, #8014 | sbilanciata × 6 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884, #7997 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7885, #7886, #8069 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #7891, #7970, #8005, #8011, #8103 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7897 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #8068 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7962, #7977, #8071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7909 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7901, #8081 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7926 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2) [RHS<=0.8]` | #8048 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7981 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7938 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #8040 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #8077, #8101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7950, #7976, #8008 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #8078 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7953 `K <- (Al<=0.2, Ca<=1, Na<=1.1, Type<=3) [RHS<=0.8]` | #8084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7955, #8083 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7971 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=1) [RHS<=0.8]` | #7972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8009 `K <- (Al<=0.6, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8007, #8013, #8073 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8057, #8108, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #8106, #8145 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8075 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #8024 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8049 `K <- (Al<=0.5, Ba<=0, Ca<=2, ID<=12, Na<=1) [RHS<=0.8]` | #8050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8076 `K <- (Ca<=0, Na<=0.5, Type<=3) [RHS<=0.8]` | #8132 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8079, #8110, #8111 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8082 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #8087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #8126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8234, #8304, #8360, #8383, #8556 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8161, #8165, #8167, #8235, #8381, #8557, #8574 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8162, #8166, #8200, #8236, #8303, #8382, #8391, #8396 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8759 `K <- (Ca<=0, ID<=6, Na<=0.8) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8197, #8198, #8201, #8202, #8204, #8205, #8206, #8207, #8208, #8219, #8262, #8280, #8283, #8288, #8305, #8306, #8390, #8413, #8437, #8441, #8443, #8489, #8516, #8521, #8583, #8695, #8717, #8730, #8732, #8760 | condizione ridondante × 34 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8169, #8170, #8555, #8628, #8689 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8174 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8339, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8175 `K <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8176, #8177, #8346 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8178 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8179, #8347, #8348, #8468, #8561 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #8180 `K <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.2) [RHS<=0.7]` | #8231 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8263, #8294, #8439, #8479 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8209, #8460, #8518, #8563, #8567, #8668, #8734 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8212, #8239, #8290, #8667, #8733 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8211, #8264, #8296, #8438, #8495, #8500, #8520, #8669, #8713, #8735 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8492, #8593, #8753, #8754 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8187 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8189, #8213, #8461 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8292 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #8188, #8293, #8623, #8624 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8191 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8238, #8467, #8585, #8661 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8281, #8282, #8597, #8600, #8604 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8534, #8598, #8633, #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8210 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214, #8223, #8297, #8298, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8218, #8247, #8519, #8579, #8580, #8608, #8611, #8622, #8714, #8731 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8224, #8225, #8407, #8431, #8455, #8475, #8564, #8612 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8680 `K <- (Al<=0.2, Ba<=0, Na<=1, Si<=0.2) [RHS<=0.7]` | #8230, #8369, #8398, #8401, #8539, #8572, #8765, #8768 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8232 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.7]` | #8372, #8547, #8767 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8627 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #8237, #8251, #8528, #8571, #8577, #8638, #8721, #8722, #8744, #8750, #8761 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8242 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #8243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8246 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #8404, #8428, #8745, #8764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8450, #8639 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8249, #8255, #8258, #8697, #8698, #8746, #8748 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8449, #8749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8640, #8710 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8309, #8388, #8392, #8442 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8688 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8509 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #8268, #8270, #8320, #8527 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8312, #8313, #8581, #8726, #8742 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8272, #8523, #8526, #8543, #8544, #8573, #8607 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8273, #8524, #8541, #8552 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8274 `K <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8286, #8596 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8277, #8285, #8349, #8484, #8488, #8533, #8601, #8662, #8737, #8766 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8699, #8700 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8279, #8631 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8300, #8316, #8317, #8322, #8334, #8341, #8342, #8343, #8351, #8352, #8367, #8412, #8414, #8448, #8504, #8506, #8559, #8575, #8576, #8666, #8693 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8517, #8625, #8636, #8704 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8569, #8617 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8301 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.2) [RHS<=0.7]` | #8385, #8472, #8655 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8314 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #8644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8405, #8739 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331, #8403 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8336, #8353, #8665, #8694 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8502 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.2) [RHS<=0.7]` | #8337 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8338, #8340, #8729 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8345, #8469, #8659 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8356, #8663 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8477, #8660 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8459 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #8362, #8566, #8618, #8658 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8423 `K <- (Al<=0.2, Ca<=1, Na<=1.1, Si<=1.2, Type<=4) [RHS<=0.7]` | #8368, #8425 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8373 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8684 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8374 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8685 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #8375, #8545, #8595 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8540, #8548, #8554 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8379 `K <- (Al<=0.1, Ba<=1, Ca<=5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8758 `K <- (Ca<=1, ID<=1, Na<=1.2) [RHS<=0.7]` | #8387, #8621 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8408 `K <- (Al<=1.2, Ba<=0, ID<=1) [RHS<=0.7]` | #8389, #8393, #8626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8409 `K <- (Al<=0.5, Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8421 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8411 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8417 `K <- (Al<=1, Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8418, #8560 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8558, #8629, #8703 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8426 `K <- (Al<=0.4, Ca<=2, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8427 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8675 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8444, #8720 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8451 `K <- (Al<=0.8, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8453 `K <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #8476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8456 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8752 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8457 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8474 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8482 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8486, #8525, #8542 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8551 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8501 `K <- (Ba<=1, ID<=12, Si<=0, Type<=0) [RHS<=0.7]` | #8642, #8653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8514 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=11, Type<=0) [RHS<=0.7]` | #8614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8671, #8672 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8546 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8568 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8570 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Na<=0.4) [RHS<=0.7]` | #8616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8578 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #8701 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8586 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8679 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #8587, #8590 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8681 `K <- (Al<=0.4, Ba<=0, Na<=0.2, Si<=0.2) [RHS<=0.7]` | #8634 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8696 `K <- (Ca<=1, ID<=4, Si<=1.2, Type<=0) [RHS<=0.7]` | #8664 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8673 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=3) [RHS<=0.7]` | #8769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8692, #8712 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9319 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9529 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8845, #8895, #9577, #9605, #9692 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #8988, #9695 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8907, #8908, #9033, #9039, #9043, #9127, #9136, #9173, #9495, #9497, #9499, #9655, #9656 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #9035, #9128, #9669 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8784 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9661 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8803, #9063 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8791 `K <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #8792, #9059, #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8793 `K <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9056 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9055, #9057, #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8795 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8802, #8862, #9012, #9058 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9223 `K <- (Ba<=1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #9366 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8799 `K <- (Al<=0.8, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9062, #9218, #9248, #9369 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8801 `K <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9546 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8804, #8928, #8931, #9544 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8805 `K <- (Al<=1, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=0.6]` | #8927, #8933, #9545 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9392 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #8806, #8841, #8843, #8844, #8848, #8851, #8852, #8855, #8868, #8869, #8870, #8893, #8899, #8941, #8942, #8943, #8972, #8974, #8993, #9008, #9022, #9025, #9151, #9190, #9238, #9242, #9294, #9295, #9386, #9388, #9403, #9408, #9409, #9460, #9463, #9464, #9476, #9541, #9565, #9591, #9603, #9604, #9613, #9701, #9702, #9704 | condizione ridondante × 46 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8807, #8837, #8875, #8878, #9407, #9462, #9602 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8808, #8838 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8809 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8877, #8879, #8881 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8811 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8882, #8885, #8887, #9099, #9269, #9511, #9536 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8812 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #9272, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8813 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8886, #9273 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8820, #8824, #8938, #9559 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8815, #8835, #9213, #9621 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8898, #8940, #8994, #9007, #9015, #9201, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8823 `K <- (Ba<=1, ID<=1, Mg<=0.4, Si<=0.2) [RHS<=0.6]` | #9095, #9585, #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8825 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #8829, #8860, #8992, #9204, #9205, #9206, #9401 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9372 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #8828, #8857, #8858, #9203, #9371, #9374, #9383, #9398, #9560 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8830 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8832, #9212, #9378, #9379 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8831, #9575, #9584 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8833, #9370, #9381, #9465, #9467, #9514, #9520 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9215 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8834, #9097, #9376, #9469, #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8836, #8998, #9000, #9110, #9296, #9600 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9120 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9393, #9442 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #8883, #9049, #9707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8847 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.2) [RHS<=0.6]` | #8846, #8849, #9161, #9566, #9578 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #9252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8859 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #8861, #9083, #9433 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8958 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #9435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #8876, #9034, #9068, #9069, #9640 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9513 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #8880 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9351 `K <- (Al<=0.2, Ca<=1, Na<=0) [RHS<=0.6]` | #8884, #8892, #9239 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8888 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9687 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8889, #8939, #9004, #9207, #9208, #9222, #9389, #9454, #9455, #9458, #9474, #9563 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8890 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #9466 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8891 `K <- (Al<=0.5, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.6]` | #8936, #9077, #9363, #9385, #9576 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9243 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8897 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #9217, #9220 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8901 `K <- (Al<=0.4, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8900, #8902 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8909 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #8910, #9380, #9562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8914, #8935, #8967, #9019, #9311, #9312, #9314, #9347, #9348, #9350, #9450, #9547, #9548, #9638, #9639 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8919 `K <- (Ca<=2, Mg<=1.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9333, #9503 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8920 `K <- (Ca<=2, Mg<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #9037, #9334 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8921, #9281 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9555 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #9630 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9634 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.6]` | #8930, #9635 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8932 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #9556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #8934, #9636 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9487 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #9115, #9447 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9275 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9181 `K <- (Ba<=0, Na<=0, Si<=1.1, Type<=0) [RHS<=0.6]` | #8953, #8979, #9187, #9298, #9504 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9122 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #8955, #8957, #9434, #9481, #9485, #9523, #9525, #9527 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9117 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #8956, #8973, #9118, #9438, #9439, #9482, #9483, #9484, #9524 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9647 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #8962, #8965, #9150, #9329, #9534, #9551 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9659 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #8969, #9189 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9550 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8971, #9145, #9146, #9170, #9557 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9112 `K <- (Ca<=2, ID<=12, Si<=0) [RHS<=0.6]` | #8981, #8986, #9188, #9231, #9234, #9425, #9492, #9521, #9623 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9424 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8987 `K <- (Al<=0.5, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9219, #9221 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9451 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #8996, #9293, #9589, #9610 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9391 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #9002, #9289, #9321, #9373, #9384, #9654 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9297 `K <- (Al<=0.1, Ba<=0, Na<=0) [RHS<=0.6]` | #9005, #9387 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9006 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #9021, #9116, #9690, #9706 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9152 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9009, #9355, #9629 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9010, #9162, #9286, #9357 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9154 `K <- (Al<=0.5, Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #9011 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9508 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9301 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9016, #9304, #9305, #9307 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9017 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #9302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9018 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9303, #9441 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109, #9200 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9036 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #9101, #9168, #9590 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9038, #9177, #9650 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9040 `K <- (Al<=0.6, Ca<=3, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9074, #9683 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9108, #9429, #9665 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9075 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9050, #9084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9052 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9229 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=1.2) [RHS<=0.6]` | #9053 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9065, #9249, #9260, #9518 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066, #9067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174, #9649 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9096, #9517 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9085 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=1.2) [RHS<=0.6]` | #9089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9360, #9364 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9164 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9106 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9320, #9322 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9119 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.1, Type<=0) [RHS<=0.6]` | #9437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9121 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.5, Type<=4) [RHS<=0.6]` | #9310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9123 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.6]` | #9309, #9440 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9133 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #9674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9140, #9528 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9641 `K <- (Al<=0.7, Ca<=3, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9141, #9143, #9327, #9530 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9172 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9142 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9644 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9144, #9326, #9531, #9645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9330 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9148, #9149, #9532, #9533, #9648, #9651 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9358 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #9155, #9356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9158, #9160, #9627, #9628 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9157 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9159, #9359, #9625 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9169, #9278, #9332, #9549, #9553 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9176, #9554 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9197, #9349 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9209 `K <- (Ba<=0, ID<=5, Mg<=0.4, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #9202, #9210 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9211 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9382, #9468, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9367, #9368 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9225 `K <- (Ba<=1, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9519, #9522, #9688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9316, #9394 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9404 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #9271 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9317 `K <- (Al<=1, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9323 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9328 `K <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9335 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9340 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9444 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9390 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #9657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9412, #9452, #9480, #9564, #9606 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9402 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=0.6]` | #9461, #9587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9453 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #9411, #9593 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9486 `K <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=0.6]` | #9611 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9597 `K <- (Ca<=2, Si<=0, Type<=1) [RHS<=0.6]` | #9498, #9501, #9502, #9558, #9598, #9624 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9507 `K <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=0.6]` | #9535 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9601 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9733, #9735, #9739, #9744, #9745, #9751, #9753, #9757, #9758, #9764, #9772, #9780, #9783, #9797, #9799, #9801, #9809, #9821, #9822, #9830, #9832, #9848, #9849, #9853, #9854, #9857, #9861, #9876, #9881, #9883, #9891, #9911, #9938, #9954, #9970, #9972 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9712, #9769 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9818, #9878 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9718, #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9719 `K <- (Al<=0.8, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9755, #9834, #9912 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9721, #9722, #9754, #9844, #9905, #9955, #9959 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9864, #9889 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9762 `K <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9725, #9734, #9736, #9741, #9748, #9752, #9756, #9765, #9775, #9863, #9877, #9882, #9890, #9892, #9897, #9910, #9914, #9920, #9931, #9953, #9969, #9971 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9763 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #9768, #9777, #9781, #9789, #9798, #9808, #9811, #9870, #9901, #9927 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9770 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #9803, #9820, #9944 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9792 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #9779, #9896, #9939, #9940 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9819 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #9807, #9829, #9831, #9841, #9871, #9893, #9899, #9900, #9902, #9925, #9930 | condizione ridondante × 11 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9843 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9879 `K <- (Al<=1.1, Ca<=1, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9924 `K <- (Al<=0.8, ID<=8, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.5]` | #9935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10174 `K <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.4]` | #9991, #9995, #9996, #9997, #9998, #9999, #10006, #10007, #10012, #10013, #10018, #10019, #10024, #10026, #10027, #10028, #10029, #10031, #10032, #10033, #10043, #10055, #10058, #10061, #10062, #10064, #10067, #10090, #10097, #10112, #10136, #10138, #10151, #10176, #10177, #10178 | condizione ridondante × 36 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10189, #10190, #10199, #10200, #10201, #10202, #10208, #10209, #10215, #10217, #10226, #10241, #10260, #10272, #10273, #10274, #10299, #10308, #10309, #10323 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10193 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10211, #10298 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310, #10318 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10306 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10300 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10358 `K <- (Ca<=0, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10338, #10344, #10346, #10359, #10361, #10364, #10365, #10368, #10370, #10381, #10383, #10387, #10394, #10398, #10400, #10403, #10405, #10408, #10420, #10421, #10422, #10425, #10434, #10443, #10481, #10487, #10516, #10522, #10532 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #10594 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10627, #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #10692 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10723, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #10749 `Ca <- (RI<=1.2) [RHS<=11]` | #10748, #10750, #10751, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10758 `Ca <- (Type<=4) [RHS<=10]` | #10754, #10755, #10756, #10757 | sbilanciata × 4 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10762, #10769 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10791, #10792 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10774, #10776, #10780, #10782, #10785, #10786, #10787 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10793 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #10837, #10840 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10822 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #10795, #10801, #10803, #10806, #10808, #10819, #10820, #10844, #10851 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10796, #10800, #10824, #10842, #10843, #10852, #10863 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825, #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10823 `Ca <- (K<=1.2, Si<=0.7, Type<=4) [RHS<=7]` | #10804, #10845 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10856 `Ca <- (Al<=0.2, ID<=12, K<=0.4) [RHS<=7]` | #10809 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10838 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10826 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #10828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10829 `Ca <- (Ba<=1, Na<=0.6, Si<=1.2) [RHS<=7]` | #10864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10831, #10855, #10861 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10848, #10849 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10867, #10956 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #11006 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10910 `Ca <- (K<=0, Si<=1.1, Type<=4) [RHS<=6]` | #10869, #10894, #10962, #10967 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10871 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #10876, #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10906, #10942, #10968, #10991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873, #10959 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875, #10880, #10931 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10933 `Ca <- (Al<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10877, #10878, #10901, #10921, #11008 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10897, #10900, #10923, #10940, #10982, #10984, #11000 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10935 `Ca <- (K<=1.2, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10883, #10884, #10887, #10889, #10892, #10936, #10943, #10947, #10948, #10964, #10966, #10979, #10986 | sbilanciata × 12; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10885, #10903, #10960 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10886, #10888, #10890, #10944, #10945, #10972, #10977 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10946 `Ca <- (Al<=0.8, Ba<=0, Na<=0.5, Si<=1.2) [RHS<=6]` | #10891, #10953 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10994 `Ca <- (Al<=0.4, K<=0.5, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10992 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10899 `Ca <- (ID<=4, Na<=1.2) [RHS<=6]` | #10909, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10915, #10952, #11007 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10922 `Ca <- (Ba<=0, Na<=0.3, Si<=1.2) [RHS<=6]` | #10975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10932, #10951, #10965, #10980 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10954, #10955, #10969, #10970, #10987, #10997, #10998 | condizione ridondante × 7 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011, #11155 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11012, #11259, #11260 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11014, #11016, #11086 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11289 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11133, #11184, #11195, #11227, #11228 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11040, #11042, #11043, #11054, #11104 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11025 `Ca <- (Al<=0.4, Na<=0, Si<=1.2) [RHS<=5]` | #11078, #11097, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11026 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027, #11100, #11204 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11177 `Ca <- (Al<=0.1, Mg<=1.2, Type<=4) [RHS<=5]` | #11032, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11036, #11051, #11052, #11053, #11094, #11095, #11144, #11147, #11152, #11171, #11175, #11178, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11081, #11101, #11196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154, #11207 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11145, #11146, #11150, #11161, #11202, #11219, #11220, #11222, #11223, #11263, #11266 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11212, #11215, #11264 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11047 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #11067, #11211 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11048 `Ca <- (ID<=12, K<=0.5, Si<=0.2) [RHS<=5]` | #11128, #11275, #11279 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11050 `Ca <- (ID<=12, K<=0.3, Si<=1.2) [RHS<=5]` | #11080, #11119, #11120, #11174, #11271 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11238 `Ca <- (K<=0.3, Na<=0.4, Si<=1.2) [RHS<=5]` | #11057, #11058, #11065, #11181, #11191 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11059, #11068, #11216 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11060, #11070, #11180, #11190 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182, #11192 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11233 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #11063, #11071, #11072, #11075, #11077, #11235, #11236 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11187, #11198 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11224 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11131, #11188, #11189 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11073, #11074 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11121, #11122 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11262, #11274 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11109 `Ca <- (K<=0.4, Na<=0) [RHS<=5]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11118, #11132, #11213, #11225, #11291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11112, #11165, #11253, #11273 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268, #11284 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11134 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11255 `Ca <- (Al<=0.4, ID<=2) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11141 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11142 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.6) [RHS<=5]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11157 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11194 `Ca <- (Al<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=5]` | #11249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11229 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5) [RHS<=5]` | #11237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11250 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #11243 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11246, #11247, #11248 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11272 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11293, #11310, #11323, #11324, #11332, #11352, #11373, #11380, #11383, #11386, #11413, #11414, #11433, #11434, #11435, #11443, #11444, #11446, #11468, #11473, #11474, #11481, #11482, #11483, #11492, #11496, #11510, #11512, #11514, #11544, #11595, #11597 | condizione ridondante × 18; sbilanciata × 14 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295, #11348 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11296, #11307, #11321, #11518 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11412 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11302 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #11410, #11520, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11484 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | #11308, #11334, #11385, #11594 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11333, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11331, #11337, #11379, #11382, #11384, #11387, #11450, #11555 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11375, #11411, #11445, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11326, #11400 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11327, #11329, #11593 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11557 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11330, #11335, #11402, #11449 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11522 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #11339, #11408, #11486, #11517 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416, #11499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11342, #11344 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11415, #11423, #11502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11489 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #11347 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11350, #11454, #11515, #11516, #11599 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11403 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #11351, #11370, #11477, #11551, #11559 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428, #11429, #11430 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11359, #11422 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355, #11501 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425, #11572 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11361 `Ca <- (K<=0, Na<=0.9, Si<=1.1, Type<=2) [RHS<=4]` | #11432 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362, #11424 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11409 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #11363, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11365, #11376, #11464, #11575 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11491 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #11367 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11372 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #11388, #11573, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11395 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #11465, #11535 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398, #11591 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11399, #11493, #11533, #11550, #11566, #11584 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11588 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=4]` | #11401, #11530 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11405 `Ca <- (Al<=0, ID<=10, Si<=1.2) [RHS<=4]` | #11538 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11407 `Ca <- (Ba<=1, Na<=0.7, Si<=0) [RHS<=4]` | #11523, #11602 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11431 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11479, #11494, #11532, #11534, #11546, #11569 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11560, #11561, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11556 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11448, #11565 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11455 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.5) [RHS<=4]` | #11453, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11459 `Ca <- (ID<=4, K<=0.2, Na<=1.2) [RHS<=4]` | #11463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11475 `Ca <- (ID<=12, K<=0.3, Na<=1.1, Si<=1.2) [RHS<=4]` | #11476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11574 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #11506 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11583 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11531, #11545 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11540, #11578 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11541 `Ca <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.9) [RHS<=4]` | #11537, #11576 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11610 `Ca <- (Al<=0, ID<=12, Na<=0.3) [RHS<=3]` | #11611, #11612, #11628, #11796, #11799, #12013, #12160, #12212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #11613 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #12107, #12340, #12346 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11676, #11680, #11681, #11905, #11936, #11937, #11949, #11967, #11982, #12073, #12074, #12080, #12199, #12352, #12359, #12382, #12433, #12487, #12488 | condizione ridondante × 22 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11616, #11833, #11840, #11858, #11870, #11976, #12017, #12099, #12246 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #11807, #12026, #12042, #12305, #12360, #12399, #12459 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12253, #12281 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11914, #11962, #12022, #12096, #12102, #12217, #12222, #12248 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #12098, #12207, #12361, #12362, #12366, #12396, #12457 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11622 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #11697, #11909, #12256 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11623, #11729, #11929, #12307 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12276 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11625, #11989, #12018, #12227 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12408 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11631, #11669, #11670, #11671, #11786, #11792, #11793, #11964, #12049, #12479, #12480 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11686, #12203, #12380, #12388, #12392, #12393 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11944, #12383, #12400 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11926, #11994 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11641, #11948, #12039, #12385, #12496, #12497 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12012 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #11643, #12322 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12326 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #11644, #11707, #12005 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11645, #11646, #11873, #12002, #12007, #12228, #12467 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #11647, #11649, #12419, #12422 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11803 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #11648, #11710, #12003, #12185, #12421, #12423 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650, #12186 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #11651, #11656, #12006, #12316, #12317, #12471, #12472 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11653, #11712, #12008, #12309, #12318 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11797 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #11657, #12180, #12324, #12405, #12469 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11658, #11685, #12070, #12323, #12473 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11665 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Type<=0) [RHS<=3]` | #11663, #11667, #11728, #11753, #11998, #12128 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11664, #11931, #11934, #12176 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11666, #11717, #11718, #11743, #11744, #12000 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11668 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #11683 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #11677, #11682, #11938, #12489 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12077 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678, #11939, #12072, #12079 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12078 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11679, #11702, #11882, #11941, #12016 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #11684, #12062, #12209 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11860, #11861, #11895, #11896, #12219, #12252, #12254 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11688, #11695, #11696, #12194, #12195, #12196, #12327, #12328, #12329, #12330, #12333, #12334, #12337, #12338, #12339, #12430 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11691, #11692, #11775, #11834, #11890, #11892, #12100 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11693 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #11699, #12331 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12082, #12190, #12432 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #11698, #12250 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11811, #11871, #11885, #11945, #12403 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #11957 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11705, #11893, #11912, #12445 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #11709, #11874 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12312 `Ca <- (ID<=12, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=3]` | #11711, #12004, #12401 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12165 `Ca <- (Al<=0.9, ID<=12, K<=0.1, Na<=0.8) [RHS<=3]` | #11713, #11875, #12313, #12321 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738, #12171 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11719, #11720 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721, #11747, #11749, #11751, #11933, #12135 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11722, #11755, #11756, #12139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11723, #11726, #11727, #11737, #11742, #12142 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12216 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=3]` | #11730, #11732, #11883, #12280, #12491 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12137 `Ca <- (K<=0.3, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11921, #11928, #12140, #12147 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11748, #11917, #11932, #12149 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12148 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #11750 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11920, #11942, #12145, #12381, #12451, #12463, #12464 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #11759 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #12376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11761 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #11956, #12378, #12462 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12268 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.1, Si<=1) [RHS<=3]` | #11763, #11769, #11770, #11772, #11777, #11810, #11812, #11847, #11849, #11850, #11852, #11853, #12033, #12091, #12095, #12266, #12267, #12431 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11766, #11817, #11818, #11827, #11851, #11854, #11855, #11866, #11872, #11876, #11878, #11879, #11880, #12043, #12044, #12151, #12152, #12153, #12154, #12156, #12198, #12204, #12225, #12243, #12244, #12251, #12295, #12372, #12428, #12485, #12486 | condizione ridondante × 24; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #11767, #12083, #12084, #12085, #12086, #12087, #12088, #12089, #12092, #12264, #12448 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #12279 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #11768, #11778, #11910, #11911, #11915, #12257, #12258, #12259, #12261 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #12273 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.7, Si<=0.9) [RHS<=3]` | #11771, #11822, #11823, #11826, #11835, #11836, #11841, #11856, #11865, #11886, #11887, #12272, #12284, #12290 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11773, #11813, #11848, #12241 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11832 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #12025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #11780, #12052, #12478 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #11784, #12056, #12109, #12236 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790, #12404, #12481 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11794 `Ca <- (Al<=1.2, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=3]` | #11791, #12112, #12114, #12167 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12182, #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12183, #12413, #12416, #12417 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802, #12184 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11804 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #11805, #12187, #12410, #12424 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11819 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11844, #12150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11814, #11815, #11821, #11903, #11907, #12155, #12205, #12242, #12255, #12263 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #11981 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Na<=1.2) [RHS<=3]` | #11816, #11906, #12245, #12247, #12262, #12373 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12094 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=3]` | #11820, #12192, #12493 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11831 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11824, #12201, #12494 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12283 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=1) [RHS<=3]` | #11825, #11961, #11965, #11990, #12265 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11877 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #11828, #11843, #11864, #12200, #12285, #12341, #12344, #12484, #12492, #12495 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11867, #11869 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12292 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #11838 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11839, #11868, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11842, #11904, #11966, #11980, #11985, #12226, #12434, #12444 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11845, #11881, #11888, #11889, #12189, #12239, #12240, #12353, #12379, #12387, #12482 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11846, #11988, #12101, #12206, #12294, #12354, #12394, #12458, #12460, #12461 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #12045, #12343, #12348 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11913, #11971, #11973, #12047, #12218, #12260, #12435, #12441, #12442, #12443, #12447, #12490 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12202, #12249 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11894, #11898, #11899, #12193, #12332, #12335, #12437, #12446 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11897, #11902, #11978, #11992, #12336, #12436, #12440 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12365 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #11901, #11977, #12093, #12197, #12355, #12364, #12384, #12439, #12466 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12027 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #11916, #11923 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11946 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Si<=0.1) [RHS<=3]` | #11935, #11943, #11947, #12269 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11955 `Ca <- (Ba<=0, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #12126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12221 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=3]` | #11960, #11979 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11999 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12010 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12035 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356, #12453 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12054 `Ca <- (ID<=12, K<=0.9, Mg<=1, Na<=1.2) [RHS<=3]` | #12055, #12057, #12058, #12110, #12113, #12115, #12168, #12235, #12237, #12238, #12304 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12409 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12164, #12420 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12214, #12325 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12418 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12270 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=3]` | #12097, #12103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12116 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12129 `Ca <- (K<=1.2, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #12386, #12395 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308, #12320, #12414 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12159 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #12311, #12315 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #12277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12301 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #12468 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #13606, #13718, #13958, #13965 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12501 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #12509, #12512, #12513, #12641, #12643, #12796, #12847, #13261, #13262, #13265, #13602, #13607, #13608, #13610, #13962, #14015, #14016, #14019, #14021, #14022, #14023, #14024 | condizione ridondante × 22 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #12504, #13611 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13876 `Ca <- (ID<=4, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12505, #12853, #13102, #13639, #13961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12507, #12514, #12518, #12546, #12630, #12818, #12831, #12834, #13296, #13640, #13649, #13888, #13983, #14065 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #12840, #13973 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12511, #12551, #12845, #13949 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12792 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12516, #12793, #12794, #12795, #13279, #13534 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13300 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #12519, #12585, #12587, #12589, #12590, #12592, #12593, #12824, #12825, #12827, #12828, #13297, #13889 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12811, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #12523, #13303 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12548, #12835, #13304, #13942, #13982, #14062 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13945 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12526, #12800, #13696 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #12529, #13203, #13314, #13389, #13464 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13148, #13214, #13387, #13518, #13635, #13756, #13783 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12533, #13317, #13898 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12710, #12726, #12746, #12898, #12904, #13213, #13277, #13320, #13379, #13401, #13638, #13903, #14043 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13276 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12536, #13211, #13326, #13331, #13900, #14004 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12538, #12567, #12745, #12762, #12930, #13004, #13388, #13421, #13511, #13520, #13622, #14046 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12689, #12727, #13006, #13212, #13221, #13222, #13270, #13325, #13397, #13472, #13637, #13785, #13792, #13907, #13908, #14013, #14026 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #12542 `Ca <- (Ba<=1, ID<=12, Mg<=0, Si<=0.3) [RHS<=2]` | #12605, #12609, #12610, #12842, #12843, #12844, #13284, #13910 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #12547, #12832, #13355, #13874, #13947, #13959, #13975, #13981, #14095 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12549, #12836, #13970 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14064 `Ca <- (Al<=0.8, ID<=9, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12550, #12552, #12837 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13682 `Ca <- (Al<=1.2, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #12553, #12555, #13540, #13543, #13691, #13692, #13741, #13742, #13747 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #13436, #13448, #13556, #13687, #13744 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12814 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12556, #12798, #13301, #13536, #13548, #13625, #13684, #13739, #13815 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13299 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #12557, #12558, #13545, #13557, #13694, #13699, #13749, #13750, #13807 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12560, #13428 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #12561 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #12628, #12629, #12638, #12646, #12841, #13108, #13110, #13605, #13615, #13648, #13650, #13654, #13686, #13690, #13713, #13743, #13754 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13753 `Ca <- (Ba<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5) [RHS<=2]` | #12563, #12564, #13704, #13746 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #12565, #13555, #13710, #13811 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12570, #12571, #12760, #12829, #12863 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12780 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.6, Type<=2) [RHS<=2]` | #12572 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12573 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #12574, #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13066 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575, #13254 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578, #12631, #12632, #12633, #13101, #13339, #13340, #13342, #13348, #13349, #13875, #14054 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13561, #13619 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13288 `Ca <- (ID<=9, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12591, #12826, #13281, #13298 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12588, #12823, #13890, #13891 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12594 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #12596, #12777, #13420, #13894 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12595 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #12601, #12602, #12695, #12766, #12790, #13206, #13225, #13418, #13566, #13582, #13737, #13904 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13311, #13764, #13905 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12599 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #13583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12612, #12668, #12669, #12867, #12869, #12893, #12894, #12918, #13022, #13139, #13140, #13141, #13463, #13473, #13512, #13591, #13837 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12613, #12615, #12620, #12623, #12750, #12775, #12929, #12963, #12968, #13005, #13231, #13242, #13371, #13385, #13422, #13427, #13506, #13594, #13667, #13669, #13672, #13940, #13956, #13986, #14041 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12617, #12621, #12622, #12917, #12957, #13250, #13517, #13528, #13666, #13933, #14040, #14090 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12873, #13142, #13144, #13145, #13496, #13523, #13665, #13679, #14070, #14074 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485, #13588, #13662 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12936, #14091 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12625, #13423, #13531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12634, #13613, #13656 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12635 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #12637, #12648, #12650, #13107, #13410, #13652, #13653, #13655 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14020 `Ca <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.8, Type<=1) [RHS<=2]` | #12636, #12645, #13103, #13260 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13651 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263, #13264 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13105 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12652 `Ca <- (Al<=1.1, ID<=7, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #13109, #13660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12728, #13037, #13051, #13052, #13053 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12657, #12658, #12666, #12674, #12731, #12732, #12733, #13031, #13034, #13038, #13043, #13488, #13490, #13495, #13504, #13817, #13853 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12659, #12857, #13204, #13452, #13454, #13825 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #12660, #12716, #12730, #13047, #13513, #13823, #13824, #13826, #13827, #13828, #13829, #13830, #13833 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13462 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.9) [RHS<=2]` | #12661, #12662, #12663, #12664, #12665, #12703, #12708, #12725, #12738, #12749, #12755, #13017, #13028, #13058, #13059, #13062, #13402, #13404, #13467, #13500, #13508, #13818, #13820, #13839, #13861 | condizione ridondante × 16; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #12667, #13399, #13403, #13514 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12670, #12881, #12883, #13136, #13138, #13147, #13530, #13845 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12671, #13243, #13521, #13848 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12672, #12890, #13046, #13049 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12675, #12743, #13050, #13055, #13056, #13501, #13503, #13819, #13856, #13857 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12676 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12707, #12954, #12977, #12978, #13077 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13893 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12677, #12953, #13074, #13115, #13727 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13076 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12678, #12991, #13073, #13075, #13085, #13098, #13114, #13116, #13117, #13118, #13152, #13160, #13191, #13192, #13390, #13400, #13849, #13855, #13862, #13867 | condizione ridondante × 14; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12887 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12680, #12712 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12971, #12972, #12989, #13196, #13987, #14082 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13063, #13519, #13831, #13832, #13916, #13917, #13920, #13921, #13922, #13996, #13998, #14009 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12684, #13019, #13216, #13471, #13834, #14011 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12722, #12856, #13479 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12688 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #13481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12751, #13393, #13394, #13859, #13860 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13374 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=2]` | #12692, #12701, #12868, #12931, #12969, #13079, #13143, #13180, #13578, #13670, #13795, #13936, #14066, #14089 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13095 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #12696, #12697, #12996, #13090 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13173, #13487, #13507 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13906 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #12699 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12734 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #12705, #12753, #12757, #12905, #13035, #13189, #13491, #13863 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12706, #12754, #13273, #13629, #13633, #13765, #13767, #13858, #14006 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13097 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12709, #12979, #12990, #13091 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12711 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=1.1) [RHS<=2]` | #12899, #12942, #13134, #13843 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13010, #13011, #13054, #13064 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12714, #12913, #13127 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12715 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.2) [RHS<=2]` | #13018, #13398, #13510, #13842 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12717 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13020 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #12718, #12874, #12886, #13847 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #12720, #13137, #13164, #13166, #13846, #13852 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #14047 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12921 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12723, #12877, #12926, #13169, #13395, #13475 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #13484 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12735 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #12736, #12737, #12906, #12907, #12908, #12909, #12938, #13013, #13036, #13120, #13124, #13492, #13493 | sbilanciata × 9; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12892, #12944, #13014, #13015, #13188 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12744, #12940, #12941, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | sbilanciata × 5; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13330 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #12752, #12961, #12992, #12993, #12994, #13380, #13381, #13391 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13636 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #12756, #13777 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12761 `Ca <- (Al<=0.4, K<=0, Na<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #12781, #12864, #13620, #14071, #14077 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12763, #12764, #12768, #12770, #13224, #13227, #13233, #13313, #13579, #14014 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13226 `Ca <- (Al<=0.4, Na<=0, Si<=0.3, Type<=1) [RHS<=2]` | #12767, #12782, #12952, #13585, #13623, #13796, #14038 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772, #13570, #13624 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13574 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #12779, #12784 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13572 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #12783, #12785 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12788, #12789, #13587, #13781, #14079, #14080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13577, #13603 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13429, #13535, #13683, #13738, #13980, #14092, #14093, #14094 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12807 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #12799, #13537, #13554, #13685, #13709 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13549, #13550, #13701, #13702, #13703, #13706, #13812 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #14018 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13446, #13552, #13707, #13809 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #13547, #13553, #13708, #13810 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12812, #13305 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12815, #13748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13544, #13715, #13716, #13814 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12819, #13971 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820, #13984 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #12821, #12848, #12849, #12850, #13282, #13294, #13364, #13367, #13430, #13641, #13886, #13955, #13974, #13979, #14058 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #13642 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #12822, #13643, #13976, #13978 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12830 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #12838, #13302, #13969 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12839, #13100, #13287, #13341, #13343, #13882, #13950, #13963 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12851 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #13361, #13647, #13960, #13964, #13977 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13723 `Ca <- (Al<=0, ID<=9, Si<=0.1) [RHS<=2]` | #12852, #12855 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007, #13009 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008, #13027, #13844 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13564 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #12866 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12897 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12870, #12872, #12915, #12916, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13186, #13593, #13598, #13835, #13838, #14067, #14069, #14085 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12875 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=2]` | #12985, #13024, #13048, #13840, #13866 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13474 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #12876, #13497 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12888 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12878, #12889, #13135, #13457, #13476, #13515 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12885, #13478 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #12937, #13480, #13482 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13245 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #12891, #12927, #13268, #13375, #13505, #13527, #13596, #13668, #13671, #13677, #14034 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #12902 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #12900, #12903, #13121, #13123, #13157 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12910, #12935, #13125, #13126, #13128, #13133, #13159, #13171, #13172, #13174, #13175 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12919, #13167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045, #13168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #12924, #13182, #13183, #13184, #13185, #13663, #13675, #13676 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13793 `Ca <- (K<=1.2, Mg<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #12928, #12932, #12967, #12970, #13096, #13165, #13181, #13458, #13661, #13799, #13800, #14025, #14045, #14088 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13271, #13321, #13993 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14031 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=2]` | #12946, #14044 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12955 `Ca <- (Al<=0.5, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #13081, #13082, #13084, #13087, #13093, #13119, #13153, #13178, #13763, #13779, #13782, #13850 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13237 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13248, #13934 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12959, #13780 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13195, #13425, #13426, #13937, #13939, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13092 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #12975, #13088, #13089, #13149, #13151, #13154, #13158, #13161, #13162, #13163, #13177, #13179 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12983 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12988 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13040 `Ca <- (Al<=0.6, Ba<=1, K<=1, Mg<=1.2, Na<=0.9, Si<=0.4) [RHS<=2]` | #13033, #13122 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13044, #13061, #13205, #13207, #13208, #13220, #13632, #13771, #13919 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13060, #13854, #13911, #13914, #13918, #13926, #13995, #14007 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13065 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13071, #13255, #13256, #13406, #14051 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13069, #13533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13770 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Na<=1.2, Type<=0) [RHS<=2]` | #13086, #13094, #14078 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13769 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13155 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13202, #13923, #13924, #13927, #13997, #14002 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13218, #13628, #13734, #13775, #13789 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13736, #13776, #13788 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14032 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=2]` | #13217, #13318, #13459, #13461, #13901, #14012 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13323, #13759, #13766, #13915, #13999, #14000 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13316, #13329 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13912, #13913, #13990, #13991, #14001 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13705 `Ca <- (Al<=0.7, ID<=9, K<=0.5, Mg<=0.8, Na<=1) [RHS<=2]` | #13278, #13280, #13290, #13693, #13698, #13711 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13869 `Ca <- (ID<=10, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13285, #14063 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13871 `Ca <- (ID<=10, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13286 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13714 `Ca <- (Al<=0.7, ID<=8, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13813 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13295 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13310 `Ca <- (Al<=0, K<=0, Si<=1.2, Type<=0) [RHS<=2]` | #13565, #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #14008, #14010 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13324, #13334, #13634, #13757, #13758, #13760, #13761, #13762, #13772 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #13344, #14060 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #13356, #14059 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13363 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13887, #14057 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13372 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13794, #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13524 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13443 `Ca <- (ID<=3, K<=0.6, Mg<=1.2, Na<=1) [RHS<=2]` | #13435, #13542 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445, #13551, #13751 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13451 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=1.2) [RHS<=2]` | #13465, #13466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13989 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #13453, #13468, #13486, #13678, #14087 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13526 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #13571, #13797, #14035 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13712, #13752 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13589 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=2]` | #13590, #13597 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13592 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #13599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14042 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.8, Si<=0) [RHS<=2]` | #13805, #13806 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13841 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14099 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #14375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14378, #14671, #14709, #15550, #15602, #15615 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14103, #14104, #14366, #14367, #14371, #14384, #14386, #14406, #14549, #14686, #14695, #14708, #15773 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14399, #14550, #15274 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15303 `Ca <- (Al<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=1]` | #14106, #14107, #14387, #14390, #14401, #14402, #14668, #15275, #15276, #15280, #15281, #15282, #15516, #15759, #15776, #15784 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14309 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14205, #14310, #14644 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15766 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #14112, #14125 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14113 `Ca <- (Al<=0.2, ID<=4, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1]` | #14404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14500, #15239 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14311, #14316, #14317, #14501 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14139, #14313, #14521, #14579, #15678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14120, #14137, #14138, #14146, #14318, #14319, #14596, #15191, #15241, #15249, #15250 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14145, #14260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14529 `Ca <- (Al<=0, ID<=12, Mg<=0.9, Na<=0.3) [RHS<=1]` | #14123, #14126, #14178, #14215, #14557, #14569, #14676 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14290, #14315, #14625 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14663 `Ca <- (Al<=0.4, ID<=11, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14129, #14172, #14188, #14217, #14568, #14665, #14666, #14696, #15174 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14130, #14132, #14141, #14324, #14578, #14643, #14679, #14687, #15193, #15228, #15232, #15234, #15716 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14133 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.2) [RHS<=1]` | #15187, #15254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14163 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=1.1) [RHS<=1]` | #14134, #14209, #14329, #14532, #15221, #15349, #15351, #15498, #15563, #15600, #15727 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #15240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15273 `Ca <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14136, #14592, #15255 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14149 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14140, #15269 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #15185, #15271 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15186 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14150, #15173, #15226 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15706, #15815, #15816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14154 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #14320, #14364, #14449, #14463, #14464, #14468, #14496, #14879, #15083, #15092, #15136, #15283, #15319, #15407, #15417, #15513, #15588, #15797 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15415, #15814 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #15135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14158 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #14160, #14161, #14328, #15247, #15697, #15698 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14165 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14254, #14632, #14701, #14702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14168, #14562, #14646, #14674, #14681, #14682 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14171 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #14169, #14170, #14174, #14175, #14657, #14659, #14660, #14661, #14662, #14713, #15607 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14173 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14245, #15245 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14677 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14179, #14243, #14247, #14542, #14545, #14614 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14182, #14269, #14397, #14698, #14699, #14725, #14726, #15757, #15781, #15915 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14183, #14190, #14271, #14408, #14409, #14411, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15253, #15270, #15309, #15334, #15348, #15428, #15438, #15505, #15518, #15562, #15576, #15663, #15669, #15772, #15782, #15787, #15853 | condizione ridondante × 20; sbilanciata × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14184, #14241, #14244, #14392, #14611, #14684, #15212, #15265, #15785 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14685 `Ca <- (Al<=0.8, ID<=4, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14185, #14693 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14189 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=1]` | #14231, #14259, #15606 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14191, #14203, #14281, #14369, #14554, #14647, #15180, #15229, #15552, #15574, #15613, #15616, #15687, #15738 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #14192 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #14219, #14518, #14703, #15235, #15236, #15554, #15556, #15690, #15735 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #14193, #15429, #15715 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #15342 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14197, #15341 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #14587 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14201, #14535, #15435, #15437, #15500, #15564, #15565, #15599 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14553, #14555, #14654, #14672, #15545, #15548, #15551, #15604, #15614, #15739 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #14204, #14992, #14993, #15030, #15168, #15171, #15322, #15422, #15423, #15849 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14210 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14208, #14211, #14213, #14214, #14216, #15329 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14255 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14212, #14563, #14633 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14585 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14218, #14224, #14287, #14292, #14300, #14498, #14624, #14627, #14639, #14641, #15693 | sbilanciata × 11 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14222, #15176 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14223, #14238, #14606, #15188, #15189, #15257, #15558 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14607 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14225, #14230, #14239, #14552 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15197 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14226, #14250, #14289, #14514, #14583, #14598, #14622, #15192 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14232, #14235, #14589, #14597, #14602, #15205, #15258, #15261 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15259 `Ca <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #14228, #14505, #15233 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15301 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #14229 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233, #15223 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14234 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.7) [RHS<=1]` | #14599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14240 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14242, #14249, #14608, #14612 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14616 `Ca <- (Al<=0.6, ID<=11, K<=1.2, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14248, #14586 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15430 `Ca <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0, Na<=0.2) [RHS<=1]` | #14251, #14520, #15499, #15679 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14648 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14253, #14564, #14566, #14567, #14631 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #14256 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14257, #14374, #14380 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15225 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14258, #14600, #15206, #15263 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262, #14490, #14739, #14888, #14890, #15463 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14263 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14264 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #14266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15291 `Ca <- (Al<=0, K<=0, Si<=1, Type<=0) [RHS<=1]` | #14265, #14357, #14470, #14481, #14489, #14491 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15298 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #14267, #14365 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #14531, #15343, #15434 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14277, #14299, #14507, #14511, #14516, #15163, #15330, #15748 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14278, #15749 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14280 `Ca <- (ID<=6, K<=0.7, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14279, #14509, #15325, #15750 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14285 `Ca <- (ID<=12, K<=0.4, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14283, #14519, #15719, #15720 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14620 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14284, #14510 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14286 `Ca <- (ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14559, #15674 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14619 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14291, #14570, #15328 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14293, #14304, #14305 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14294 `Ca <- (ID<=7, K<=1.1, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14296, #14298, #14572, #14576, #14591, #14618, #14638, #15183, #15326 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14297 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14301 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15559 `Ca <- (Al<=0.5, ID<=5, K<=1.2, Mg<=0, Na<=0.2) [RHS<=1]` | #14302, #14623, #14636 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14503 `Ca <- (Ba<=1, ID<=12, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #14314, #15677 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15158 `Ca <- (Al<=1, K<=0, Mg<=1.2, Si<=0) [RHS<=1]` | #14333, #15892 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14334 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14358, #14895, #14919, #14980, #14985, #15367, #15372, #15382, #15475, #15635 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15160 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #14336, #14341, #14350, #14355, #14359, #14746, #14748, #14765, #14767, #14773, #14797, #14827, #14833, #14846, #14863, #14872, #15161, #15364, #15466, #15533, #15589, #15592, #15709, #15831, #15859, #15876, #15893, #15901 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #14476 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #14339, #14412, #14735, #14743, #14893, #15465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #15462 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14343, #14344, #14346, #14363, #15471, #15472, #15473, #15800 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15354 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #14345, #14361, #14776, #14786, #15062, #15487, #15488, #15527, #15866 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14349 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #15794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14351, #14799, #14805 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14794 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14352, #14443 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14763, #14906, #15038 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14442, #14907, #15040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14356 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=0.5, Si<=1.2) [RHS<=1]` | #15379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14772, #15117, #15389, #15541, #15656, #15895 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15444 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1]` | #14368, #14385, #14551, #14642, #14656, #14829, #15216, #15503, #15504, #15661, #15762, #15763, #15768, #15769, #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14480, #15227 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14376, #14528, #15302, #15425, #15427, #15517, #15544, #15553, #15765 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14377 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #14407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15315 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14391 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #14393, #15279 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14394 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.5, Si<=0.7) [RHS<=1]` | #14556, #14655, #15603, #15713 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #14398, #15758 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #14410, #15244, #15521, #15742, #15747, #15751, #15788 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15384 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #14414, #15618 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14415, #14974 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14924, #14958 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14441, #14970 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14418, #14912, #14942 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15479 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #14419, #14932 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14425, #14945, #14968 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14426, #14901, #15464, #15491 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14427, #14429, #14956, #14962 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15702 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1]` | #14436, #14440, #15700 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14439, #15380, #15705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14736, #14750, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15152, #15861 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #14445, #14446, #14782, #14982, #14986, #15066, #15490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15376 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.8) [RHS<=1]` | #14447, #14910, #14967, #14988, #14990, #15373, #15481, #15486 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14448, #14802, #14803, #14807, #14812, #14814, #14831, #14877, #15014, #15017, #15089, #15097, #15370, #15805, #15828, #15844 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14451, #14453, #15057, #15059, #15086, #15087, #15538, #15633, #15648, #15649, #15875, #15886 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #14999, #15024, #15069, #15094, #15621 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15789 `Ca <- (Ba<=1, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14455, #15007, #15010 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15147 `Ca <- (Al<=0.1, Na<=0, Si<=0.3, Type<=2) [RHS<=1]` | #14456, #14457, #14474, #14819, #14880, #15015, #15016, #15018, #15021, #15090, #15098, #15394, #15410, #15448, #15458, #15459, #15572, #15650, #15808 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15144 `Ca <- (Al<=0.3, Na<=0, Si<=0.2, Type<=2) [RHS<=1]` | #14461, #14465, #14466, #14493, #14820, #14963, #15085, #15096, #15287, #15317, #15406, #15412, #15449, #15580, #15652, #15818 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14462 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0, Si<=0.6) [RHS<=1]` | #14734, #14943 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14471, #14742, #14784, #14822, #15497, #15813, #15838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15803 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14477, #14769, #14955, #14964 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14478 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #14482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14483 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.1, Type<=2) [RHS<=1]` | #14737, #14745, #14828, #15320 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15138 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #14494, #15140, #15446 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14651 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #14497, #14595, #14683, #14704, #15608, #15682 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14502 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14506, #14590, #15194 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14513 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15779 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #14540, #14680, #15506, #15780 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14719, #14720, #15509, #15512 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15775 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #14546 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14547 `Ca <- (ID<=7, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15213, #15267 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15179 `Ca <- (ID<=7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14548, #15203 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15175 `Ca <- (ID<=3, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14558, #14637, #15230 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14561, #14580 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14565, #15454, #15543, #15555, #15617 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #15718, #15730, #15734 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15732 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14617 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #14574, #15729, #15733, #15740 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15692 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14575, #14621, #15689, #15725, #15726, #15728 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14582 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14615, #15714, #15741 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14588 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15204 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14593, #15177 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14609 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14613, #15511 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14628, #14635 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #14629, #15676, #15684 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15248 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #14664, #15202, #15215 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14691, #15686 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14694 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.2, Si<=0.3) [RHS<=1]` | #15214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15172 `Ca <- (ID<=7, K<=0, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=1]` | #14711, #14712, #15231, #15549, #15575, #15675 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14714 `Ca <- (Al<=0.1, ID<=12, K<=1.2, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #14715, #14721, #15507, #15508, #15605, #15610 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14717 `Ca <- (Al<=1, ID<=11, K<=0.5, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #15907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15908 `Ca <- (Ba<=2, ID<=12, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #14718, #15609, #15914 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #14727, #14821, #15084, #15145, #15383, #15801, #15802, #15835 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14733 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14971, #15790 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887, #14889, #14894 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14781, #14976, #15031, #15065 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14747, #14841, #15362, #15375, #15467, #15842, #15843, #15863 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14751, #14874 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14764, #14770, #14771, #14790, #14798, #14832, #14834, #14914, #15075, #15118, #15119, #15381, #15387, #15388, #15402, #15644, #15657, #15896 | condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #14783 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14780, #15064, #15067 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14755, #14756, #14811, #14928, #14987, #15039 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14844, #14904, #15894 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14761, #14908, #14927, #15891, #15900, #15905 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14766, #14774, #14775, #14777, #14791, #14839, #15033, #15060, #15061, #15821 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15063, #15386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15131 `Ca <- (K<=0.4, Mg<=1, Si<=0, Type<=0) [RHS<=1]` | #14785, #14837, #14861, #14862, #14865, #14869, #14871, #15009, #15156, #15708, #15710, #15832, #15833, #15834, #15874, #15888, #15898 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14842 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14792, #15399 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14929 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14946, #15404 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #14823, #15405, #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14813, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15115, #15414, #15418, #15654 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14840, #14843, #14845, #15116, #15421, #15655 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14868 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #14851, #14866, #14885 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15530 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #14852, #14857, #15043, #15047, #15051, #15531, #15625, #15628, #15871, #15878 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14854 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14855 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #14860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14867 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #14884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14873 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14886 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=0.1, Na<=1.2, Si<=0.2) [RHS<=1]` | #14892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14896, #14939, #14975, #15366 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14897 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14935, #15476, #15477 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15393 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #14898, #14921 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #14902, #14903, #15484 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14905 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14923, #14934, #14936, #14944, #14951, #14961 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15636 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #14913, #14920, #15468, #15470 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14916 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=1.2, Na<=0, Si<=1.2) [RHS<=1]` | #15704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14918, #15474, #15482 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14937, #15639 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14954 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14957 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0, Na<=1.2, Si<=0.4) [RHS<=1]` | #14978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966, #15699, #15701 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15419 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #14979, #15653 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15409, #15483 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #14989, #15532, #15811 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14994 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15166, #15167, #15321, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14995 `Ca <- (K<=0, Mg<=1.1, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14998, #15006, #15027, #15122, #15881, #15882 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #14996, #15005, #15102, #15106, #15110, #15120 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15000 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15076, #15081, #15641 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15001 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15034 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15002, #15080, #15100, #15101, #15105, #15121 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15023 `Ca <- (K<=0.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15013, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #15008, #15130 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15128, #15873, #15897, #15899 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15077, #15095, #15104, #15111, #15810 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15182 `Ca <- (ID<=2, K<=0.3, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=1]` | #15028, #15199 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15035 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15036, #15052, #15068, #15078, #15091, #15647 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #15646 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15037, #15058, #15082, #15634 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15889 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15048, #15049, #15073, #15536, #15537, #15540, #15623, #15626, #15629, #15870, #15880, #15883, #15884, #15890 | condizione ridondante × 9; sbilanciata × 8 |
| RHS=Ca, soglia 1 | #15877 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #15042, #15046, #15534, #15535, #15624, #15627, #15879 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15869 `Ca <- (Al<=0.1, K<=1.2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15050, #15529, #15885 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15055 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #15054, #15056, #15631 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15528 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #15124, #15867 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15570, #15579, #15902, #15904 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15134, #15585, #15586, #15587 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #15862 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15217, #15218 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #15685 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15210 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15224 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #15211, #15243, #15266 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15220, #15432 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15327 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #15736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15433, #15436, #15501, #15577 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15385 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.7, Si<=0.7) [RHS<=1]` | #15469, #15478, #15645 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15836 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #15392, #15620 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #15510, #15752 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15523, #15858, #15872, #15903 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15583 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15611 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15799 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #15703, #15798 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15717 `Ca <- (Al<=1.2, Ba<=0, ID<=12, K<=0.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #15731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15723 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #15721, #15722, #15724 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15754 `Ca <- (Ba<=0, ID<=1, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #15755, #15910, #15911, #15912, #15913 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15756 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15909 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15920 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4, Si<=0.7) [RHS<=0]` | #15976, #16051, #16161, #16231, #16351 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #15978, #15986, #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15930 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #16139, #16140, #16172, #16187, #16407, #16413, #16454 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16127 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #15947, #15961, #15962, #15963, #15971, #15975, #15989, #16005, #16006, #16009, #16046, #16047, #16056, #16128, #16129, #16134, #16146, #16178, #16180, #16206, #16230, #16481, #16488 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15985, #16029, #16030, #16090, #16098, #16189, #16192, #16458 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #15998 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #15956, #16092 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15957 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #15979, #16148, #16228, #16330 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15967 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16168, #16207, #16441, #16468 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #15980 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15996 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #15997, #16027, #16035, #16036, #16039, #16041, #16042, #16048, #16049, #16052, #16058, #16080, #16081, #16082, #16083, #16116, #16117, #16119, #16120, #16138, #16143, #16151, #16164, #16173, #16177, #16199, #16215, #16217, #16222, #16226, #16235, #16280, #16287, #16289, #16320, #16335, #16339, #16362, #16382, #16389, #16405, #16421, #16435, #16443, #16445, #16492 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #16000 `Ca <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16225 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16002, #16170, #16171, #16188, #16190, #16191, #16209, #16359 | condizione ridondante × 8 |
| RHS=Ca, soglia 0 | #16013 `Ca <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #16110, #16111, #16113, #16348, #16356, #16361, #16363, #16369, #16371, #16428, #16453, #16465, #16467 | condizione ridondante × 13 |
| RHS=Ca, soglia 0 | #16023 `Ca <- (Al<=0.4, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #16064, #16073 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16286 `Ca <- (ID<=1, K<=0, Na<=0.7, Si<=0.3) [RHS<=0]` | #16043, #16079, #16084, #16085, #16086, #16094, #16100, #16102, #16103, #16105, #16137, #16141, #16145, #16156, #16167, #16175, #16185, #16208, #16216, #16218, #16224, #16229, #16236, #16288, #16290, #16326, #16336, #16346, #16367, #16386, #16404, #16411, #16431, #16439, #16444, #16448, #16493 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #16050 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16062, #16121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16060 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16154, #16160, #16227 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16246, #16402, #16450 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #16337 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16133 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #16426 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16136 `Ca <- (Al<=0.1, K<=1.2, Mg<=0, Na<=0, Type<=0) [RHS<=0]` | #16258, #16260, #16272, #16276, #16277, #16307, #16315, #16370 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16149, #16150, #16155, #16237, #16279, #16338, #16494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16153, #16239, #16331, #16332, #16349 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16163 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #16352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16249 `Ca <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Na<=0.2, Si<=0.5) [RHS<=0]` | #16250, #16251, #16334, #16343, #16345, #16357, #16365, #16366, #16376, #16377, #16378, #16380, #16384 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #16329 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #16341, #16358, #16394 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16333 `Ca <- (Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #16344, #16379 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16350, #16364, #16414, #16429 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16360 `Ca <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16395 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #16480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16501 `Ba <- (RI<=1.2) [RHS<=3]` | #16496, #16498, #16499, #16500, #16502, #16504 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16546 `Ba <- (Al<=0.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16506, #16532 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16507, #16545, #16619, #16670, #16743, #16779, #16815 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508, #16528 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16509, #16657 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16520, #16521, #16523, #16593, #16636, #16644, #16645, #16684, #16719, #16746, #16764, #16767, #16769, #16792, #16798, #16810, #16830 | condizione ridondante × 13; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16678 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #16519, #16598, #16659, #16662, #16720, #16756, #16790, #16791, #16809, #16851 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16571 `Ba <- (K<=1.2, Na<=0.2, Type<=3) [RHS<=2]` | #16522, #16573, #16717, #16738, #16747 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16643 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16826 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #16529, #16533, #16774, #16793, #16829 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16808 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.2, Na<=0.5) [RHS<=2]` | #16535, #16646, #16754 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16633, #16635, #16637, #16705, #16706, #16712, #16752, #16753, #16755, #16781, #16784, #16786, #16787 | condizione ridondante × 14 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16550, #16575, #16627, #16642, #16647, #16710, #16749, #16782, #16807, #16811 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16539 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16543, #16544, #16616, #16618, #16715, #16751, #16840 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16697 `Ba <- (Al<=0.4, K<=1.2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16548, #16588, #16628 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16549, #16557, #16577, #16582, #16606, #16620, #16721, #16724, #16777 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16576, #16607, #16655, #16750, #16785 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709, #16813 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16563 `Ba <- (Al<=0.6, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16623 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16654 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #16555, #16621, #16722 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16698 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16660, #16661, #16699, #16702, #16772, #16776 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16728 `Ba <- (K<=1.2, Si<=0.2, Type<=1) [RHS<=2]` | #16569, #16600, #16631, #16700 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16572, #16580, #16675 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16796, #16847 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16578, #16708, #16732 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16605, #16672, #16714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16689 `Ba <- (Al<=0.2, K<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #16581, #16632, #16658, #16685, #16762, #16763, #16778, #16805, #16825, #16831 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630, #16701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16695 `Ba <- (Al<=0.2, K<=1.2, Na<=0.8, Si<=0.6) [RHS<=2]` | #16589, #16693, #16696, #16823 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16651 `Ba <- (Al<=1, K<=0.7, Si<=1.2, Type<=1) [RHS<=2]` | #16594 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16837 `Ba <- (ID<=12, Na<=1.2, Si<=1.2) [RHS<=2]` | #16597, #16663, #16681, #16741 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16599 `Ba <- (Al<=0, Mg<=1.2, Type<=1) [RHS<=2]` | #16638, #16679 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16731 `Ba <- (K<=0.4, Si<=1.2, Type<=1) [RHS<=2]` | #16601 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16608, #16656, #16788, #16819, #16852 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16730, #16820, #16839 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16640 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.2, Si<=0.3) [RHS<=2]` | #16806, #16824 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16669, #16834 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16733 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16745, #16783, #16821 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16853 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #16854, #17335, #17424, #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16860, #16939, #17045, #17328, #17464 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916, #17077 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #16951, #17053, #17065, #17235, #17240, #17305, #17543 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #16959, #17058, #17245, #17247, #17546 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16968, #17060, #17073, #17250, #17281, #17341, #17395 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17239 `Ba <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16866, #17071, #17242 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16869, #17514 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16868 `Ba <- (Al<=0.7, ID<=12, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #17480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17091, #17109, #17141, #17153, #17154, #17155, #17313, #17333, #17334, #17386, #17422, #17510, #17565 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17423, #17569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #16894, #17206 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16880 `Ba <- (Ca<=2, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #16956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17284, #17338, #17396 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16940, #16974, #17265, #17330, #17412, #17416, #17417 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16886, #16887, #16907, #16972, #17024, #17027, #17029, #17030, #17032, #17034, #17037, #17039, #17043, #17117, #17118, #17119, #17120, #17121, #17122, #17123, #17125, #17126, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17160, #17161, #17162, #17163, #17164, #17165, #17166, #17167, #17168, #17169, #17170, #17173, #17176, #17178, #17179, #17180, #17181, #17182, #17194, #17195, #17196, #17198, #17199, #17266, #17267, #17268, #17278, #17300, #17325, #17345, #17358, #17359, #17360, #17361, #17362, #17363, #17364, #17365, #17366, #17367, #17368, #17369, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17445, #17446, #17447, #17448, #17452, #17457, #17465, #17466, #17467, #17472, #17497, #17516, #17520 | condizione ridondante × 92; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17324 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #16885, #16927, #17038, #17041, #17042, #17301, #17302, #17420, #17421, #17444, #17449, #17450, #17458, #17459, #17560 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17273, #17549 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #16891, #16892, #17078, #17202, #17355, #17356, #17415, #17436, #17498, #17518 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17499, #17500, #17502 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16900, #16987, #16994, #17275, #17389, #17536, #17537 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16901, #16991, #17067, #17193, #17254, #17485 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16902, #17191, #17192, #17488, #17535, #17541 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #17552 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16905 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17110, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #16944, #16973, #17004, #17213, #17317, #17462, #17589 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #17010 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #17112, #17209, #17357 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #17082, #17090, #17218, #17331, #17583, #17591 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17113 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.2) [RHS<=1]` | #16914, #17490 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17044, #17314, #17320 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #17271, #17471 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17311 `Ba <- (Al<=1.2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #16921, #16922, #16942, #16945, #17003, #17008, #17197, #17269, #17321, #17481, #17553, #17554 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17315 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16924, #16941, #16943, #17135, #17136, #17140, #17185, #17270, #17381, #17468, #17469 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17312 `Ba <- (Al<=1.2, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #16925, #17001, #17002, #17009 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17340 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17283, #17384, #17392, #17394 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17538 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.2) [RHS<=1]` | #16930, #17255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16976, #16978, #16979, #16980, #16982, #16984, #16985, #16986, #16993, #17189, #17388, #17489, #17539, #17542 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16935 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #16981 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #17187, #17211, #17282, #17342, #17530, #17532 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #16937 `Ba <- (Ca<=2, K<=1.2, Mg<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16975, #17079, #17080, #17084, #17098, #17100, #17102, #17114, #17581, #17582, #17584, #17586, #17588 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #16950, #17231, #17253, #17521, #17575 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17237, #17544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17382 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #16953, #17068, #17224, #17226, #17233 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #17052, #17069, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16955, #16964, #17251, #17550 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #17246, #17339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16963, #16965, #17252, #17298, #17484 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16967, #17059, #17072, #17230, #17285, #17455 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16988 `Ba <- (Ca<=3, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #17526, #17548 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17578 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #16990, #17228, #17425 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16992, #17040, #17056, #17057, #17074, #17075, #17076, #17259, #17261, #17451, #17477, #17579 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16995, #17479 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249, #17525 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #16998, #17063 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16999, #17149, #17219, #17527, #17528, #17533, #17551 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17006 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #17011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17018 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #17183, #17184 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17145 `Ba <- (Al<=0.4, K<=0.3, Mg<=1.2, Si<=0.1) [RHS<=1]` | #17021, #17215, #17318 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17147, #17441, #17508, #17564 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #17562 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #17025, #17033, #17116, #17174, #17201, #17474 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17028 `Ba <- (Al<=0.2, Ca<=0, Na<=1.2, Si<=0.9) [RHS<=1]` | #17031, #17124, #17175, #17177, #17374, #17376 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17035 `Ba <- (Al<=0.6, Ca<=0, Na<=1, Si<=0.2) [RHS<=1]` | #17171, #17370, #17439, #17470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17050 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17049 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17051, #17493 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17150, #17152, #17306, #17351 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062, #17264, #17513 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17064 `Ba <- (Ca<=2, ID<=2, Na<=0.8, Si<=1.2) [RHS<=1]` | #17511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17087 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #17085, #17101, #17580, #17587 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17111, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17096 `Ba <- (Ca<=0, ID<=5, Si<=1.2) [RHS<=1]` | #17260, #17327 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17534 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17186 `Ba <- (Ca<=2, ID<=12, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17390, #17393 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17496, #17517 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17214 `Ba <- (Al<=0, K<=0.3, Si<=0.5, Type<=4) [RHS<=1]` | #17309, #17319, #17440 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17222 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17522 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17256, #17524 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17577 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #17280, #17299, #17428, #17576 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17286, #17391, #17547 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17418 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17475 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #17410, #17429 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17556 `Ba <- (Al<=0, Ca<=0, Type<=3) [RHS<=1]` | #17437, #17438 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17637, #17638, #17659, #17660, #17661, #17662, #17673, #17674, #17675, #17676, #17677, #17698, #17699, #17701, #17737, #17738, #17739, #17740, #17790, #17791, #17792, #17793, #17794, #17799, #17800, #17801, #17811, #17812, #17813, #17814, #17815, #17845, #17846, #17847, #17848, #17851, #17878, #17880, #17884, #17885 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17596, #17597, #17612, #17690, #17693, #17696, #17788, #17797, #17805, #17810, #17883 | condizione ridondante × 11 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17598, #17667, #17672, #17689, #17692, #17695, #17732, #17734, #17787 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #17856 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #17599, #17670, #17730, #17731 | sbilanciata × 4 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17621, #17715, #17729, #17762, #17766, #17779, #17837, #17840 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #17635 `Ba <- (Al<=0.1, ID<=10, K<=0, Na<=1) [RHS<=0]` | #17610, #17639, #17658, #17664, #17669, #17682, #17683, #17809, #17843, #17890 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17746 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.8) [RHS<=0]` | #17611, #17650, #17747, #17759 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17687, #17688, #17707, #17781, #17783, #17833, #17834, #17841, #17852, #17853, #17854 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714, #17757, #17774 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17706 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #17631 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17634, #17697 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17666, #17668, #17694, #17733, #17735, #17786, #17855 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17806 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #17671 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17808 `Ba <- (Al<=0.1, ID<=12, K<=0, Si<=0.2) [RHS<=0]` | #17679, #17702 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17684 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #17685, #17713, #17719, #17756, #17886 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17703 `Ba <- (Al<=0, Ca<=1, ID<=3) [RHS<=0]` | #17850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17832 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #17709, #17823 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17710 `Ba <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8, Si<=0.2) [RHS<=0]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17776 `Ba <- (Al<=0, K<=0.3, Mg<=1.2, Si<=0.5) [RHS<=0]` | #17755, #17775 | condizione ridondante × 2 |
| RHS=Fe, soglia 1 | #17900 `Fe <- (Type<=12) [RHS<=1]` | #17892, #17893, #17894, #17895, #17896, #17897, #17898 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #17902 `Fe <- (Al<=0.2, ID<=12, Na<=1.2) [RHS<=0]` | #17982, #17991, #18015, #18016, #18139, #18141 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #18017, #18062, #18119, #18121 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018, #18079 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18164 `Fe <- (Ca<=2, ID<=5, Na<=0.3) [RHS<=0]` | #17905, #18102, #18168 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18165 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #17906, #18028 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18043 `Fe <- (Al<=0.3, K<=0.2, Si<=0.4) [RHS<=0]` | #17914, #17940, #17945 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18090, #18113 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17967, #17980, #18004, #18032, #18036, #18082, #18099 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #17930, #17942, #17947, #18131 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18019 `Fe <- (Al<=0.2, K<=0.7, Type<=1) [RHS<=0]` | #17921, #17925, #18005, #18020, #18021 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17922, #17949, #17960, #17995, #18014, #18103, #18112, #18122, #18123, #18126, #18128, #18172 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17946 `Fe <- (Al<=0.4, Mg<=1.2, Si<=0.2) [RHS<=0]` | #17928, #17941 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #17931, #18081 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18151 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #17932, #17933, #17937, #17965, #17977 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17986 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18174 `Fe <- (Al<=0, Type<=2) [RHS<=0]` | #17936 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17943, #17974, #18041, #18054, #18104 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17944 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #17962, #18107 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #17988, #18056, #18059, #18069, #18138 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17950, #18047, #18084, #18085, #18093, #18095 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #17968, #17970, #18045, #18057, #18086, #18127, #18173 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17954, #17976, #18133, #18134 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17955 `Fe <- (Ca<=0, K<=0.7, Si<=0.3, Type<=3) [RHS<=0]` | #17963, #17985, #18006, #18105, #18111, #18116 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18051 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #17956, #17957, #17971, #18024, #18025, #18049, #18050, #18124, #18143, #18144 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18023 `Fe <- (Al<=0.5, ID<=12, Na<=1.2, Si<=0.4) [RHS<=0]` | #17961, #18046, #18142 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18008 `Fe <- (Al<=0, ID<=12) [RHS<=0]` | #17964, #18001, #18110, #18150, #18154 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #17969, #18026, #18077, #18145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #18022, #18147 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18130 `Fe <- (Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=0]` | #17987, #18003, #18031, #18115, #18148, #18149 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #18013 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17989, #18097, #18108 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18012 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #18070 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18120 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #18027, #18030, #18091, #18101, #18118, #18163 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18100 `Fe <- (Al<=0.2, Ca<=0, ID<=12) [RHS<=0]` | #18029 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18135 `Fe <- (K<=0, Mg<=1.2, Si<=1.2) [RHS<=0]` | #18042, #18067, #18129 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18044 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #18052 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #18136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18075 `Fe <- (Al<=0.5, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18158 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #18167 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18182 `Type <- (RI<=1.2) [RHS<=6]` | #18177, #18179, #18181, #18183, #18184 | sbilanciata × 5 |
| RHS=Type, soglia 6 | #18178 `Type <- (Na<=1.2) [RHS<=6]` | #18180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18195, #18197, #18200 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18306, #18350, #18419 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18314 `Type <- (Al<=1.2, ID<=3, Na<=0.8) [RHS<=1]` | #18308, #18327, #18332, #18335, #18346, #18352, #18357, #18434, #18454 | sbilanciata × 9 |
| RHS=Type, soglia 1 | #18309 `Type <- (Al<=1, ID<=3, Na<=1.2) [RHS<=1]` | #18409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18329 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #18310, #18336, #18344, #18431, #18455 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #18311 `Type <- (Al<=1.2, ID<=8, Na<=0.3) [RHS<=1]` | #18330, #18345, #18432, #18446 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18313, #18328, #18343, #18404, #18421, #18425, #18430 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18373, #18417, #18440 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18376, #18441 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18319 `Type <- (Al<=0.1, ID<=6, Na<=1.2) [RHS<=1]` | #18321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18324 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18395, #18398, #18416 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18361, #18371, #18443, #18444 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18355, #18375, #18377, #18378, #18388, #18390, #18391, #18393, #18396 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394, #18437 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18364, #18385, #18406, #18420 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18429 `Type <- (Al<=0.5, Ca<=2, ID<=9, Si<=0.4) [RHS<=1]` | #18349, #18445 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381, #18403, #18427 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18448 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #18359, #18438 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18360 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424, #18456 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18383 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #18384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18412 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #18389 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18392, #18442 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18399, #18401, #18402 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18410 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #18426, #18439, #18449, #18450 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18413 `Type <- (Al<=0.5, ID<=12, Si<=0) [RHS<=1]` | #18453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18496, #18610, #18626, #18629, #18656, #18694, #18712, #18738 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18611, #18628, #18739 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18630, #18714, #18740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18631, #18715, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18639, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18470, #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18599 `Type <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18475, #18483, #18500, #18650, #18659, #18736 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18477, #18501, #18502, #18508, #18582, #18594, #18595, #18729, #18733 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18600 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18497, #18499, #18531, #18532, #18534, #18536, #18554, #18555, #18556, #18557, #18564, #18566, #18569, #18580, #18581, #18618, #18619, #18621, #18635, #18647, #18657, #18688, #18701, #18710, #18724, #18726, #18727, #18728, #18731 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18519 `Type <- (Al<=0.2, ID<=8, K<=0.4, Na<=0) [RHS<=0]` | #18590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18579, #18634, #18704, #18723 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18596 `Type <- (Al<=0.3, ID<=5, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18672 `Type <- (Al<=0.3, ID<=8, Mg<=0.2, Si<=0) [RHS<=0]` | #18700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 1064 |
| 16500 | `Ba <- (K<=1.2) [RHS<=3]` | 1384 |

Copertura: Cov(A→B) = 97.97%, Cov(B→A) = 76.61%; il minimo è 76.61%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 8526 regole riduce il termine quadratico di circa **4.8 volte** ((18747/8526)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4699 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_1/soglia_12/rfd_potate_glass_64_1_soglia_12.csv`
