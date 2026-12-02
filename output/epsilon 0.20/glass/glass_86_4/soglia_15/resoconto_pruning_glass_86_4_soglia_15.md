# Potatura semantica delle RFD — glass_86_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_86_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 12476 |
| RFD rimosse | 14969 |
| Riduzione | 54.5% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 12476 |
| Cluster con più di una RFD | 3625 |
| Cluster da una sola RFD | 8851 |
| RFD con donor set vuoto (non fuse) | 7060 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.84x |

## Lettura del risultato

La riduzione è 54.5% (14969 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3625 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 8 regole; rappresentante scelta: #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 24717 | `Ba <- (Ca<=2, K<=1.3, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | 5 | 702 | 0.3632 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 24775 | `Ba <- (K<=1.2, Na<=0.6, Si<=1.4, Type<=4) [RHS<=2]` | 4 | 776 | 0.3936 | 0.0692 | sbilanciata (somma distanze 0.3936 contro 0.3629) |
| 24865 | `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | 4 | 751 | 0.3629 | 0.0000 | **rappresentante** |

La regola #24717 ha 5 attributi LHS contro 4 di #24865, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 21 regole; rappresentante scelta: #14795 `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14440 | `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | 4 | 6 | 1.4000 | 0.0000 | sbilanciata (somma distanze 1.4000 contro 0.4000) |
| 14793 | `K <- (Ba<=0, Na<=0.8, Si<=0, Type<=3) [RHS<=0.6]` | 4 | 4 | 3.8000 | 0.2000 | sbilanciata (somma distanze 3.8000 contro 0.4000) |
| 14795 | `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]` | 4 | 5 | 0.4000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #14795 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #14793 (3.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #18 `Na <- (Al<=0.6, Ca<=0, K<=0.5, Mg<=0, Type<=1) [RHS<=1.5]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #208 `Na <- (Al<=0.9, Ca<=0, Mg<=0.4, Si<=0.2) [RHS<=1.5]` | #19, #37, #56, #57, #58, #59, #60, #64, #65, #66, #67, #69, #70, #72, #75, #84, #86, #90, #97, #106, #107, #109, #118, #119, #123, #124, #126, #127, #130, #187, #190, #210, #232, #302, #303, #304, #305, #307, #309, #360, #365, #366, #367, #368 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #20, #29, #240, #311 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #361 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Type<=1) [RHS<=1.5]` | #21, #27, #35, #188, #189, #191, #192 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #23, #32, #33, #34, #38, #239, #321, #369, #379, #380, #381 | condizione ridondante × 9; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #24, #25, #26, #36, #364 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #28, #89, #147, #196, #197, #213, #308, #376, #382 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #39, #40, #41, #42, #44, #136, #137, #138, #140, #201 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #43 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #46, #178, #258, #259 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #51, #141, #276 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #53, #105, #352 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #71, #114, #115 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #100 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1.5]` | #102, #265, #267 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #101, #242, #243, #291 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #373 `Na <- (ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.5]` | #104 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #131, #358, #370 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #134, #135 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #139 `Na <- (Al<=0.8, Ca<=1, ID<=4, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.5]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #159 `Na <- (Al<=0.3, Ca<=2, ID<=10, Mg<=1.3, Si<=0.6) [RHS<=1.5]` | #162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #160, #161 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #177, #204, #245, #247, #249, #250 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #165 `Na <- (Al<=0.7, Ca<=2, ID<=13, Mg<=0.3, Si<=0.6) [RHS<=1.5]` | #167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #166 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #173, #273, #286 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #254 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #221 `Na <- (ID<=3, K<=0, Si<=0.3) [RHS<=1.5]` | #211, #222, #223, #300, #355 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #214, #241, #356 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #274, #284 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #264 `Na <- (Al<=0.9, Ca<=1, ID<=13, K<=0.7, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #278 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.5, Mg<=0.7, Si<=0.7) [RHS<=1.5]` | #269, #277 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #427, #432, #674 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #653 `Na <- (Al<=0, Ca<=1, ID<=11, Mg<=1.5) [RHS<=1.4]` | #393, #418, #425 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #656 `Na <- (Al<=0, Ca<=4, ID<=4, Mg<=1.5) [RHS<=1.4]` | #396, #422 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #661 `Na <- (Al<=0.1, Ca<=2, ID<=13, K<=0) [RHS<=1.4]` | #397, #429, #610 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #431 `Na <- (Al<=0.4, Ca<=0, Mg<=0, Type<=1) [RHS<=1.4]` | #404, #669 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #409 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.4]` | #407, #410, #414 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #440, #486 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #468, #570, #598, #599, #600, #601, #665, #666, #686, #694 | condizione ridondante × 10 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #437, #470, #490, #544 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #439, #442 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #443 `Na <- (Ca<=1, Fe<=0, ID<=15, K<=0, Mg<=1.5) [RHS<=1.4]` | #445, #463 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #460 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #444, #455, #555 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #446, #448 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #454 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=0.3, Si<=0.2) [RHS<=1.4]` | #461, #542, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #549, #556, #627, #629, #630, #657 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #477 `Na <- (Al<=0.7, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #487, #488 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #547 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #479, #540, #568, #618, #680 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #481, #494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #485, #545, #569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #511 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #515, #517, #533, #536, #539, #576, #579, #582 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #512, #575, #696 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #514, #577, #604, #690 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #519, #581, #585, #675 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #631 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #718 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.3, Si<=0.7, Type<=0) [RHS<=1.3]` | #720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #800 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #719, #783 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #721 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #723 `Na <- (Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #726, #770 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #955, #1008, #1026, #1027, #1032, #1033 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747, #748 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836, #845 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #779, #825, #827, #869 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #839, #870 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #786 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #793, #794, #803, #804, #807, #816, #876, #877, #878, #886, #887, #890, #893, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #790, #883, #902, #925, #1015 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #812 `Na <- (Al<=0.4, Ca<=1, K<=0.3, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.3]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #815, #817 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #826, #946 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #835 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.3]` | #939, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #882 `Na <- (Al<=0.4, Ca<=1, K<=0, Mg<=1.3, Si<=0.7) [RHS<=1.3]` | #957, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #889, #901, #971, #1029 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #992, #1020 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917, #966 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #929 `Na <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.3]` | #935, #1013, #1030 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #974, #975, #989 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1299 `Na <- (Al<=0.1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1043, #1069, #1089, #1244, #1301 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1171 `Na <- (Al<=0, Ca<=4, ID<=3) [RHS<=1.2]` | #1050, #1052, #1066, #1283 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1053 `Na <- (Al<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.5) [RHS<=1.2]` | #1067 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1090, #1187, #1188, #1281, #1285, #1293, #1302, #1303, #1304 | condizione ridondante × 10 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1157, #1312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1162, #1243, #1343 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1144, #1169, #1185, #1307 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1106, #1191, #1345 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1168 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1173, #1259 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1091, #1213, #1260, #1261, #1332 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1098, #1156, #1298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1099, #1254 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1311 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #1118, #1119, #1148, #1330, #1331 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1154, #1155, #1161, #1300, #1305 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1127 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1186 `Na <- (Ca<=2, ID<=1, K<=0.1, Si<=1) [RHS<=1.2]` | #1276, #1310, #1356 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1317, #1329, #1333, #1340, #1349, #1351, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1245, #1257, #1344 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1269 `Na <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.2]` | #1335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1410, #1449, #1460, #1462, #1477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1359, #1413, #1448 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1442 `Na <- (Al<=0.5, ID<=14, K<=0.1, Si<=0.1) [RHS<=1.1]` | #1363, #1422 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1450, #1453, #1454 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1386, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 11 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1436 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1437, #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1440 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #1485, #1486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1451 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #1459, #1461, #1475 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1578, #1592, #1594, #1608 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1590, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1843 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1826, #1855, #1887, #2012 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1830, #1947, #2022, #2077, #2078, #2083, #2085, #2096 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1831, #1833, #1834, #1862, #1865, #1871, #1881, #1920, #1921, #1922, #1923, #1982, #1990, #2005, #2007, #2015, #2023, #2037, #2038, #2044, #2049, #2061, #2066, #2097, #2112, #2115 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.5 | #1832 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.5, Si<=1.1, Type<=3) [RHS<=1.5]` | #2030 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #1874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1856 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1857, #1864, #1870, #1889, #1891 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2047 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.9) [RHS<=1.5]` | #1858, #2119, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2100 `Mg <- (Al<=0.3, Ba<=0, Ca<=2, ID<=3, Si<=0.2) [RHS<=1.5]` | #1859, #1914, #1916, #2009, #2103 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2002 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2035 `Mg <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=1.5]` | #1877, #1880, #1883, #1971, #2027, #2054, #2055, #2056, #2059, #2105, #2107, #2141, #2144 | condizione ridondante × 13 |
| RHS=Mg, soglia 1.5 | #1879 `Mg <- (Al<=0.1, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1.5]` | #2075 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #2025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893, #2071 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1950, #1963, #1975, #1976, #1980, #2053, #2080, #2093 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1994 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1955, #1968, #1986, #1995, #2000, #2087 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1902 `Mg <- (Al<=0.7, Ca<=0, Na<=0.5, Si<=0.1) [RHS<=1.5]` | #1904, #1987, #1997, #2079, #2081, #2134 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1988, #1989, #2028, #2076, #2106, #2108, #2142 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1960, #1961, #1969, #1992, #2029, #2065, #2067, #2111, #2114 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2101, #2102, #2116 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1940, #2113 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1957, #2031, #2089, #2090, #2091 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1956, #1974, #1984, #2058 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1962 `Mg <- (Al<=0.1, Na<=0, Si<=1.5, Type<=1) [RHS<=1.5]` | #1996, #2140, #2143, #2145 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #2082, #2088, #2095 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1970 `Mg <- (Al<=0.1, Ca<=2, K<=0, Na<=1, Si<=0.1) [RHS<=1.5]` | #2135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2013, #2016, #2069, #2070 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2036 `Mg <- (Al<=0, Ba<=0, Ca<=1, K<=0) [RHS<=1.5]` | #2099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2063 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2148 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.4]` | #2252, #2284 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2149, #2150, #2208, #2263, #2265, #2270 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2212 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2152, #2154, #2155, #2161, #2170, #2190, #2191, #2193, #2201, #2202, #2213, #2214, #2226, #2227, #2247, #2257, #2285, #2286 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166, #2273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2280 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2178, #2261 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188, #2192 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2195 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1.4]` | #2196, #2204, #2206, #2238, #2293, #2296 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2198 `Mg <- (Al<=0, Ba<=0, Ca<=2, Na<=1.4, Si<=0.1) [RHS<=1.4]` | #2266, #2292 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2199 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2300, #2302, #2323, #2358, #2369, #2372, #2434, #2435, #2444, #2465, #2514, #2516, #2538, #2540, #2541, #2626 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2303, #2306, #2414 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2431 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=0.4) [RHS<=1.3]` | #2304, #2564, #2571, #2600 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2483 `Mg <- (Al<=0.2, Ca<=2, ID<=8, Na<=0) [RHS<=1.3]` | #2307, #2308, #2309, #2312, #2376, #2380, #2381, #2382, #2473, #2484, #2490, #2520, #2537, #2548, #2555, #2589, #2604 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2333, #2405, #2560, #2561, #2567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2325 `Mg <- (Al<=0.2, ID<=14, K<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #2329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2480, #2485, #2487, #2493, #2557 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2332, #2412, #2464, #2467, #2580 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2338, #2433 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2336, #2339, #2545 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2355 `Mg <- (Al<=0.1, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.3]` | #2337, #2359, #2421, #2452, #2475, #2523, #2544, #2629, #2630 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2406, #2458, #2459, #2472, #2519, #2566, #2603 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2367, #2370, #2392, #2403, #2410, #2419, #2437, #2461, #2477, #2565, #2592, #2598 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2354 `Mg <- (Al<=0, Ca<=1, Na<=0.4, Si<=0.5) [RHS<=1.3]` | #2438, #2445, #2462 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2366, #2420, #2422, #2463, #2478 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2357 `Mg <- (Al<=0.4, Ca<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #2457, #2470, #2518, #2554, #2556, #2602, #2605 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2361 `Mg <- (Al<=1, Ca<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2364, #2413, #2450, #2468, #2539, #2617 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2384, #2398 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2402 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2383 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2387 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2535, #2551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2408 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.5, Si<=0.4) [RHS<=1.3]` | #2575, #2576, #2582 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2415 `Mg <- (Al<=0, Ba<=1, Ca<=2, Na<=0.7, Si<=0.1) [RHS<=1.3]` | #2563 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2447 `Mg <- (Al<=0.4, Ca<=1, K<=0.4, Na<=0, Si<=0.5) [RHS<=1.3]` | #2449, #2453, #2517, #2532, #2547, #2549, #2588 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2500 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2533 `Mg <- (K<=0, Na<=0, Si<=0.4, Type<=2) [RHS<=1.3]` | #2501 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2610 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.9) [RHS<=1.3]` | #2503, #2611 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2521 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2627 `Mg <- (Al<=0, Ba<=0, Ca<=1, K<=0.4, Si<=0.4) [RHS<=1.3]` | #2562, #2573 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2612 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2655 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #2633, #2634, #2643, #2644, #2645, #2659, #2660, #2661, #2662, #2678, #2686, #2690, #2691, #2712, #2720, #2723, #2727, #2730, #2734, #2735, #2736, #2744 | condizione ridondante × 22 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2684, #2685 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2683, #2687, #2711, #2728, #2729, #2732, #2733 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #2680 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #2715, #2716, #2717, #2741 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2701, #2702, #2703, #2706, #2707, #2709, #2710, #2713 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.2 | #2697 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4) [RHS<=1.2]` | #2682 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2722 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=1.2]` | #2689, #2731 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2762 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #2748, #2751, #2752, #2753, #2754, #2783, #2784, #2786, #2789, #2795, #2818, #2820, #2822, #2823, #2831, #2832, #2833, #2835, #2847, #2857 | condizione ridondante × 20 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2812 `Mg <- (Al<=0.6, Ca<=4, ID<=2, Na<=0.2) [RHS<=1.1]` | #2775, #2815 | sbilanciata × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2880 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #2805, #2807 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2827 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.2, Na<=0.3, Si<=0.8, Type<=4) [RHS<=1.1]` | #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2989 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2888, #2891, #2966, #2972, #3063 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #3012 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #2893, #2895, #2912, #2947, #2960, #3062, #3097, #3098, #3111 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #2911 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2913, #2942, #2944, #2965, #2967, #2968, #3035 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2956 `Mg <- (Al<=0.5, Ca<=0, K<=0.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #2957, #2958, #2990, #2991, #3006, #3007, #3033, #3039, #3043, #3044 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2977 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #2981, #2993, #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3112 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #2996, #2997, #2998, #3001, #3004, #3009, #3010, #3061, #3070, #3071, #3072, #3073 | condizione ridondante × 12 |
| RHS=Mg, soglia 1 | #3069 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #3005 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3196 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3125, #3129, #3131, #3170, #3179, #3210, #3230, #3241, #3263, #3264, #3266, #3293, #3294, #3297, #3303, #3304, #3309, #3310, #3312, #3334, #3335, #3360, #3393, #3396, #3403, #3406, #3407, #3464, #3466, #3480, #3483 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3156 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3176, #3469, #3470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3161 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #3167, #3173, #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3171 `Mg <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3240, #3311 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3172 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3175, #3313 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3178 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #3183, #3329 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3221 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3223 `Mg <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3460 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3234 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3235 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3237 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3270 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=1, Si<=0.4) [RHS<=0.9]` | #3286, #3351, #3352, #3353, #3354, #3433, #3435, #3443, #3444, #3445, #3452, #3491 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3272 `Mg <- (Al<=0.4, Ca<=0, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #3274, #3275, #3276, #3280, #3282, #3283, #3347, #3356, #3357, #3398, #3436, #3438, #3439, #3440, #3448, #3450, #3498, #3500 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3328 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #3331, #3426 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3432 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3355, #3434 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3680 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3507, #3674, #3717 | sbilanciata × 3 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3679, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3525 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #3552, #3561, #3566, #3580, #3584 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #3529 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3575 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #3530, #3707 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3742 `Mg <- (Al<=0.1, ID<=1, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #3557 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3743 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.7) [RHS<=0.8]` | #3591, #3647, #3651, #3656, #3741 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3735 `Mg <- (Ba<=0, Ca<=0, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3609, #3610 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3650 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #3712, #3727, #3730, #3732 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3794, #3803 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3901, #3905 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3810 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3900 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3858, #3872, #3904 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193, #4221 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4069, #4091, #4118, #4126, #4127, #4128 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4211 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #4200, #4203 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4399 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4338, #4380, #4381, #4400 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4397 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #4386, #4387 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4392 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4416, #4417 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4791, #4821 | condizione ridondante × 13 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4627 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4626, #4695, #4711, #4716, #4740, #4753, #4756, #4798 | condizione ridondante × 13 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4599 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4628, #4799 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4615, #4667, #4713, #4714, #4762 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4747, #4748, #4749, #4813 | condizione ridondante × 11 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4610, #4676, #4678, #4694, #4699, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4651 `Al <- (Ca<=0, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4611, #4632, #4635, #4669, #4670, #4704, #4794, #4815 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4752 `Al <- (Ba<=0, Ca<=5, ID<=8, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4618, #4697, #4755, #4816 | sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4619, #4633, #4671, #4725, #4808 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4683 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4623, #4682 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4624 `Al <- (Ba<=0, Ca<=1, ID<=8, Mg<=1.5) [RHS<=1.5]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4636, #4637, #4780, #4792 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4741 `Al <- (K<=0.4, Si<=1.5, Type<=0) [RHS<=1.5]` | #4640, #4663 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4642 `Al <- (ID<=15, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4661, #4735, #4739, #4778 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4658, #4659, #4686, #4722, #4724, #4790, #4823, #4825 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4673, #4776, #4779, #4781, #4809, #4820 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4675 `Al <- (Ca<=1, ID<=14, Si<=1) [RHS<=1.5]` | #4824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4677 `Al <- (Ba<=0, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4761, #4807 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4788 `Al <- (Ca<=3, ID<=4, Type<=0) [RHS<=1.5]` | #4690 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4703, #4705 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4710 `Al <- (ID<=7, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4766, #4782, #4819 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4730 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4800 `Al <- (Ca<=0, K<=1.5, Mg<=0.4) [RHS<=1.5]` | #4828 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4832, #4876, #4911, #4916, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4891, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839, #4889 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4847, #4859, #4860, #4905 | condizione ridondante × 5 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4841, #4877, #4934, #4941 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4843 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4845 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882, #4912, #4943 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4899 `Al <- (Mg<=0.2, Na<=0, Type<=4) [RHS<=1.4]` | #4849, #4880, #4881 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4902 `Al <- (Ca<=2, Na<=0.2, Si<=0.1, Type<=5) [RHS<=1.4]` | #4850, #4864, #4867, #4924, #4931 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4853 `Al <- (Ba<=0, K<=0.6, Na<=0.3, Si<=0.5) [RHS<=1.4]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4861, #4878, #4907, #4927 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4904 `Al <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=1.4]` | #4862, #4925, #4932 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4871 `Al <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4895, #4935 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4956, #4957, #4958, #4959, #4962, #4985, #4992, #5005, #5009, #5026, #5034, #5037, #5053, #5066, #5068, #5075, #5076, #5077, #5081 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #4964, #5010, #5014, #5019, #5032 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5033 `Al <- (Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.3]` | #4966, #4978, #4991, #4993, #5007, #5016, #5031, #5042, #5089 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #4975, #4983, #5062 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5030, #5061 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5038, #5069, #5088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5017 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #5012, #5041, #5046, #5064, #5090 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5051 `Al <- (Ba<=0, Ca<=1, Na<=0.7, Si<=0.1) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5155 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #5094, #5131 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5213, #5235 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5233, #5234 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5099, #5104, #5110, #5111, #5121, #5122, #5123, #5126, #5142, #5146, #5176, #5178, #5181, #5184, #5187, #5226, #5232, #5242 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5101, #5102, #5103, #5105, #5107, #5108, #5124, #5125, #5143, #5200, #5202 | condizione ridondante × 11 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5182, #5223, #5247 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5135, #5159, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5219, #5248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5174, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5241 `Al <- (Ca<=1, ID<=15, Na<=0.2) [RHS<=1.2]` | #5129, #5133, #5157, #5191, #5239 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5134, #5190, #5238 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5139 `Al <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #5201 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5141, #5154, #5162, #5163, #5164, #5185, #5188, #5203, #5206, #5208 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5193, #5210 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5175 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.6, Type<=3) [RHS<=1.2]` | #5222, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5214, #5240 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5245 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #5246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5345, #5397, #5507, #5511 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5465 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5513 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5342 `Al <- (Ca<=1, ID<=15, Na<=0.3, Type<=0) [RHS<=1.1]` | #5254, #5325, #5441 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5353, #5354, #5455, #5457, #5458 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5352, #5374, #5413, #5454, #5510 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #5288 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #5258, #5336, #5358, #5423, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5262, #5275, #5283, #5311, #5387, #5389, #5405, #5443, #5444, #5482, #5483, #5485, #5490 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5263, #5269, #5271, #5272, #5276, #5281, #5282, #5290, #5294, #5295, #5338, #5380, #5385, #5388, #5393, #5395, #5396, #5406, #5424, #5428, #5435, #5436, #5474, #5492, #5494, #5503, #5504, #5523, #5527 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5307, #5349 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5391, #5488 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5486, #5491, #5493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5337, #5346, #5377, #5379, #5422, #5461, #5462, #5500 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5381, #5392, #5487 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5316, #5359, #5429, #5445 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5426, #5431 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5305, #5442, #5508 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5517 `Al <- (Ca<=1, ID<=15, Na<=0.1) [RHS<=1.1]` | #5310, #5411, #5509 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5319, #5355, #5370, #5371, #5373, #5404, #5407, #5438, #5439, #5469, #5470 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5326 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5321, #5330 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5324 `Al <- (Ca<=1, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5351, #5456, #5459 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5521 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #5383, #5528 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5502 `Al <- (Mg<=1.5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #5409, #5417, #5432, #5449, #5478, #5481, #5499 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5514 `Al <- (ID<=10, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5415, #5464, #5520 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5452, #5453 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5800, #5808, #5819, #5842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5818 `Al <- (Ca<=2, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #5531, #5600, #5685, #5841, #5862 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #5843 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5532, #5653, #5723 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5535, #5547, #5612, #5651, #5652, #5660, #5695, #5696, #5731, #5769, #5770, #5789, #5790 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5536 `Al <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1]` | #5683 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5537, #5604, #5656, #5712, #5718, #5869 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5538, #5637, #5640, #5655, #5657, #5662, #5780, #5783, #5786, #5892, #5893 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5539, #5596, #5607, #5611, #5624, #5638, #5820, #5846, #5847, #5883 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5798 `Al <- (Ca<=2, ID<=12, Na<=0.8, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5680, #5681, #5682, #5690, #5760, #5801, #5825 | sbilanciata × 7; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5545, #5570, #5671, #5740 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5546 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #5614, #5620 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5548, #5552, #5593, #5608, #5679, #5730, #5754, #5759 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5713, #5782 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5580, #5587, #5748, #5749, #5772 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5565 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #5830 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5569 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.4) [RHS<=1]` | #5595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5573, #5615, #5826 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5588 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734, #5855 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5606, #5689, #5691, #5727, #5751, #5761 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5598, #5636, #5693 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5635, #5664, #5675, #5678, #5722, #5726, #5757, #5799, #5811, #5824, #5861, #5864 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5814, #5863, #5870, #5872 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5650, #5767, #5787, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5659, #5692, #5710, #5765, #5766, #5768, #5788, #5873 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5613, #5784, #5891 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5617 `Al <- (ID<=15, K<=1.2, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #5619, #5673, #5677, #5796, #5797 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5648 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817, #5871 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5661 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5666 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.3, Type<=3) [RHS<=1]` | #5668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5670 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.1, Type<=4) [RHS<=1]` | #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5752 `Al <- (ID<=15, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5694, #5721, #5762 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5828, #5851, #5853, #5854 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5758 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=1]` | #5725, #5728 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5813 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #5816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6148 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #5894, #6075, #6149, #6326 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #5937, #6060, #6180, #6203, #6208, #6310, #6338 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #5900, #6065, #6071, #6134, #6251, #6252, #6259 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6079, #6254 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6253 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5903, #5916, #5988, #5989, #6070, #6096, #6231, #6300 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6026 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #5904, #5905, #5928, #6004, #6009, #6040, #6042, #6049, #6050, #6051, #6052, #6066, #6093, #6094, #6107, #6152, #6153, #6154, #6155, #6156, #6157, #6158, #6159, #6160, #6169, #6177, #6178, #6179, #6215, #6220, #6304, #6328, #6329, #6330, #6331, #6332, #6333, #6337 | condizione ridondante × 38 |
| RHS=Al, soglia 0.9 | #6385 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #5906, #5911, #6126, #6131, #6138 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6082, #6256, #6260, #6368 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6268 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #5910, #6142, #6271, #6366 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5917 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5931, #5990 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5920, #5956, #6100, #6194 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5951, #6000, #6292 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6267 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5924 `Al <- (ID<=15, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #6355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6233 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5929, #6232 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6062 `Al <- (ID<=7, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6087, #6183 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #5932, #6234 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5995, #5999, #6041, #6212, #6222, #6309, #6389 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133, #6249 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5942, #5954, #5960, #5994, #6038, #6102, #6263, #6296, #6322, #6323 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6319 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5952, #6192 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6025 `Al <- (Ca<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #5958, #6144, #6383 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5962, #5963, #5964, #5965, #5967, #5972, #5983, #5984, #5985, #5986, #6016, #6017, #6018, #6089, #6201, #6317 | condizione ridondante × 16 |
| RHS=Al, soglia 0.9 | #6045 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #5978, #5996, #6223, #6294 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6001, #6199, #6240, #6276 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #5997, #6225 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6354 `Al <- (Ba<=1, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6010, #6086, #6285, #6287 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6013 `Al <- (K<=1.3, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #6014, #6015, #6019, #6020, #6048, #6069, #6112, #6150, #6217 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6104 `Al <- (Ca<=1, ID<=10, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6021, #6091, #6186, #6216, #6236 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105, #6188, #6218, #6373 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6219 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6039 `Al <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0.9]` | #6114, #6359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6085, #6301, #6302, #6303 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6056, #6057, #6059, #6175 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6083, #6084, #6172, #6173 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #6258 `Al <- (Ba<=1, ID<=13, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6067, #6068, #6072, #6074, #6080, #6081, #6164, #6165, #6170, #6255, #6367 | sbilanciata × 11 |
| RHS=Al, soglia 0.9 | #6073 `Al <- (Ca<=2, ID<=13, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6122, #6244 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6078, #6250 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6111 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #6347 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6137, #6283 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6124, #6246, #6377, #6388 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6239 `Al <- (Ca<=1, K<=0.7, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6162, #6182, #6189 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6166, #6181, #6243 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6167, #6372, #6387 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6224 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6185, #6311 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6284 `Al <- (ID<=8, K<=0.3, Na<=1.5, Si<=0.1) [RHS<=0.9]` | #6286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6312 `Al <- (Ca<=2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #6313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6369 `Al <- (ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.9]` | #6371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6393, #6395, #6396, #6537, #6538, #6539, #6578, #6580, #6584, #6648, #6660, #6681 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6446, #6460, #6541, #6574, #6627, #6653 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6398 `Al <- (Ca<=0, ID<=15, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6591, #6593 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6455, #6464, #6542, #6583, #6628, #6656 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466, #6704 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6406, #6419, #6540, #6553, #6587, #6592, #6629, #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6452, #6453, #6471, #6519, #6520, #6521 | condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6411, #6426, #6428, #6429, #6468, #6470, #6603, #6644 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6601 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6517 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #6414, #6447, #6448, #6451, #6491, #6566, #6620, #6623, #6698 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6424, #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6418, #6598, #6607, #6643 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6430 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6531 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6709 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6473, #6585, #6672, #6742 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6544, #6630, #6683, #6721, #6728 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6669, #6688, #6733, #6743 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6690 `Al <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6550, #6638, #6680, #6735 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6486, #6487, #6500, #6556, #6569, #6637, #6640, #6673 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6488, #6582, #6679 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6736, #6739 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6554, #6610, #6615, #6691, #6692, #6740 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6619 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #6499, #6568 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6501 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.8]` | #6547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6667, #6695, #6697, #6702 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6682 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #6525, #6543, #6588 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6533 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6527, #6530, #6535, #6551, #6705 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6546, #6555, #6614 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597, #6655, #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6606 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6571, #6572, #6611, #6651, #6652 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6624 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6647, #6664 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769, #6788, #6812, #6815, #6850, #6875, #6879, #6906, #6921, #6922, #6951, #6970, #6971, #6975, #6987, #7016, #7049 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6759, #6760, #6767, #6771, #6772, #6773, #6775, #6806, #6811, #6990, #6991, #7004, #7042, #7046 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7117 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #6761, #6992, #6994 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6825, #6900, #6913, #6929, #6965, #7076, #7114 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6779 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6892, #6916, #6986 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6873 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #6789, #6790, #6792, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6794, #6795, #6814, #6817, #6831, #6872, #7101 | condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6796, #6797, #6820, #6832, #6876, #6877, #6878, #6888, #6889 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6968, #6974, #7013, #7142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7107 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6810 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6816, #6883, #6885, #7000 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6843, #7055, #7080, #7095, #7129, #7138 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6910, #7001, #7088, #7091, #7133 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6908, #6932, #6999, #7089, #7130 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6839 `Al <- (Ca<=0, ID<=15, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #6841, #6842, #6918, #6919, #6989, #6995, #6997, #7035 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7082 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6844, #6944, #7026, #7086, #7132 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6904, #6961, #6979, #7021, #7025, #7037, #7073, #7084, #7099 | condizione ridondante × 11; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6854, #6894, #6898, #6915, #6963, #6972, #7017, #7077 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6868 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.3) [RHS<=0.7]` | #7124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6896 `Al <- (ID<=8, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6880, #6912, #6924, #6925, #6947, #7005, #7098 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6884 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6899, #6928, #6993 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #6927, #7006 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6905 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #7050, #7097 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6909 `Al <- (ID<=10, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7092 `Al <- (ID<=2, K<=0.3, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6911 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6939 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6941 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7031 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6973 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7018 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #6984, #7023, #7103, #7119 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #7022 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7028 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7056 `Al <- (ID<=3, K<=1.3, Na<=0) [RHS<=0.7]` | #7136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7144, #7145, #7147, #7153, #7236, #7248, #7409 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7245 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #7151, #7160, #7252, #7255, #7260, #7276, #7277, #7309, #7412, #7413, #7476, #7537 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #7214 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7154, #7161 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7208, #7362, #7519 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7210, #7324, #7361, #7465 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7253, #7383, #7388, #7473, #7506, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7187, #7356, #7452, #7479, #7481 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7202, #7454, #7462, #7483, #7490 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7193 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #7435, #7502, #7520 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7194 `Al <- (Ca<=0, ID<=5, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7196, #7197, #7200, #7238, #7268, #7428, #7429, #7433, #7450 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7261 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7374 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #7235, #7375, #7401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7406, #7539 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7239 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7372 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7240, #7410 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7241, #7292, #7293, #7298, #7304, #7308, #7313, #7370, #7380, #7403, #7408, #7415, #7416, #7417, #7421, #7422, #7426, #7427, #7434, #7443, #7499, #7540, #7543 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7436, #7441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7256, #7526, #7527 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7257 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7258, #7274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7294 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7301, #7431, #7440 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7430 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7297 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #7303, #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7302 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #7330 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7307 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #7373, #7509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7432 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7323 `Al <- (ID<=2, K<=1.3, Na<=0) [RHS<=0.6]` | #7545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7419, #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7517 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #7371 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7423 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #7532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7492 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7493 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7668 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7568, #7669, #7790 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7639 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #7577, #7651, #7652, #7670, #7683, #7711, #7742, #7743, #7754, #7756, #7775, #7776, #7777, #7787, #7818, #7820, #7877, #7878, #7882 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7588 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #7596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7841 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7839 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7618, #7806, #7812 | sbilanciata × 3 |
| RHS=Al, soglia 0.5 | #7629 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #7807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7687 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #7702, #7706, #7707, #7710, #7712, #7720, #7763, #7773, #7786, #7833, #7876, #7880 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705, #7771 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7765 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.4, Si<=0.3) [RHS<=0.5]` | #7779, #7783, #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7770, #7793, #7850, #7862 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7966 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.1) [RHS<=0.4]` | #8011, #8013, #8022, #8084 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #8034 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8609 `Si <- (Al<=0.7, Ca<=4, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8253 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=1.1, Type<=0) [RHS<=1.5]` | #8264, #8267, #8274, #8276, #8305 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8255 `Si <- (Al<=0.7, Ca<=1, Mg<=1.3, Na<=0.3, Type<=3) [RHS<=1.5]` | #8257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8591 `Si <- (Al<=0.1, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8363 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8298 `Si <- (Al<=0, Ca<=1, K<=0.4, Mg<=0.7, Type<=3) [RHS<=1.5]` | #8262, #8299, #8303 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8438 `Si <- (Al<=0.1, Ca<=0, ID<=15, Na<=0.9) [RHS<=1.5]` | #8266, #8277, #8440, #8441, #8456 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8271, #8413, #8481 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8436 `Si <- (Al<=0.2, Ca<=0, ID<=9, Na<=0.6) [RHS<=1.5]` | #8278, #8306, #8399, #8400, #8401, #8405, #8437, #8457, #8486, #8487, #8543, #8544, #8555, #8557, #8586 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8280 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8454 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8281, #8282, #8348, #8414, #8418, #8447, #8452, #8478, #8479, #8484, #8494 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8283, #8304 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8460, #8461, #8491, #8601, #8618 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8443, #8580, #8602 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8382 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0) [RHS<=1.5]` | #8289, #8292, #8342, #8410, #8411, #8412, #8594, #8644 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8290, #8473, #8558, #8572, #8638 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8635 `Si <- (Al<=1.4, Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8291, #8409 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8518 `Si <- (K<=0, Mg<=0.2, Na<=1.5, Type<=3) [RHS<=1.5]` | #8295, #8337, #8376, #8377, #8424, #8527, #8639 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8642 `Si <- (Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8514, #8516, #8640, #8641 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8297, #8526 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8300, #8428, #8529 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8589 `Si <- (Al<=1.1, K<=0, Na<=0) [RHS<=1.5]` | #8309, #8385 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8316 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8317 `Si <- (Al<=1.3, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #8318, #8513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8319, #8327, #8328, #8427, #8503, #8519, #8525 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8335 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8320, #8334, #8341 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8324, #8333, #8338 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8608 `Si <- (Al<=0.1, Ca<=0, Mg<=0.5, Na<=1.1) [RHS<=1.5]` | #8332 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8550, #8551 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8344 `Si <- (Al<=0, Ba<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #8346, #8387, #8483, #8497, #8559, #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8345 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8651, #8652 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8356, #8607 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8357 `Si <- (Al<=0.5, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8360, #8361, #8362, #8501, #8502, #8511 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8370 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.4, Type<=3) [RHS<=1.5]` | #8371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8450 `Si <- (Al<=0.5, Ca<=0, Fe<=0, ID<=6, Na<=0.5) [RHS<=1.5]` | #8372, #8373, #8489, #8490, #8569, #8659 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8378 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.5) [RHS<=1.5]` | #8643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8426, #8610 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8433, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8416 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8392, #8393, #8394, #8419, #8420, #8421, #8422, #8576 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8396 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.7, Na<=0.9, Type<=1) [RHS<=1.5]` | #8402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8554 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8398 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8482, #8653 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8439, #8631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8538 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #8444, #8567, #8568, #8623 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8446 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.6) [RHS<=1.5]` | #8624, #8626 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8574 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1.5]` | #8449, #8575 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8629 `Si <- (Al<=0, Ca<=1, ID<=15, Mg<=0.8) [RHS<=1.5]` | #8451, #8600, #8621, #8632 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8537, #8573, #8622 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8464 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8467, #8556, #8562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8472 `Si <- (Al<=0.2, Ba<=2, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8570, #8636 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8507 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8542, #8625 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8566 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530, #8531 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8579, #8581, #8649 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8582 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8658 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8645 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8654 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.6, Na<=1) [RHS<=1.5]` | #8655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8663, #8666, #8676, #8678, #8711, #8718, #8721, #8882, #8883, #8915 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8673, #8677, #8753, #8796, #8816, #8853, #8865, #8912, #8914 | condizione ridondante × 9 |
| RHS=Si, soglia 1.4 | #8781 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=1.5) [RHS<=1.4]` | #8675, #8682 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8679 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.4]` | #8680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8765, #8811, #8895, #8897 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8688 `Si <- (Al<=0.2, Ba<=0, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8692 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8696 `Si <- (Ba<=0, Ca<=1, K<=0, Mg<=1, Na<=0.6, Type<=3) [RHS<=1.4]` | #8857, #8861 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8698 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.4]` | #8702, #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8701 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.7, Type<=1) [RHS<=1.4]` | #8705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8822 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8733 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1, Na<=0.9) [RHS<=1.4]` | #8709, #8710, #8734, #8735, #8736 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8712, #8727, #8732, #8884 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8713 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6) [RHS<=1.4]` | #8752, #8824, #8825, #8828 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8892 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #8722 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8728 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.7, Na<=0.6) [RHS<=1.4]` | #8749 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8730, #8742, #8836, #8837, #8845 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8741, #8890 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8820 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8757 `Si <- (Al<=0.1, Ca<=0, K<=0.3, Mg<=0) [RHS<=1.4]` | #8875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8762 `Si <- (Ba<=0, K<=0, Na<=0, Type<=5) [RHS<=1.4]` | #8767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8775 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=0.3, Na<=1) [RHS<=1.4]` | #8864 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8805 `Si <- (Al<=0.2, Ba<=2, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.4]` | #8852 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8901, #8903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8871 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9081 `Si <- (Al<=0.1, Ca<=0, ID<=14, Na<=0.8) [RHS<=1.3]` | #8918, #8947, #8948, #8986, #8988, #8994, #9082, #9087, #9092, #9151, #9278, #9282, #9295, #9296, #9306, #9311, #9312, #9317 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8926 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=3) [RHS<=1.3]` | #9040 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #8927, #8928, #8949, #8952, #8973, #9117, #9269 | condizione ridondante × 7 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9231 `Si <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.3]` | #8932, #8934, #9014, #9053, #9056, #9090, #9145, #9214, #9293, #9319, #9321 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9113 `Si <- (ID<=4, K<=0.5, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9020, #9104, #9105, #9115, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9207 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #8942, #8983, #8984, #8985, #8993, #9005, #9183, #9187, #9279, #9280, #9281 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8946 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Type<=0) [RHS<=1.3]` | #8959, #8971, #8972, #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #9174, #9190 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8956 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #9030, #9195, #9200 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8962, #8970 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8969 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8975 `Si <- (Ba<=1, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #9027, #9285, #9286 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #8977 `Si <- (Ba<=0, Ca<=0, K<=0.7, Mg<=0.8, Na<=0.4, Type<=3) [RHS<=1.3]` | #9240, #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8980 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.2, Na<=0.8, Type<=1) [RHS<=1.3]` | #9052 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8998 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #9177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9000 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=1.3]` | #9010, #9039, #9175, #9180 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9292 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9290 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9086 `Si <- (Al<=0.2, Ca<=0, ID<=5, Na<=0.6) [RHS<=1.3]` | #9009, #9031, #9038, #9144, #9150, #9152, #9211, #9253, #9256, #9297, #9307 | condizione ridondante × 11 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9015, #9019, #9080 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9016 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.8) [RHS<=1.3]` | #9149, #9188, #9315 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073, #9191 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9033 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.1, Na<=0.8, Type<=3) [RHS<=1.3]` | #9041, #9044 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9172 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9037 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9043 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9120, #9224 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9091 `Si <- (Al<=0.3, Ca<=0, ID<=4, Na<=0.6) [RHS<=1.3]` | #9049, #9050, #9058, #9062, #9101, #9102, #9164, #9213, #9254 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9063, #9142, #9258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9072 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=15, Na<=0) [RHS<=1.3]` | #9162, #9233, #9322, #9323 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9076, #9288 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9108 `Si <- (Al<=0.4, Mg<=0.4, Na<=0.1) [RHS<=1.3]` | #9077, #9267, #9291 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9078, #9132, #9284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095, #9276 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9114 `Si <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9169 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9118 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.3]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9126 `Si <- (Al<=0.3, Ba<=0, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9127 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #9129, #9226, #9250 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #9139, #9186 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9141 `Si <- (Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9272, #9274 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9294 `Si <- (Al<=0.4, Ca<=0, Fe<=0, K<=0.7, Na<=0.2) [RHS<=1.3]` | #9159, #9160, #9161, #9238, #9239 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9171 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9235 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9201 `Si <- (Al<=0.2, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9193, #9275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9194 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9264 `Si <- (Al<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9197 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9227 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9298 `Si <- (Al<=0, Ca<=4, ID<=11, Mg<=0.3) [RHS<=1.3]` | #9300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9484 `Si <- (Al<=0.1, Ca<=0, ID<=15, Na<=0.5) [RHS<=1.2]` | #9327, #9378, #9420, #9485, #9488, #9489, #9492, #9520, #9554, #9752, #9758, #9760 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9328 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #9426 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9728 `Si <- (Al<=0.6, Ca<=0, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9332, #9391 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9747 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9334, #9694, #9696 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9458, #9548 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9336 `Si <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9409, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9403, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9453, #9549, #9635 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9468 `Si <- (Al<=0.7, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9340, #9645 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9650, #9651, #9719 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9343 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9347, #9384, #9592, #9595, #9597, #9604 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9540 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #9346, #9387, #9596, #9652, #9725 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9369 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #9348, #9371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9560, #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9354, #9562, #9581, #9582, #9586 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9463 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=13, Na<=0) [RHS<=1.2]` | #9357, #9534, #9566, #9567, #9572, #9610, #9666, #9667, #9669, #9673, #9772, #9774 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9359, #9757 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9682 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9646 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #9364 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9593 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=1) [RHS<=1.2]` | #9373, #9680, #9687 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9374, #9375, #9657, #9707, #9750 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9521 `Si <- (Al<=0.1, Ca<=0, Na<=0.3, Type<=4) [RHS<=1.2]` | #9379, #9385, #9649 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9390 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9395 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9435, #9436, #9448, #9507, #9517, #9537, #9568, #9569, #9570, #9571, #9609, #9672, #9674, #9710, #9735, #9768 | condizione ridondante × 16 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9400, #9510 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9580 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9406, #9408, #9739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9415, #9416, #9469, #9475, #9606 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9598 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=1) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9427 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5, Na<=0.5, Type<=3) [RHS<=1.2]` | #9432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9522 `Si <- (Al<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=1.2]` | #9430 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9472 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9431, #9620 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9439 `Si <- (Ba<=0, K<=0, Na<=0, Type<=4) [RHS<=1.2]` | #9446, #9653, #9654 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662, #9686 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9613, #9675, #9737 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9443 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=1.5, Mg<=0.8, Na<=0.3) [RHS<=1.2]` | #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9506 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9456, #9503, #9509 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9457, #9483, #9547, #9559, #9754 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9695, #9698 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9462 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9689 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9470 `Si <- (Al<=0.5, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9494, #9565, #9585, #9678, #9693, #9718 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9495 `Si <- (Al<=0.3, Ba<=2, Ca<=3, ID<=2, K<=0.2, Mg<=0.1) [RHS<=1.2]` | #9677, #9679, #9692 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9553 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9550 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.4) [RHS<=1.2]` | #9533, #9552, #9563 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9660 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9564 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9573 `Si <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9579 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9583, #9584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9601 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9661, #9697 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618, #9622 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9608 `Si <- (K<=0.1, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9624, #9626 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9644 `Si <- (ID<=5, K<=0.7, Na<=0) [RHS<=1.2]` | #9736, #9773 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9734 `Si <- (Al<=0.4, Ca<=0, Fe<=0, K<=0.2, Na<=0.3) [RHS<=1.2]` | #9671 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9740 `Si <- (Al<=0, Ca<=4, ID<=4, Mg<=0.5) [RHS<=1.2]` | #9741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #9868, #9945, #9946, #9952, #9990, #9991, #9994, #10045 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9776 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #9876 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9778 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1.1]` | #9779, #9780, #9781, #9790, #9814, #9824, #9839, #9840, #9845, #9846, #10094, #10096, #10099, #10100, #10101, #10106 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9875 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9784, #9792, #9964, #10002, #10028, #10029, #10081 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877, #10031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9795 `Si <- (Ca<=0, ID<=9, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9791, #9804, #9872, #9882, #9904, #9953, #9971, #10003, #10006, #10060, #10061, #10062 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10014 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #9793, #10036 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9863, #9931 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9798, #9800, #9802, #9803, #9898, #9903, #9968, #9969, #9974, #10097 | condizione ridondante × 10 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9867, #9936 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937, #9979 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9809, #9902, #9930, #9933, #9942 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9833 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #9810 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9811 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #9817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #9816 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9818 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9988, #9993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9842 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9831, #9873, #9900, #9906, #10007, #10063, #10075, #10104 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9838, #9856, #9959, #10000, #10009, #10088 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10047 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #9849 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9851 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #10054, #10069, #10070, #10098 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #9871, #9921, #10012, #10015, #10040 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9941, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10039 `Si <- (Al<=0, K<=0.4, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #9881 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9894 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9895, #9965, #10055, #10092 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10057, #10076, #10077, #10103 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9908 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #10080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9910, #9955, #10010 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911, #9954 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9914 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9915 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9918 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #9980 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #10043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9934 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9940 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9935, #10016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9951 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9957, #9996, #10072 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9967 `Si <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0, Type<=1) [RHS<=1.1]` | #10008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9976 `Si <- (Al<=0.5, Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1.1]` | #9982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9983 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #9984, #9989 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032, #10035 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10023 `Si <- (Ba<=0, ID<=3, K<=1.5, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #10082 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10084 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10108 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #10206, #10330, #10367 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10389, #10437, #10439 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10194, #10198, #10257, #10275, #10403, #10422, #10496 | condizione ridondante × 9 |
| RHS=Si, soglia 1 | #10404 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10399 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10112, #10187, #10195, #10337, #10340, #10341, #10342, #10416, #10501 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10113 `Si <- (Al<=0.2, Ca<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #10193, #10215, #10216, #10221, #10222, #10225, #10226, #10228, #10231, #10235, #10236, #10237, #10279, #10286, #10295, #10296, #10420, #10424, #10427, #10430, #10537, #10550 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1 | #10119 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10260 `Si <- (Ca<=0, Mg<=0.1, Na<=0.3, Type<=1) [RHS<=1]` | #10123, #10255, #10265, #10299, #10300, #10301, #10303, #10304, #10316, #10338, #10352, #10355, #10357, #10360, #10418, #10458, #10470, #10480, #10481, #10502, #10506, #10508, #10526, #10530, #10548, #10562 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10145 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #10125, #10168, #10269, #10519 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10126, #10276, #10292, #10531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10567 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #10130, #10132, #10146, #10148, #10152, #10238, #10287, #10288, #10294, #10517, #10520, #10521, #10522, #10523, #10525, #10528, #10529, #10538, #10547, #10549, #10561 | condizione ridondante × 21 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10166, #10177 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10134, #10147, #10179, #10254 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10400, #10552 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10249 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #10137, #10250, #10251, #10302, #10305, #10347, #10446, #10461, #10568 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10138 `Si <- (ID<=7, K<=1.5, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10268, #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139, #10141 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10140, #10142, #10143, #10180, #10267, #10270, #10454, #10455 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10351, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10170 `Si <- (ID<=2, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10155, #10158, #10383, #10563 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10190 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10161, #10336, #10394, #10413, #10438, #10497, #10557, #10570 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10163, #10516, #10524 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10271 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #10185, #10272, #10397 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10273 `Si <- (Al<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=1]` | #10191, #10274 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10196 `Si <- (Al<=0, Ca<=2, K<=0.1, Na<=0.2, Type<=3) [RHS<=1]` | #10431 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10200 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #10201, #10234, #10281, #10293, #10322, #10329, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10348 `Si <- (Ba<=0, ID<=2, K<=1.5, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10204, #10205, #10358, #10361, #10532 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10380 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10209 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10223 `Si <- (Al<=0.2, Ca<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10474, #10479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10240 `Si <- (Al<=0.3, Ca<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10241, #10487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10243 `Si <- (Ba<=0, Ca<=0, Mg<=0.2, Na<=0.4, Type<=0) [RHS<=1]` | #10298, #10447, #10449 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10244 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10490 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10396 `Si <- (Al<=0.3, K<=0, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #10245, #10246, #10247 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10398 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10345, #10350, #10395, #10406 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10278, #10382, #10541 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10285 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10324, #10328 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10289 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10290, #10510 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10334 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10325, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10326 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.1) [RHS<=1]` | #10331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10365 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #10335 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10375 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10370, #10565 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10372 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.7) [RHS<=1]` | #10410, #10493 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10387, #10457, #10546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10392 `Si <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0) [RHS<=1]` | #10564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10555 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10402 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10495 `Si <- (Al<=0, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1]` | #10407 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10489 `Si <- (Ba<=0, K<=0, Na<=0, Type<=1) [RHS<=1]` | #10459, #10460, #10467, #10468, #10469, #10511, #10512, #10533, #10551, #10569 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10513 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.3) [RHS<=1]` | #10527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10545 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10560 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10572 `Si <- (Al<=0.1, Ca<=0, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=0.9]` | #10632, #10642, #10643, #10646, #10648, #10649, #10650, #10653, #10654, #10655, #10656, #10676, #10678, #10695, #10696, #10750, #10751, #10802, #10805, #10807, #10810, #10855, #10858 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.9 | #10604 `Si <- (ID<=2, K<=1.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10593, #10605, #10762, #10769 | sbilanciata × 5 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10875 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #10582, #10697, #10827, #10843, #10848 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10594, #10599, #10603 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10589 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10590, #10601, #10657, #10753 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10597, #10598, #10610, #10763 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10595 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10606, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10596, #10607, #10611, #10779 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10670 `Si <- (Al<=0.1, K<=0, Na<=0, Type<=1) [RHS<=0.9]` | #10617, #10725, #10785, #10866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10626 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10666, #10698, #10699, #10837, #10838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10680 `Si <- (Al<=0.5, Ca<=0, ID<=9, K<=0.1, Na<=0.2) [RHS<=0.9]` | #10639, #10640, #10707, #10709, #10746, #10748, #10800, #10844, #10845, #10847 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #10766 `Si <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10652, #10675, #10694, #10719 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #10772 `Si <- (Al<=0, ID<=5, Mg<=0.2, Na<=0.8) [RHS<=0.9]` | #10660, #10729, #10775, #10873 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10723 `Si <- (Al<=0.2, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10662 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715, #10717 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10830 `Si <- (Al<=0.1, Mg<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #10687 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10782 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10711, #10794, #10806, #10812 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10752 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10741, #10755, #10757, #10796, #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10747 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #10801 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10754 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #10791 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10756 `Si <- (K<=0, Mg<=0.2, Na<=0, Type<=1) [RHS<=0.9]` | #10868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10768 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10787 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10886, #10911, #10913, #10920, #11101, #11102, #11175, #11176, #11223 | condizione ridondante × 9 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #10903, #10972, #11105 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #11216 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10904, #10914, #10917, #10918 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #10905 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=0.8]` | #10915, #11080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10912, #10921, #11202 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11000 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #10925, #11017, #11027, #11028, #11088, #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10981 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #10927, #10930, #10931, #10932, #10942, #10982, #10991, #11039, #11046, #11189 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #11209 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #10944, #11211 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #10946, #10954, #11013, #11059, #11065, #11164 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10947 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11014, #11016, #11057, #11063, #11125, #11165 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10948 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10949 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11131 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #11123, #11124, #11168 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10965 `Si <- (Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.8]` | #11040, #11089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11180 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #10970 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10980 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #10993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10988, #11022, #11030 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11024 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10989, #11031 | sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #11090 `Si <- (Ba<=0, Ca<=0, ID<=2, Na<=0.2) [RHS<=0.8]` | #10997, #10998, #11015, #11147, #11149, #11150, #11151, #11153, #11154, #11163, #11172 | condizione ridondante × 11 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11110, #11113 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11221 `Si <- (Ba<=0, ID<=15, K<=0, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #11158 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11225 `Si <- (Al<=0.1, ID<=15, Na<=0) [RHS<=0.7]` | #11250, #11304, #11309 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #11226 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11228, #11233 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11299 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11266, #11279 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11305 `Si <- (Al<=0.2, ID<=13, Mg<=0.2, Na<=0) [RHS<=0.7]` | #11275, #11289 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11297 `Si <- (Al<=0.2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11276, #11290 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11308 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #11295 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11302 `Si <- (Al<=0, ID<=1, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #11307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11311 `Si <- (Ba<=0, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.7]` | #11317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11356 `Si <- (Al<=0.5, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11333, #11335, #11357, #11410 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11370 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11352 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11347 `Si <- (Al<=0.1, Ba<=0, ID<=15, Na<=0) [RHS<=0.6]` | #11340, #11346, #11355, #11390, #11392 | condizione ridondante × 5 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11343, #11345, #11350, #11354, #11365, #11367, #11396, #11402, #11409 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #11401 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0) [RHS<=0.6]` | #11363, #11398 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11381 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11387 `Si <- (Ba<=0, Ca<=1, ID<=13, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.6]` | #11388, #11393, #11407 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #11461 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.5]` | #11415, #11495 | condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450, #11463, #11498 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11439 `Si <- (Al<=0.2, ID<=12, K<=0, Na<=0) [RHS<=0.5]` | #11444, #11460, #11466, #11469, #11470, #11471, #11481, #11484, #11488, #11492, #11493, #11505 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11453 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.5]` | #11455, #11472, #11474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #11473 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.5]` | #11479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #11516 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #11525, #11526, #11540, #11542 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11679 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11628, #11629, #11642, #11658 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11612 `K <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11647, #11648 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11667 `K <- (Al<=0.4, Ca<=7, Na<=0.1) [RHS<=1.5]` | #11625, #11664, #11665 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11632, #11635, #11644, #11645, #11646, #11673 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #12186 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808, #11837, #11959, #11998, #12032 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11693 `K <- (Al<=0.6, ID<=7, Na<=0.1) [RHS<=1.4]` | #11737, #11782, #12175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11717, #11794, #11861, #11870, #11961, #11972, #11980, #11983, #11993, #12171, #12177, #12187 | condizione ridondante × 13 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11981 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12023 `K <- (Ca<=2, Na<=0.9, Si<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11722, #11751, #11753, #11772, #11773, #11954, #12010, #12044, #12046 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11700, #11701, #12068 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11702, #11732, #12048, #12065, #12117 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #11703, #12103, #12154 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11704 `K <- (Al<=0.5, Ca<=3, Mg<=1.3, Na<=0.5, Type<=5) [RHS<=1.4]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11823, #11866, #11956, #12166 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11957 `K <- (Al<=1.1, Ca<=2, Na<=0) [RHS<=1.4]` | #11710, #11918, #11926, #11950, #11964, #11968, #12013, #12056 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12086 `K <- (Ca<=2, ID<=15, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11715, #11725, #11731, #11881, #11888, #11889, #11960, #12005, #12009, #12073, #12084, #12085, #12172 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11995 `K <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=1.4]` | #11716 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11865 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11836, #11938, #11967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11730 `K <- (Ba<=1, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11739 `K <- (Ca<=2, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=1.4]` | #11733, #11742, #11815, #11816, #11887, #12049, #12089 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11780, #11807, #11906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11904 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11743, #11747, #12149, #12150 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11744, #12082, #12152, #12153 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11745 `K <- (Ca<=2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=1.4]` | #11774, #12045, #12054 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11746 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12104, #12122, #12155 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11749, #11896 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12078 `K <- (Al<=0.7, Mg<=0.7, Si<=1.2, Type<=3) [RHS<=1.4]` | #11750, #12080 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11752, #11824, #12027, #12028, #12072, #12141 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11755 `K <- (Al<=0, Ca<=2, Si<=1.5) [RHS<=1.4]` | #11985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12110 `K <- (Ca<=3, Si<=0.1, Type<=1) [RHS<=1.4]` | #11756, #12019, #12022, #12135 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11895, #12026 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12088 `K <- (Ba<=1, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11758, #11919 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12119 `K <- (Mg<=0.4, Na<=0.6, Si<=1.2, Type<=3) [RHS<=1.4]` | #11760, #12067 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11855, #11940, #11944, #12081, #12158, #12160 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #12050 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #11951, #12159 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12151 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12121 `K <- (Mg<=0.7, Na<=0.1, Si<=1.5, Type<=3) [RHS<=1.4]` | #11771, #12024, #12031 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11929 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11903, #11930, #11931 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11779 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.3, Type<=0) [RHS<=1.4]` | #11805, #11848, #11868, #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.4 | #12183 `K <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.4]` | #11781, #11796, #11810, #11860, #11882, #11911, #11989, #12124, #12126 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11934 `K <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11783, #11784, #11788, #11902, #11933, #11935, #11962 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11842 `K <- (Ca<=2, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11785, #11802 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11786, #11791, #11793, #11827, #11878, #12127 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11787, #11798, #11990, #12181 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11879, #11880, #11912, #11978, #11992, #12083, #12170 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11792 `K <- (Al<=1.1, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11790, #11936, #11963, #12035, #12036 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11869, #11871, #12000, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12001 `K <- (Al<=0.3, Ca<=4, ID<=4) [RHS<=1.4]` | #11801, #11873 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913, #11977 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897, #12025 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11974 `K <- (Al<=0.5, Ca<=2, Mg<=1.4, Type<=1) [RHS<=1.4]` | #11814, #11885, #11976, #12167 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12060 `K <- (Al<=0.4, Mg<=0.7, Na<=0.9, Type<=4) [RHS<=1.4]` | #11817, #12079 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11818 `K <- (Al<=0.3, Ca<=2, Na<=1, Si<=1.4) [RHS<=1.4]` | #12021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11886, #12091 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11820, #11943 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11822 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.3) [RHS<=1.4]` | #11941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11826, #12029 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #12006, #12007, #12033 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12063 `K <- (Al<=0.9, Mg<=0.7, Na<=1.1, Type<=1) [RHS<=1.4]` | #11830, #11970, #12057, #12064, #12116 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11832, #11833, #11893, #12077 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12115 `K <- (Mg<=0.7, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1.4]` | #11834, #12053, #12114 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11845 `K <- (Ca<=2, ID<=13, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11846, #11907, #11997, #12008 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847, #12030 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #11892 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11900 `K <- (Al<=1, ID<=1) [RHS<=1.4]` | #11905, #12184 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11908 `K <- (Al<=0.6, Ca<=2, ID<=7, Na<=0.6) [RHS<=1.4]` | #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11909 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=1.4) [RHS<=1.4]` | #12133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #11922, #12069 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11925 `K <- (Al<=1, Mg<=0.3, Na<=0) [RHS<=1.4]` | #12070, #12100, #12162 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12130 `K <- (Al<=0.5, Ca<=2, ID<=15, Mg<=1.4) [RHS<=1.4]` | #11937, #12129 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11946, #11947, #11949, #11953 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #12132 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #12125 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #12157 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12051 `K <- (Ca<=6, Mg<=0.7, Na<=1.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #12052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12071 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12075 `K <- (Al<=0.6, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #12076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #12094, #12163 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12106 `K <- (Al<=0.6, Ca<=4, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12105, #12161 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12164 `K <- (Al<=0.5, Mg<=0.7, Na<=0.5, Si<=1) [RHS<=1.4]` | #12169 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12189 `K <- (Ca<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12197 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12238 `K <- (Al<=1.3, Ba<=0, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12207, #12227 | sbilanciata × 2 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12278 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12224, #12246, #12248 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12244 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12220, #12240, #12254, #12257, #12271, #12273 | condizione ridondante × 6 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12223, #12261, #12266, #12267 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12230, #12231 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12274 `K <- (Al<=0.8, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=1.2]` | #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12384 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12299, #12302, #12338, #12391, #12392, #12394, #12397 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12454 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #12284, #12292, #12310 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12328, #12426, #12437, #12439 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12326, #12421, #12452 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12295, #12296, #12323, #12324, #12348, #12440 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12300, #12307, #12331, #12334, #12335, #12358, #12361, #12369, #12395 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12305 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.1]` | #12301, #12306, #12374, #12393, #12410 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12303, #12309, #12336, #12433 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12406 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419, #12428 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12314 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12441 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12320 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=1.1]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12330 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12337, #12367, #12377 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12409 `K <- (Al<=0.5, Ba<=2, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12344, #12407, #12408 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12346 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #12349, #12380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12423 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12356 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.5) [RHS<=1.1]` | #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12455 `K <- (Al<=0, Na<=0.1) [RHS<=1.1]` | #12371 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12375 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Na<=0.9) [RHS<=1.1]` | #12414, #12415 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12385 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=4) [RHS<=1.1]` | #12416 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12398 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6, Type<=5) [RHS<=1.1]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12522, #12559, #12560, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12474, #12485, #12513, #12516, #12535, #12539, #12614, #12615, #12696 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #12458 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=1.5, Si<=0.7, Type<=3) [RHS<=1]` | #12683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12459, #12460, #12507, #12623, #12687 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12461, #12688 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12519, #12523, #12561, #12641, #12643, #12701, #12712 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12563, #12616, #12637 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12675 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #12476, #12484, #12537, #12538, #12540, #12551, #12552, #12553, #12554, #12555, #12671, #12673 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 16 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12611 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12500, #12543, #12632, #12656 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12520, #12524, #12562, #12679, #12681 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12703, #12716 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12492 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12597 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Type<=1) [RHS<=1]` | #12493, #12633, #12651 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12494, #12599, #12605 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12511 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.2, Type<=3) [RHS<=1]` | #12496, #12515, #12617 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12502 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1.4, Type<=2) [RHS<=1]` | #12501, #12504, #12544, #12600, #12625, #12631, #12634, #12635, #12658 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12607, #12610, #12644 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12526 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Si<=1.5) [RHS<=1]` | #12624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12528 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12690 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.4) [RHS<=1]` | #12536, #12662 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12708, #12723, #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12545, #12547, #12620, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12695 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12565 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12697 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12618 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12564, #12572 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12587, #12588, #12598 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12628 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12592, #12593, #12601, #12602, #12603, #12606, #12613 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12706 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12685 `K <- (Al<=1.3, Ba<=0, Mg<=1.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #12629, #12630, #12686 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12647 `K <- (Al<=1.5, Ba<=0, Ca<=2, ID<=11, Si<=1.5) [RHS<=1]` | #12642, #12648, #12649, #12677, #12680 | sbilanciata × 5 |
| RHS=K, soglia 1 | #12668 `K <- (Al<=0.3, Ca<=1, Si<=1.5, Type<=4) [RHS<=1]` | #12691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12707 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #12700, #12709, #12710 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12777, #12791, #12927, #12928, #12930, #12965, #12966, #12967, #12970 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12801, #12804, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #12952, #12990, #12993, #13001, #13002, #13015, #13016 | condizione ridondante × 33; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12933 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Na<=0.9, Type<=3) [RHS<=0.9]` | #12729, #12975 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12816 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.2, Type<=1) [RHS<=0.9]` | #12731, #12818, #12821, #12916, #12931, #12974 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12918 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.9, Type<=3) [RHS<=0.9]` | #12733, #12917 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12889 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1.3, Na<=1.2) [RHS<=0.9]` | #12737, #12741, #12923, #12925, #12926, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12941 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12776, #12794, #12826, #12854, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12740 `K <- (Ca<=0, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=0.9]` | #12825, #12852, #12857 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #13006 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12885 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12785, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12938, #12953, #12954, #12985, #12986, #13000, #13018, #13019 | condizione ridondante × 19 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12836, #12838, #12839, #12841, #12849, #12944, #12955, #12958, #12961, #12977, #12982, #12992, #12996 | sbilanciata × 10; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12988 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.9, Type<=2) [RHS<=0.9]` | #12760, #12762, #12772, #12778, #12802, #12809, #12991, #13014 | sbilanciata × 8 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12779, #12989, #13012, #13013 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12765 `K <- (Ba<=0, Mg<=1.3, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #12773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12766, #12774, #12942, #13009 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12872 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #12767, #12867, #12870, #12873, #12874, #12919 | sbilanciata × 6 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12770, #12771, #12782, #12911, #13004 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12775 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12780, #12797, #12799, #12800, #12827, #12829, #12830, #12831, #12832, #13017 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12811 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12846 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Type<=1) [RHS<=0.9]` | #12792, #12847, #12850, #12851, #12890, #12921, #12922, #12924, #12964, #12969 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12865, #12866, #12898, #12901, #12979 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12810 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12842, #12994 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12897 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.8, Na<=0.9) [RHS<=0.9]` | #12819, #12871, #12900 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12822, #12935, #12937 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12981 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=1) [RHS<=0.9]` | #12848, #12956 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12868 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12892, #12893 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12881 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=1) [RHS<=0.9]` | #12879, #12880 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12957 `K <- (Al<=0.4, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12884, #12910, #12912, #13008 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12895 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #12932 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12899 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #12936, #12976 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13147, #13452, #13453, #13485, #13495 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13253, #13259 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13050, #13052, #13086, #13144, #13260 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13027, #13051 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13066, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13423, #13424, #13493, #13494, #13524, #13525, #13559 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13247 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13160, #13243, #13257, #13290, #13337, #13425, #13436, #13483, #13545 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13497 `K <- (Al<=1.4, Ba<=0, Mg<=1.3, Na<=0.2, Si<=0.7, Type<=3) [RHS<=0.8]` | #13037, #13042, #13500 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13091 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #13038, #13070, #13073, #13128, #13210, #13215, #13276, #13299, #13313, #13363 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13300 `K <- (Al<=1.4, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=0.8]` | #13039, #13383, #13499 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13404 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #13040, #13498 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13469 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.3, Type<=3) [RHS<=0.8]` | #13043 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13203, #13216, #13367, #13370, #13419, #13458, #13463 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13188, #13192, #13212, #13371, #13400, #13409 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13150 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.8]` | #13046, #13064, #13149, #13289, #13336, #13434, #13451 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13335 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13047, #13065 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13197 `K <- (Ca<=0, ID<=13, Si<=1) [RHS<=0.8]` | #13058, #13059, #13265, #13278, #13279, #13443, #13520, #13521, #13529, #13530, #13531, #13540, #13549, #13551 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13228, #13346, #13527, #13553 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13062, #13227, #13345 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13063, #13143, #13182, #13226, #13270, #13532 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13376 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13214 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.8]` | #13072, #13301, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13134 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.5, Type<=5) [RHS<=0.8]` | #13076, #13211, #13222 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517, #13536 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13078, #13234, #13294, #13475 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13088, #13388, #13393, #13422, #13467, #13473, #13509, #13510, #13537, #13570 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13207, #13350, #13368, #13369, #13386, #13420, #13457 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13413 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=1.5) [RHS<=0.8]` | #13093, #13340, #13574 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248, #13296, #13357 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13096, #13174, #13236, #13318, #13408, #13561, #13568 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13511 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #13099, #13102, #13165, #13512, #13563, #13564 | sbilanciata × 6 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13513, #13514, #13535, #13566, #13569 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13249 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13567 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13136, #13195, #13390 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13474, #13478, #13479 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13114, #13116, #13297, #13306, #13311, #13417, #13496 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13115, #13298, #13355 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13117 `K <- (Ba<=0, Mg<=1.3, Na<=0.5, Si<=1, Type<=0) [RHS<=0.8]` | #13118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13221 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13219, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13220 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13310, #13347, #13384, #13421, #13460, #13461 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13135, #13137, #13194, #13348 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13141 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.5, Type<=0) [RHS<=0.8]` | #13140, #13351 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13142, #13196, #13239, #13402, #13411 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13341, #13343 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13164, #13437, #13438 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13161, #13548 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13582 `K <- (Ca<=1, ID<=7, Na<=1.5) [RHS<=0.8]` | #13163, #13200, #13285, #13444, #13455, #13523, #13583 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13327 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=1.3) [RHS<=0.8]` | #13166, #13468 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13518 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13172, #13470 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13229 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13178, #13440, #13492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13344 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=0.8]` | #13179, #13439, #13491 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13251 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=1.4) [RHS<=0.8]` | #13180, #13245, #13334, #13427, #13435, #13487 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13317 `K <- (Al<=1.2, Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #13187, #13190, #13307, #13401, #13406 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13204, #13209, #13217, #13303, #13304, #13382, #13533 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13372 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13379 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13218, #13375, #13378 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13233, #13235, #13292, #13330, #13507 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13244 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Type<=0) [RHS<=0.8]` | #13246, #13250, #13428, #13433, #13484 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13338 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13252, #13258, #13426 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266, #13430, #13542 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282, #13431, #13449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13268, #13281, #13283, #13432, #13543 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13552 `K <- (Al<=0.4, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.8]` | #13269, #13286, #13429, #13550 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13356 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13275, #13302, #13305, #13309, #13312, #13353 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13539 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13315 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13366 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13321, #13322, #13354, #13360, #13385 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13325 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1, Si<=1.3) [RHS<=0.8]` | #13381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13362 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13374 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #13377, #13464, #13503, #13504 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13391, #13515, #13534, #13565 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13482 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13397 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13584, #13778, #13843, #13844, #13845, #13940, #13941, #13942, #14002, #14030, #14043, #14047, #14056, #14065, #14067, #14068, #14222, #14223, #14225, #14267 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14003 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=1.3, Si<=0.9) [RHS<=0.7]` | #13585, #13586, #14004, #14198 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13681 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.4) [RHS<=0.7]` | #13587, #13588, #13682, #13684, #13740, #13968, #14005, #14086, #14089, #14119, #14279, #14281 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #14075 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.4) [RHS<=0.7]` | #13589, #13744, #13748, #14090 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13742, #14221 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13596, #13601, #13603, #13604, #13638, #13690, #13698, #13699, #13705, #13713, #13717, #13756, #13757, #13758, #13759, #13760, #13761, #13810, #13812, #13821, #13824, #13828, #13829, #13864, #13865, #13899, #13922, #13946, #14048, #14051, #14147, #14150, #14152, #14154, #14220, #14224, #14227, #14228, #14235, #14251, #14306, #14309 | condizione ridondante × 42 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #13598, #14202 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13608, #13702, #13804, #13891, #14127, #14132, #14133 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13703, #13803, #13807, #13809, #13849, #13892, #14128, #14131, #14134 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #14289 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #13611, #13725, #14269 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13612, #13667, #13737, #14041, #14243 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13752 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=1.1, Type<=4) [RHS<=0.7]` | #13613, #13615, #13749, #13753, #14157, #14168, #14208, #14209, #14210, #14240 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13963 `K <- (Al<=0.1, Ba<=0, Mg<=1.3, Na<=1.5) [RHS<=0.7]` | #13614, #13726 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13618, #13727, #13728, #13729, #13770, #13772, #13939, #13972, #14112, #14245 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13617, #13730, #13771 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14276 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #13619, #13910, #13933, #14022 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13782 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #13620, #13676, #13980, #14025, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13789, #13790, #13889, #13950 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13901, #13949, #14007, #14077 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13623, #13634, #13651, #13654, #13678, #13755, #13785, #13854, #13945, #13951, #13975, #14124, #14126, #14186, #14230 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13625 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.7]` | #13632, #13977, #13982, #13983 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13830 `K <- (Al<=0.3, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.7]` | #13626 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13627 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #13978, #13995, #14080, #14148, #14192, #14193, #14254 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #13630 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13633, #14260 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13641, #13763, #13781, #13851, #13897, #14026, #14258, #14303 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14044 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #13659, #14239 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #13648, #14121, #14122, #14125, #14319 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14049 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #13649, #13680, #13788, #13816, #13953, #13979, #14027, #14123, #14187, #14317 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13650, #13902, #13903, #14110, #14151, #14249, #14255, #14299 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14190, #14320 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14017 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13658, #13837, #13909, #13958, #13959, #14036, #14117, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13955, #13961, #14053, #14102, #14212, #14248, #14292, #14293 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13842, #13881, #13884, #13914, #13934, #13935, #13936, #13938, #13993, #14066, #14096, #14138, #14271, #14273, #14291 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #14234 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14266 `K <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Si<=0.3, Type<=3) [RHS<=0.7]` | #13665, #14144, #14265 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14040, #14237, #14268 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13674, #13976 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14259, #14297 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #13693, #14081, #14082, #14084, #14145, #14252, #14304 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13685, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13883, #14012, #14013, #14034 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13691, #13762, #13766, #13896 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13692 `K <- (Al<=1, Ca<=1, ID<=6, Na<=0.8, Si<=1.5) [RHS<=0.7]` | #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14083, #14146, #14253 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13715 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13786, #13887 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13718 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13921, #14302 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13800, #13801, #13893, #13984, #13985, #13986 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13798, #13894 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13731, #14059, #14283 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14158 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13733, #13905 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #13735, #13822, #14064, #14262 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14326 `K <- (Ca<=1, ID<=1, Na<=1.5) [RHS<=0.7]` | #13746, #13831, #13872 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13754 `K <- (Al<=1.4, Ba<=0, ID<=1) [RHS<=0.7]` | #14257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13774, #13912, #14295 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14019 `K <- (Ca<=1, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13932, #14015, #14023, #14275 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13783 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=1.5, Na<=0.9) [RHS<=0.7]` | #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13787, #14229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795, #14195 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13796, #13888, #14078 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13797 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13981, #14006 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806, #13817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #13808, #14129 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #13823, #14261 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #14010, #14328 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14018, #14021, #14061, #14062, #14116, #14274, #14310, #14313 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13879, #13943, #14286 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13862, #13878, #14115 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13839, #13886, #14139 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #14113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14185 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.3, Na<=1.1) [RHS<=0.7]` | #13855, #13973, #14079, #14149, #14188, #14189, #14256 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13859 `K <- (Al<=0.6, Ba<=0, Na<=1, Si<=0.2, Type<=2) [RHS<=0.7]` | #13906, #13908 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13913, #13988, #14278, #14290 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14287 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13876 `K <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13997, #14226 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #14114, #14236, #14284 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14170 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #13904, #14161, #14171, #14179, #14180, #14181, #14211, #14213, #14214, #14215, #14244 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14118 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #13907, #13960, #14155, #14165, #14177 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #14008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13930, #14009 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13987 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13928, #14011 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13966 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #14314, #14316 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14076 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #13967, #14280 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14045, #14242, #14247 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #14046, #14272 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13989 `K <- (Al<=0.6, Ba<=0, Si<=0.1, Type<=2) [RHS<=0.7]` | #14270 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14216 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13992, #14014, #14057, #14058, #14311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14035, #14162, #14172, #14173, #14204, #14207 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #14241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14294 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #14042, #14099, #14101 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14094 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #14109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14136, #14167, #14176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #14137, #14160, #14206 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14263 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, Si<=1, Type<=2) [RHS<=0.7]` | #14264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14282 `K <- (Al<=0, Ba<=0, Ca<=2, Si<=1.5) [RHS<=0.7]` | #14296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14900, #14955, #14956, #15193 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14338, #14344, #14484, #14485, #14501, #14554, #14578, #14583, #14617, #14625, #14635, #14672, #14678, #14726, #14741, #14742, #14796, #14798, #14860, #14865, #14886, #14932, #15207, #15323, #15333, #15373 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14493, #14494, #14537, #14547, #14627, #14631, #14782, #14797, #14806, #14901, #14902, #14905, #15077, #15099, #15329, #15330, #15337, #15344, #15345, #15346, #15351, #15358 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357, #15359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14921, #14987 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14345, #14374, #14450, #14451, #14452, #14455, #14620, #14692, #14916, #14980, #15034, #15208 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14509 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #14347, #14515, #14539, #14558, #15210 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14348, #14557, #14559, #14619, #14977, #14982, #14989, #15048, #15054, #15055, #15103, #15138, #15254, #15258 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14685, #14844, #14854, #14867, #15174 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14350, #15371 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14351 `K <- (Al<=0.8, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14362, #14831, #15000 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14353, #14364, #14369, #14482, #14483, #14654, #14770 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14354 `K <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645, #14670, #14877, #15001, #15171 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14646, #15123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14647 `K <- (Al<=0.4, Ca<=2, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14358, #14481, #14599 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14836 `K <- (Ba<=1, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14361, #15003 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #14360, #14896, #14944, #15309 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14414, #14653, #15173 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14366, #14370, #14644, #14838, #14840 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14371 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5) [RHS<=0.6]` | #14417, #15257 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14454, #14458, #14624, #14695, #14777, #15033, #15255 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14894 `K <- (Ba<=0, Mg<=0.6, Na<=0, Si<=1.5) [RHS<=0.6]` | #14375, #14459, #14466, #14691, #14931, #15035, #15164, #15199, #15200 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14377 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14465, #14898 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14379, #14389, #14392, #14463 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14402, #14412, #14641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14667, #14826, #15175, #15180, #15206, #15248, #15287 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14464, #15107 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #14386, #14842, #15366 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14711 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #14388 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14994 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14390, #14410, #14759, #14760, #14817, #14819, #14992 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14768, #14839, #15007 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14393 `K <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14396, #14407, #14408, #14409, #14411, #14413, #15047 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14394 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14404, #14406, #14596, #14598, #14847, #15009, #15010, #15012, #15021, #15044, #15046 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14397, #14398, #15016, #15017, #15018, #15019, #15178 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14400 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14399, #14822, #14823, #14825 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15247 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14401, #14814 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15045 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14405, #14597, #14848 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14415, #14468, #14771, #15013, #15126 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #14717, #14719, #15086, #15133, #15137, #15183, #15191 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14425, #15244, #15272 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14426 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14427, #14429, #14675, #14766, #15232, #15245 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14671 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #14430, #14850, #15280 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14434, #14873, #15006, #15027 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14682 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14436, #14574, #14872 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #14918, #15011, #15023, #15028, #15116, #15117, #15119 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14914 `K <- (Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #14439, #14518, #14520, #14732, #14892, #14926, #15067, #15141, #15143, #15149, #15233, #15236 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14795 `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]` | #14440, #14543, #14567, #14568, #14793, #15059, #15063, #15064, #15066, #15068, #15069, #15070, #15092, #15140, #15142, #15144, #15150, #15151, #15153, #15289 | condizione ridondante × 13; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #15084, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14469, #14472, #14812, #15008, #15024, #15105, #15167 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15367 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14478 `K <- (Al<=1.4, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #14448, #14594, #15177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14457 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #14453, #14697 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14461 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #14536, #14565, #14790, #14922 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15041 `K <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14462, #14623, #15331 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14467, #14590 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14470 `K <- (Al<=1.4, Ba<=0, ID<=13, Na<=0) [RHS<=0.6]` | #14471, #14592, #14815, #15026, #15118, #15168, #15360, #15361 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14593, #15025, #15368 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14689, #14846, #15014, #15121 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14486 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #14487, #14566, #14791, #14807, #15147, #15148, #15234, #15237, #15238, #15281, #15288, #15290 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #14725 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14489, #14490, #14519, #15058, #15328 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15265 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #14491, #15154, #15223 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14492, #14504, #14544, #14555, #14621, #14913, #15051, #15235, #15239, #15240, #15241, #15283, #15284, #15285 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14517, #14736, #14943, #14946, #14947, #14948, #14950, #14986, #15038, #15039, #15101, #15186, #15189, #15212, #15213 | condizione ridondante × 15 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14808, #14951, #14983, #14985, #15307, #15308 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14505 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.9) [RHS<=0.6]` | #14550, #14607, #14893, #14984, #15310 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14508, #14927, #14928, #15094, #15296, #15297 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14510, #14513, #14538, #15083, #15181, #15209, #15211 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14511, #14605, #14743, #14755, #15325, #15326 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15303 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=0.6]` | #14512, #14516, #14604, #14606, #15302 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14521 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #15030, #15108, #15224 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14835, #15229 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14523 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #14581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #15082 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14686, #14712, #15098, #15376 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #15060 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14786, #14788, #14890, #15216, #15219 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #14548, #15316, #15352, #15356 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14733 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14792, #15073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14556 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14749, #14779, #15215 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14560 `K <- (Al<=0, Ba<=0, Ca<=2, Mg<=1.5, Type<=3) [RHS<=0.6]` | #15145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14993 `K <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #14579, #14600, #14758, #14767, #14769, #14818 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14674 `K <- (Ca<=0, ID<=15, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14580, #14856, #15049, #15242, #15270 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #14601, #14707, #15160, #15161, #15378, #15385 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14660 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14968, #15204, #15322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14633 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14701, #14727, #15076, #15339 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14638, #15169 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14640, #14642, #14996, #14997, #15292 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.3) [RHS<=0.6]` | #14643, #15031, #15122 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15364 `K <- (Ba<=0, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869, #14875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14843, #15172 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14885 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14680, #15377 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #14874, #15176 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14700, #14746, #14781, #14959, #15192 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14704 `K <- (Ba<=1, Fe<=0, ID<=3, Na<=0.2, Si<=1.5) [RHS<=0.6]` | #14705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14714, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14720, #14941, #14949, #15089, #15259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14939 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14735, #14737, #14738, #14934, #14971, #14972, #15040, #15088, #15184, #15185, #15187 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #15267 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14783 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #14745, #14747, #15194 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14748, #14752, #15195, #15196 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15072 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14753, #15197 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14754, #15198, #15318 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14991 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #14757, #14816, #15225, #15295 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14761, #14762, #14763, #14764, #14765, #14995, #15227, #15228, #15246, #15249, #15291, #15293, #15294 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14778, #15214, #15218 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14784, #15324 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #15305, #15306 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14820 `K <- (Ba<=0, ID<=4, Mg<=0.4, Na<=0.9, Si<=1.4) [RHS<=0.6]` | #14821, #15106, #15109 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #15020, #15120, #15170 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14828 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14845 `K <- (Ba<=0, ID<=4, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #15111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14988 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #14849, #14862, #14884, #14917, #14976, #14981, #15078, #15093, #15095, #15113, #15156, #15165, #15188, #15201, #15226, #15269, #15299, #15342, #15343, #15355 | condizione ridondante × 20 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14953 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14929, #15090, #15300, #15304 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14936 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #14933, #14937, #14938, #15037 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14957 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15315 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14963, #14967, #15319 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14970, #15320 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15053 `K <- (Al<=0, Ca<=1, Mg<=1.5, Type<=3) [RHS<=0.6]` | #15146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15102 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #15256 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15442 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15443, #15637 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15455, #15491, #15510, #15638, #15657 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15435, #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15394, #15429, #15522, #15599, #15654 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15419 `K <- (Ca<=1, ID<=8, Mg<=1.5, Na<=0) [RHS<=0.5]` | #15395, #15408, #15409, #15456, #15469, #15521, #15524, #15525, #15527, #15544, #15626, #15652, #15655, #15659 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15396, #15428, #15434, #15528, #15591, #15600, #15612, #15656 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15531, #15532, #15547, #15618, #15619, #15622, #15625, #15629, #15630, #15649, #15653 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15398, #15533, #15603, #15635 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15476, #15477, #15480, #15515, #15516, #15556, #15579, #15587, #15607, #15609, #15636 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15581 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0) [RHS<=0.5]` | #15403, #15407, #15425, #15467, #15471, #15553, #15560 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15441, #15453, #15488, #15489, #15497, #15499, #15520, #15537, #15538, #15621, #15647, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15433, #15495, #15611 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422, #15431, #15490, #15554, #15578, #15602 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15498 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0) [RHS<=0.5]` | #15432, #15494, #15500, #15501, #15502, #15620 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15444 `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0) [RHS<=0.5]` | #15440, #15473, #15492, #15505, #15511, #15512, #15548, #15593, #15596, #15628, #15642, #15643, #15645, #15667, #15669 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #15448 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #15462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15624 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15615 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15721, #15797, #15875 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15672 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #15704, #15719, #15726, #15758, #15759, #15818, #15877 | condizione ridondante × 7 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15675, #15681, #15685, #15699, #15722, #15723, #15737, #15761, #15770, #15789, #15791, #15805, #15809, #15810, #15811, #15819, #15820, #15821, #15824, #15848 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15735, #15873 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15855 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15783 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15803 `K <- (Al<=0.1, Ca<=1, ID<=1, Si<=0.7, Type<=0) [RHS<=0.4]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15891, #15917, #16009, #16016, #16022, #16032 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15894, #15895, #15911, #15927, #15929, #15986, #16025 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15900 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15918, #15958, #16007, #16020, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #15904 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #15901, #15926, #15930, #15953, #15956, #15971, #15985, #16015, #16021, #16027, #16028, #16033, #16035 | condizione ridondante × 13 |
| RHS=K, soglia 0.3 | #16006 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #15905, #15948 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #15991 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #15975, #15976, #16014 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16041 `K <- (Al<=0, ID<=8, Na<=0) [RHS<=0.2]` | #16043, #16048, #16050, #16062, #16065, #16066, #16077, #16086, #16092, #16103, #16111, #16112, #16114, #16124, #16129, #16136, #16141, #16144, #16158, #16162, #16166, #16167, #16178, #16181, #16211, #16214, #16227, #16233, #16244, #16264, #16268, #16270, #16279, #16281, #16284, #16285, #16286, #16293 | condizione ridondante × 38 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245, #16259, #16272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16123 | condizione ridondante × 1 |
| RHS=Ca, soglia 11 | #16481 `Ca <- (RI<=1.5) [RHS<=11]` | #16479, #16480, #16482, #16483, #16484 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16485 `Ca <- (Mg<=1.5) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16491 `Ca <- (Al<=0.6) [RHS<=9]` | #16502, #16504, #16506 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16505 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16501 `Ca <- (Ba<=0, Si<=1.5) [RHS<=9]` | #16493, #16498 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16494, #16499, #16503, #16507 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16514, #16516, #16519, #16520, #16524, #16533 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16512, #16513, #16515, #16525, #16528, #16535 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16521, #16527 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16540 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #16594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16585, #16610, #16627 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16557 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #16542, #16551, #16554, #16573, #16574, #16577, #16600, #16602 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16584, #16586, #16608, #16614 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16549, #16561 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16556 `Ca <- (Al<=1.5, Ba<=0, Si<=0.7) [RHS<=7]` | #16552, #16572, #16578, #16603, #16612 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16558, #16559, #16597 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16565, #16587, #16617, #16625 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16618, #16620 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16628 `Ca <- (Na<=1.5, Si<=1.5, Type<=2) [RHS<=7]` | #16601 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16632, #16633, #16660, #16665, #16666, #16736, #16742, #16763, #16774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16638, #16670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16671 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #16639, #16699, #16733, #16766, #16793 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640, #16757 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16648 `Ca <- (Mg<=1.5, Si<=0.2, Type<=4) [RHS<=6]` | #16678, #16716, #16720, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16672, #16709, #16710, #16711, #16712, #16786 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16722 `Ca <- (K<=1.5, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=6]` | #16651, #16653, #16654, #16764, #16780, #16782, #16788 | sbilanciata × 7 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16657 `Ca <- (Al<=0.7, K<=1.3, Na<=1.2, Si<=1.5) [RHS<=6]` | #16659, #16661, #16663, #16723, #16738, #16739, #16741 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16658, #16664, #16773 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662, #16737, #16747 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16667, #16750, #16767, #16775, #16800 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16669 `Ca <- (Ba<=0, K<=0, Si<=1.1) [RHS<=6]` | #16765 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16749 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.1, Type<=0) [RHS<=6]` | #16673, #16745, #16748, #16794, #16796 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16674, #16751, #16752, #16754 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16675 `Ca <- (Ba<=0, K<=1.5, Na<=1, Si<=0.8) [RHS<=6]` | #16735, #16740 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16676, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16729, #16730, #16784 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16680 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16694, #16714, #16776 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16695 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.5) [RHS<=6]` | #16721 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16707, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16726, #16732, #16734, #16744, #16762 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753, #16781 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16789, #16799 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16815 `Ca <- (Al<=0.5, ID<=13, Na<=0) [RHS<=5]` | #16816, #16825, #17045, #17114, #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17116, #17192 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16824 `Ca <- (Al<=0.5, Na<=0.3, Si<=0.5) [RHS<=5]` | #17044 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16828 `Ca <- (Al<=0, Na<=1.5, Si<=1.4) [RHS<=5]` | #17148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16932 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #16830, #16853, #16917, #16943, #16992, #17019, #17079, #17137 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16831, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16901 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #16836, #16842, #16905, #16908, #16910, #16926, #17002, #17013, #17014, #17056, #17075, #17092, #17094, #17098, #17143, #17160, #17168, #17198, #17199 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #16838, #17096, #17097, #17120, #17196, #17197 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17059, #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16886, #16909, #17161, #17162, #17164, #17166 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16997 `Ca <- (Al<=1, Mg<=1.5, Na<=0.3) [RHS<=5]` | #16845, #16897, #16898, #17125, #17159 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17065 `Ca <- (K<=0.3, Si<=0, Type<=4) [RHS<=5]` | #16846, #16933, #17004, #17006, #17007, #17020 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16847 `Ca <- (Al<=0.2, Ba<=0, Si<=0) [RHS<=5]` | #16866, #17003 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16848 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Na<=0.9, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850, #16851, #16852, #16856, #16874, #16875, #16877, #16974, #16975, #16976, #16977, #16981, #17128, #17131, #17132, #17178 | condizione ridondante × 17 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #16985, #17118, #17127, #17179, #17189 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16865 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #16858 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16863, #17147 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16924 `Ca <- (Al<=0.9, K<=1.2, Mg<=1.5, Si<=0.5) [RHS<=5]` | #16869, #16870, #16906, #16925, #17106, #17177 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16871, #16872, #16883, #16884, #17015, #17016, #17017, #17107 | condizione ridondante × 8 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16873, #16878, #17172 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17089, #17187 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16903 `Ca <- (Al<=0.1, Mg<=1.5, Type<=4) [RHS<=5]` | #16885, #16947, #16998 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #16970, #16971, #17049, #17052 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16918 `Ca <- (Al<=0.8, Na<=1.5, Si<=0, Type<=0) [RHS<=5]` | #16893, #16922, #17046 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16896 `Ca <- (Al<=0.3, ID<=15, Si<=0.6, Type<=1) [RHS<=5]` | #17071, #17171, #17173 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16946, #17156 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16907 `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | #16911, #16955, #16999, #17000, #17001, #17175 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17134 `Ca <- (Al<=0.5, Ba<=0, Na<=0.4, Si<=0.7) [RHS<=5]` | #16913, #17021, #17022, #17029 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #16914, #17135 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17030, #17140 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17141 `Ca <- (Al<=0.7, Ba<=0, Na<=0.9, Si<=0.2) [RHS<=5]` | #16921, #17031 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16923, #16929, #16993, #17033, #17142 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16994, #17078 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #17037, #17038 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17032, #17155 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17080 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #16936, #16995 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17027, #17035, #17036, #17039, #17042 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16939 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #17034 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145, #17167 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #16950, #17102 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17144, #17146, #17165, #17169, #17176 | sbilanciata × 8 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959, #17115 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054, #17091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055, #17117 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17086 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #17136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17070 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.4) [RHS<=5]` | #17157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #17090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #17088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17085 `Ca <- (Al<=0.8, ID<=15, Si<=0) [RHS<=5]` | #17174 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17100 `Ca <- (ID<=15, K<=0.2, Mg<=1.5) [RHS<=5]` | #17124, #17126, #17181, #17182 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17539, #17540, #17628 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17204 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Na<=1.5) [RHS<=4]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17442, #17499, #17577 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17208 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #17370, #17429, #17533 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17365, #17431, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17213 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17323, #17328, #17617, #17619, #17649 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17512, #17557, #17560, #17609, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471, #17548 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17477 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.2) [RHS<=4]` | #17221, #17287, #17516 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17594 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #17222 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17439 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.9) [RHS<=4]` | #17223, #17437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224, #17515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17674 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.9, Type<=3) [RHS<=4]` | #17225 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17585 `Ca <- (ID<=15, K<=0.4, Na<=1, Si<=0.3) [RHS<=4]` | #17226, #17237, #17269, #17270, #17272, #17401, #17402, #17582, #17584 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17228 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17520, #17626 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396, #17503 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236, #17239, #17262, #17263, #17265, #17266, #17267, #17268, #17399, #17400, #17658 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17371, #17478, #17480, #17486, #17534 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17240 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17397, #17398 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17502 `Ca <- (Al<=0.1, ID<=11, K<=1.4, Na<=0.3) [RHS<=4]` | #17241, #17316, #17403 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17242, #17673 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17246, #17280, #17283, #17330, #17335, #17338, #17339, #17342, #17360, #17362, #17443, #17444, #17445, #17446, #17447, #17450, #17451, #17461, #17469, #17501, #17510, #17529, #17530, #17531, #17544, #17545, #17556, #17561, #17598, #17611, #17615, #17636, #17637, #17638, #17666, #17672 | condizione ridondante × 19; sbilanciata × 17 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17357, #17466 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17564 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=4]` | #17248, #17249, #17276, #17278, #17321, #17326, #17459, #17464, #17467, #17468, #17669, #17671 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17250, #17465, #17470, #17532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17325, #17337, #17358, #17543, #17555, #17563, #17654, #17668 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17416 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253, #17255, #17423, #17562, #17653 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17279, #17472, #17473 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17621 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #17257, #17424, #17426 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17376 `Ca <- (Ba<=1, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17258, #17549 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261, #17309 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17336 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.5, Type<=4) [RHS<=4]` | #17273, #17448, #17460, #17558, #17667 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17275, #17282, #17327, #17449, #17457, #17527, #17528, #17559, #17565, #17652 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17550 `Ca <- (K<=1.3, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #17281, #17511, #17551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17484 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17492 `Ca <- (K<=0.3, Na<=1.4, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17490 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17493 `Ca <- (K<=0.3, Na<=1.5, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17355 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17304, #17306 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17303 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17498, #17500 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17329, #17580, #17656 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17462 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17553, #17641, #17646, #17670 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17354 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17361, #17382, #17384, #17605, #17642, #17655 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17368 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #17475, #17591 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17546 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=4]` | #17375, #17379 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17603, #17644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17435 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #17393, #17519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17629 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.5) [RHS<=4]` | #17395 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17541, #17542 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17664 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #17411 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17623 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17418, #17622, #17639 | sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17425 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #17428, #17474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17441 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17513 `Ca <- (Al<=0.1, Ba<=0, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #17676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17590 `Ca <- (ID<=15, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=4]` | #17657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17661 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #17595, #17607 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #17680, #17996, #17999, #18000, #18397, #18398, #18639, #18723, #18724, #19011, #19014 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #18401, #18856, #18972, #19108 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681, #18632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19009 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1) [RHS<=3]` | #17682, #18381, #18630 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17686, #17706, #17769, #17770, #17771, #17776, #17777, #17959, #17975, #17995, #18293, #18298, #18301, #18302, #18303, #18304, #18307, #18308, #18309, #18473, #18508, #18512, #18585, #18592, #18708, #18711, #18712, #18716, #18718, #18859, #19032, #19104, #19111, #19112 | condizione ridondante × 35 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17685, #17707, #17712, #17713, #17773, #17774, #17775, #17986, #17990, #17992, #17994, #18286, #18292, #18299, #18300, #18492, #18493, #18495, #18496, #18503, #18504, #18588, #18591, #18650, #18696, #18700, #18705, #18706, #18707, #18715, #18760, #18762, #18763, #18764, #18861, #18863, #18957 | condizione ridondante × 37 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #17687, #17963, #18490, #18753, #18857, #19110 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18773 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18316 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #17783, #17788, #18012, #18028, #18029, #18213, #18241, #18242, #18244, #18329, #18514, #18687, #19042, #19122 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18009, #18269, #18353, #18415, #18456, #18730, #18866, #18943, #18996, #19086 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #17918, #18257, #18453, #18688, #18981, #19080, #19081 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17696 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.8, Na<=0.2) [RHS<=3]` | #17701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17697, #17703, #17721, #18216, #18276, #18344, #18410, #18546, #18780 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17698 `Ca <- (Al<=1.4, Ba<=0, Mg<=1.5, Na<=0) [RHS<=3]` | #17955, #18550, #18994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17699 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #18070, #18099, #18210, #18565, #18793 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17700, #18270, #18271, #18272, #18337, #18602, #18674, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18944, #18945, #18950, #19052, #19053, #19054, #19082 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18406, #18417, #18567 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #18481, #18726, #18891 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18295, #18296, #18491, #18502, #18589, #18701, #18702, #18704, #18858 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #17714, #18476, #18494, #18761, #18887 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17876, #18607, #18997 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17914, #17917, #18150, #18249, #18971, #18978, #18982, #18998, #19089, #19090 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #17793, #17794, #18077, #18173, #18184, #18955, #18976, #18980, #18983, #18989, #18990, #18991 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17779 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #17720, #18228, #18356, #18573 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18660 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #17724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #17725, #18161, #18163 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17726, #17835, #18002, #18380, #18666, #19021 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17727, #18364, #18505, #19095 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17728 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Na<=0.4, Si<=0.5) [RHS<=3]` | #18162, #18382, #18727 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #17729, #17732, #17755, #17839, #18159, #18369, #19027 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17730, #17741, #17847, #19015 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19024 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Si<=0.3) [RHS<=3]` | #17731, #17838, #18368, #18390 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17733, #17840, #18157, #18283, #18285, #19003 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #17852, #17854, #17855, #17856, #18006, #18670, #18871, #18881, #19098 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18721 `Ca <- (Al<=0.5, ID<=15, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17857, #17858, #17859, #18664, #18667, #18672, #19007, #19022, #19030, #19031 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17737, #17753, #17849, #18004, #18373, #18383, #18384, #18668, #19100 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #17738, #18007, #18374, #18400, #18671, #19013 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #17848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17740, #17846, #18377, #18378, #18665, #19019 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17742, #17743, #17850, #17851, #17853, #18880, #19101 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #18849 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18155, #18284, #18311, #18372, #18386, #18387, #18728 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18313, #18370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17756, #18263, #18488, #18889, #19102 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #17974, #19004, #19033, #19113 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18243 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Si<=1.5) [RHS<=3]` | #17760, #17899, #17901 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #17761, #17877, #18080, #18081, #18604, #18952, #19000 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17763, #17768, #17880, #17908, #17909 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17764 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #18234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18358 `Ca <- (Al<=0.1, K<=0, Si<=1.5, Type<=0) [RHS<=3]` | #17765, #17894 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17766, #17893, #17895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17898, #17900 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #18291, #18501, #18586, #18703, #18709 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #18579, #18969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18238, #18239 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17784, #17789, #18577, #19124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17785, #17812, #17814, #18167, #18174, #18463, #18464, #19035 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786, #18518 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18258 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.5, Si<=0.6) [RHS<=3]` | #17787, #18515, #18521 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17791 `Ca <- (Ba<=0, ID<=4, Si<=0.2) [RHS<=3]` | #18262, #18479 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17941, #17958, #18046, #18168, #18433, #18435, #18459, #18460, #18553, #18689, #18917, #18921, #18922, #18926, #19118, #19128, #19131, #19132 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #17796, #18049, #18108, #18170, #18457, #18458, #18621, #18623, #18624, #18625, #18627, #18678, #18683, #18684, #18693, #18811, #18910, #19038, #19121 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17797, #17798, #17811, #17825, #17829, #17831, #17832, #17833, #17923, #17924, #17930, #17936, #17938, #17939, #18095, #18103, #18104, #18127, #18134, #18143, #18172, #18181, #18185, #18430, #18431, #18437, #18441, #18551, #18552, #18682, #18893, #18894, #18895, #18899, #18907, #18911, #18912, #18919, #19034, #19039 | condizione ridondante × 37; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17806, #17935, #18031, #18040, #18044, #18064, #18113, #18114, #18803, #18819 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18217 `Ca <- (Al<=0.6, Ba<=1, Mg<=0.3, Na<=1.3, Type<=2) [RHS<=3]` | #17800, #17929, #18197, #18212, #18795, #18796, #18896, #18897, #18898, #18903 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062, #18412 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #17802, #17824, #17952, #18192, #18194, #18549, #18557, #18566, #18900, #18961 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #17804, #17937, #18021, #18030, #18052, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18130, #18153, #18436, #18810, #18812, #18840, #18928 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805, #17926, #18148, #18149, #18447, #18461, #18814 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19120 `Ca <- (Al<=0.5, K<=0.5, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=3]` | #17807, #18041, #18071, #18135, #18136, #18142, #18147, #18151, #18198, #18622, #18686, #18770, #18791, #18904, #18962, #19134 | sbilanciata × 13; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #17819, #17820, #18061, #18110, #18144, #18405, #18411, #18426, #18427, #18428, #18438, #18439, #18555, #18556, #18820, #18832, #18915, #18924 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17809, #17822, #18057, #18124, #18125, #18920 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17810, #17821, #17940, #18195, #18333, #18767, #18901 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17813, #17815, #17816, #18137, #18178, #18179, #18250, #18254, #19001 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18599, #18648 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18350 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #17827, #17828, #18274, #19058 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17830, #17932, #17942, #17943, #18115, #18209, #18346, #18424, #18425, #18432, #18547, #18559, #18560, #18790 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18026 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=3]` | #17834, #18018, #18019, #18090, #18096, #18097, #18101 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17842, #17844, #17860 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18160, #18281, #18282, #18635, #19067 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #18219 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19073 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.3, Si<=0.3) [RHS<=3]` | #17864, #18221 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18235 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18975 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #17866, #18933 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18608, #18618 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17888 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17875 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17879, #17897 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17881, #18231, #18422, #18868 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17882 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887, #18522 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18230, #18609, #18610 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18218 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #17892, #18225, #18264, #18593 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17903, #18236 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18617 `Ca <- (K<=0.1, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17911, #18606 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #18138, #18166, #18180, #18252, #18255, #18835, #18985, #19074 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17916 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0) [RHS<=3]` | #18418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17919, #17945, #17956, #18048, #18083, #18084, #18085, #18086, #18087, #18089, #18091, #18092, #18093, #18098, #18429, #18527, #18541, #18543, #18554, #18805 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18169 `Ca <- (K<=0.2, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18036, #18037, #18050, #18051, #18065, #18066, #18072, #18105, #18106, #18123, #18131, #18132, #18133, #18152, #18736, #18751, #18769, #18788, #18789, #18809, #18821, #18841, #18842, #19119, #19127 | condizione ridondante × 25; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #17922, #18038, #18129, #18175, #18733, #19126 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17925, #17927, #17951, #18444, #18690, #19130 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #17928, #18111, #18524, #18525, #18526, #18528, #18529, #18530, #18536, #18539, #18540, #18548 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047, #18128 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18032 `Ca <- (Al<=1.3, K<=0.9, Mg<=1.5, Na<=1, Si<=0.8) [RHS<=3]` | #17946, #17947, #18045, #18183, #18187 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17948 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.4) [RHS<=3]` | #18060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #17954, #18069, #18141, #18445, #18446, #18564, #18844, #18923, #18927 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18830 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17950, #18248, #18404, #18440, #18519 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #17953, #18068, #18542, #18544, #18843, #18918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #17961, #18852, #18885 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17962 `Ca <- (ID<=13, K<=0.2, Na<=0.1, Type<=1) [RHS<=3]` | #18499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19105 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #17964, #18467, #18498 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985, #19002, #19005, #19069, #19070 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18470 `Ca <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=3]` | #17971, #17973, #18305, #18471, #18584 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #18500 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18511 `Ca <- (ID<=15, K<=0.5, Mg<=0.3, Na<=1.3) [RHS<=3]` | #17980, #17981, #17984, #18506, #18507, #18713, #18860, #18864, #18865 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17982 `Ca <- (Al<=1.4, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=3]` | #18288, #18289, #18710, #19071 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17983 `Ca <- (Al<=1.2, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=3]` | #18587, #18649 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #17988, #18280, #18509, #18510, #18590, #18717, #18862, #19068 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #17991, #18399, #18474, #18633, #18877, #19109 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17997, #18376, #19006 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18005, #18669, #19023, #19026, #19028 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18011, #18203, #18535, #18537, #18620, #18685, #18908, #18964, #18966, #18979, #19047, #19050, #19115 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18014 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18013, #18024 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18022, #18027, #18190, #18626, #18792 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18035, #18196, #18200, #18201, #18207, #18328, #18681, #18768, #18902, #18905, #18913, #19046, #19064 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19094 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=3]` | #18033, #18075, #18318, #18538, #18916, #18947, #18949 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18042, #18545, #18914, #19129 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #18039, #18043, #18102, #18802 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #18058, #18116, #18140, #18846 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18059 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=3]` | #18074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18067, #18925 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18073, #18785 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18407 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #18076, #18355, #18531, #18532, #18533, #18801, #19066 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #18078, #18336, #18938, #18939, #18942, #18948, #18977, #19116, #19123 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18120, #18121, #18122, #18348, #18558, #18845, #18935, #18992, #19087, #19088 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18107, #18188, #18208, #18676, #18692, #18787, #18932, #18956, #18984, #19114 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #18112, #18118, #18182, #18211, #18794, #18798 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #18434 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18833 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.1) [RHS<=3]` | #18139, #18146, #18253, #18836 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18215, #18462, #19044, #19065, #19125 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18191, #18199, #18204, #18206, #18322, #18679, #18765, #18771, #18772, #18800, #18906, #18909, #18958, #18963, #18965, #18967, #18968, #19045, #19048, #19051, #19062, #19117 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18652, #18691, #18784, #18959, #18960 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18205, #18214, #18317, #18347, #19043, #19063 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18267 `Ca <- (Ba<=0, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18220, #18594 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18222, #18265, #18595, #18613, #18808, #18993, #19091 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18229 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #18659 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18807 `Ca <- (K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=3]` | #18240, #18256 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18247 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.5, Si<=0.3) [RHS<=3]` | #18517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18260 `Ca <- (K<=0, Na<=1.5, Si<=0) [RHS<=3]` | #18465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578, #18655 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18268 `Ca <- (Ba<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18612, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18275, #18351, #18352 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18277, #18278, #18340, #18342 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18279, #18747 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18287 `Ca <- (ID<=15, K<=1.5, Mg<=1.5, Na<=0.1, Si<=1.4) [RHS<=3]` | #18699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18310, #18472, #19103 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18335, #18779, #19041 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18326, #19055, #19056, #19057 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18354 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #18331, #18774, #18799 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18748 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.6, Type<=3) [RHS<=3]` | #18345, #18745, #18746, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #18371, #18385, #18388, #18389 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391, #18729 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18393 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18449, #18937 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18645, #18888, #19029 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18642, #18883 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18520 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #18513, #18523, #18677 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695, #19012 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18603, #18988 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18641, #18647, #18870 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18874 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #18638, #18878 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18643 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=1.4) [RHS<=3]` | #19025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #19072, #19083 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18890 `Ca <- (ID<=12, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=3]` | #19097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19135 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #19136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19140, #19278, #19283, #19331, #19332, #19333, #19335, #19398, #19434, #19436, #19707, #19718, #19736, #19762, #19765, #19899, #20391, #20473, #20482, #20490, #20492, #20619, #20635, #20822, #20827, #20877, #20882, #20883, #20887, #20954, #20958, #20996, #21047, #21048, #21052, #21077, #21086, #21148, #21153, #21275, #21351, #21352, #21353, #21395, #21403, #21511 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #19141 `Ca <- (Al<=0.1, ID<=15, Na<=0) [RHS<=2]` | #19279, #19425, #19648, #20004, #20412, #20787, #20839, #20889, #20948, #21042, #21330, #21446, #21490 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19654, #19747, #20168, #20931, #21268, #21398 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415, #19733 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #19154, #19403, #19738, #20606, #20957 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19148 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.9, Type<=1) [RHS<=2]` | #19429, #19720 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19149, #19153, #19157, #19158, #19196, #19238, #19336, #19618, #19621, #19659, #19660, #19675, #19726, #19728, #20417, #20419, #20440, #20449, #20782, #20783, #20989, #20990, #21173, #21284, #21329, #21459, #21460, #21468 | condizione ridondante × 24; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19151, #19205, #19711, #21379 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21385 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19155, #19636, #21039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19156, #19416, #19437 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19159, #19219, #19227, #19305, #20469, #20791, #20812, #20818, #21024, #21043, #21044, #21045, #21089, #21090, #21095, #21160, #21302 | sbilanciata × 14; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19705, #20450, #21522 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19162, #19235, #20793 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #19236, #19602, #20444, #21419 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19717, #19725, #19727, #19730, #19732, #19734, #19735, #21386, #21388, #21521 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19165, #19168, #19232, #19237, #19241, #19250, #19252, #19255, #19258, #19259, #19260, #19287, #19288, #19291, #19292, #19293, #19307, #19311, #19312, #19315, #19603, #19604, #19664, #19670, #19676, #19677, #19679, #19681, #19682, #19689, #19691, #19693, #19696, #19697, #19698, #19700, #19701, #19702, #19703, #21285, #21288, #21292, #21293, #21294, #21296, #21299, #21300, #21306 | condizione ridondante × 46; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19167, #19170, #19242, #19244, #19245, #19246, #19247, #19248, #19253, #19257, #19289, #19294, #19296, #19297, #19298, #19299, #19303, #19308, #19309, #19313, #19316, #19319, #19320, #19605, #19606, #19607, #19608, #19610, #19612, #19613, #19678, #19683, #19684, #19685, #19686, #19687, #19699, #20390, #20454, #20460, #20463, #20465, #20467, #21295, #21297 | condizione ridondante × 38; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19169 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19240, #19256, #19314, #19680, #19690, #21003 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19171 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20446, #20815 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19663, #20816 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20472 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=1.4, Si<=0.3) [RHS<=2]` | #19178, #20470 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19251, #19295, #20459, #20800, #21016, #21164 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19183, #20523, #20528, #20570, #21430 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20056, #20057, #20058, #20343, #20721, #21131 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19187, #20345, #20381, #20386, #20387, #20504, #20507, #20761, #20771, #20836, #21134, #21316, #21321, #21325, #21481, #21495, #21537 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #19473, #19514, #19545, #19790, #19879, #19993, #20342, #20415, #20561, #20751, #20928, #21493 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #20330, #21348, #21444 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19192, #19493, #19544, #19846, #19910, #20294, #20335, #20508, #20590, #20616, #20620, #20764, #20929, #21071, #21322, #21323, #21499 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21327 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #19193, #19465, #19492, #19515, #19552, #19880, #19905, #19981, #19982, #19996, #20341, #20351, #20352, #20513, #20562, #20571, #20576, #20582, #20927, #21098, #21133, #21144, #21328 | condizione ridondante × 18; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19194, #19229, #19230, #19231, #19334, #19745, #20181, #20183, #20598, #20599, #20600, #20601, #20603, #20604, #20605, #20901, #20902, #21053, #21175, #21176, #21177, #21331, #21383 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19197, #19261, #19262, #20794, #21083, #21376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19201, #19285, #19706, #21414, #21423, #21559, #21563 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19202, #19233, #21518 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19204 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19714, #21519 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19206, #19704, #20425, #21380 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19215 `Ca <- (ID<=12, K<=1.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19207, #19216, #19317, #19665, #20780, #20801, #20913, #20985, #20997, #20999, #21017, #21085, #21087, #21165, #21179 | sbilanciata × 9; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20838 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #20369, #20888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21075 `Ca <- (Ba<=1, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19210, #19214, #20788, #20795, #20992, #21009, #21010, #21076, #21084 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19284, #19614, #19617, #19623, #19655, #19740, #19741, #19742, #20422, #20448, #20501, #20547, #20633, #20634, #20814, #20879, #20912, #20933, #20993, #21056, #21073, #21391, #21413, #21418, #21422, #21558, #21560, #21562 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #19638, #20640, #20650, #20652, #20807, #20811, #21006, #21028, #21078, #21167 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19223, #20899, #21035, #21094 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19217, #19290, #19628, #20455, #20784, #20994, #20998, #21007, #21074, #21081, #21462 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19220 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #19222, #19300, #19318, #19639, #19688, #20808, #20809, #21029, #21030, #21032, #21034, #21168, #21298 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19224, #20799, #21015, #21023, #21163, #21170 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19225, #19445, #19724, #20176, #20178, #20179, #20943, #20947, #20961, #21036, #21303 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19226 `Ca <- (ID<=13, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #20462, #20475, #20817, #21041, #21096 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19228, #20797, #21012, #21014, #21025, #21026, #21093 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234, #19669, #19672, #19674, #20451, #21289 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19249, #20810, #21031, #21169 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19254, #19310, #20170, #20453, #20456, #20457, #20607, #20785, #20995, #21465, #21471 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19263 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #19328, #19575, #19591, #20569, #20844, #20910 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20111 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20394, #20443 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #19271, #19564, #19581, #20821, #20830, #20904, #20905, #20911 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19565 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #19272, #19566, #20906 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19569 `Ca <- (Al<=0.4, K<=0, Na<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #19273, #19274, #19568, #19761 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #19275, #19658, #20854 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19276, #19408, #20532 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19277, #19397, #19407, #20167, #20529, #20531, #20537, #20960, #21509 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280, #20786 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19286, #19666, #19667, #20437, #20781, #21000, #21178, #21286, #21287, #21290, #21309 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19301, #19302, #19609 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19304, #19611, #20418, #20420, #20421, #20426, #20427, #20429, #20430, #20431, #20433, #20464, #20804, #21027, #21301 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #21307 `Ca <- (Ba<=0, ID<=15, K<=0.9, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19306, #19694, #19695, #20628, #20629, #21304, #21305 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19322 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #19329, #20617 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #21111, #21324, #21365 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19326 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19330 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #19579, #19787, #19933, #20355, #20360, #20403, #20404, #20828, #20842, #20846, #20968 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19662, #19729, #20631, #21072 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19936 `Ca <- (Al<=0, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #19338, #19342, #19870, #20320 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19823 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19340, #19380, #20009, #20089, #20223, #20857 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20774 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Si<=0) [RHS<=2]` | #19341, #19343, #19358, #19550, #19767, #19768, #19775, #19877, #19883, #19884, #19928, #19929, #19930, #19931, #19939, #19940, #20288, #20375, #20554, #20567, #20622, #20732, #20746, #20747, #20748, #20865, #20875, #20876, #20962, #20970, #20972, #20984, #21258, #21361, #21367, #21392, #21525, #21552, #21553, #21554 | condizione ridondante × 34; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19383, #19387, #19822, #20079, #20225, #20235, #20730, #20733, #20734, #20745, #20860, #20966, #21187 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19796, #19834, #19836, #19862, #19906, #19992, #20389, #20715, #21358, #21538, #21555, #21556 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19347, #19348, #19351, #19352, #20100, #20708, #20723, #20724, #20866, #20871, #20872, #20873, #20963, #21243, #21244, #21257 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #21426 `Ca <- (Ba<=0, Mg<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19353, #19774, #19789, #19876, #20227, #20289, #20379, #20627, #20669, #20773, #20861, #20969, #20971, #20973, #20980, #21474 | condizione ridondante × 13; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20766 `Ca <- (Al<=0, Ba<=0, Mg<=1.3, Si<=1) [RHS<=2]` | #19355, #19356, #19357, #19835, #19858, #19924, #19991, #20716, #20978 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19360, #19829, #20623, #21557 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19362, #19546, #20035, #20049, #20050, #20072, #20081, #20082, #20083, #20095, #20106, #20107, #20585, #20596 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20741 `Ca <- (Al<=0.7, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=2]` | #19363, #19373, #19381, #19394, #20026, #20044, #20060, #20067, #20078, #20664, #20706, #20707, #20725, #21180, #21184, #21223, #21235 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19525 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #19364, #19507, #19526, #19532, #19548, #20052, #20085, #20087, #20713, #20742, #20744, #21183, #21231 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19365, #19366, #19367, #19499, #19500, #19522, #19753, #19755, #20019, #20022, #20023, #20045, #20103, #20326, #20333, #20346, #20660, #20662, #21455 | condizione ridondante × 19 |
| RHS=Ca, soglia 2 | #19513 `Ca <- (Ba<=0, K<=1.5, Mg<=0.4, Na<=1, Si<=0.9) [RHS<=2]` | #19368, #19369, #19370, #19372, #19488, #19491, #19557, #20099, #20591, #20595, #20743, #20756, #21233 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #19371, #19498, #20020, #20584, #20586, #21346, #21347 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19378, #19537, #19538, #19556, #19559, #19561, #20006, #20084, #20109, #20587, #20588, #20592, #21334, #21335 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19382, #19385, #20219, #20224 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19384, #20077, #20200, #20221, #20286, #20551, #20674, #20689, #20705, #20752, #21189, #21217, #21218, #21219 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19771 `Ca <- (Al<=0.3, K<=0.8, Mg<=1, Na<=1.4, Si<=0.2) [RHS<=2]` | #19386, #19780, #19782, #20012, #20025, #20212, #20729, #21191, #21221 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20673 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1.5, Si<=1) [RHS<=2]` | #19388, #20028, #20091, #20094, #20677, #20687, #20704, #21241 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19389, #20021, #20033, #20034, #20036, #20092, #20105, #20686, #21209, #21210, #21240 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20125 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #19390, #19454, #19946, #19948, #19950, #19952, #20124, #20138, #20140, #20159, #20189, #20190, #20191, #20243, #20244, #20248, #20249, #20252, #20263, #20278, #20279, #20309, #20314, #20315, #20317, #20318, #20574, #20589, #20594, #21225, #21226, #21227, #21242, #21253 | condizione ridondante × 25; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #20075 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=1.4) [RHS<=2]` | #19391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21443 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #19393, #20329, #20331, #20711, #21213, #21350, #21438 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19395, #19490, #19527, #19528, #19529, #19530, #19553, #19563, #19840, #19841, #19843, #19847, #19848, #19849, #19850, #20015, #20206, #20295, #20296, #20297, #20298, #20312, #20720, #20722, #20749, #20762, #20925, #21100, #21246, #21332, #21336 | condizione ridondante × 31 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20313, #20597, #21255, #21256 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19399 `Ca <- (Al<=1.3, ID<=15, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #20941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19400 `Ca <- (Al<=1.1, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #19413, #19440, #19692, #21004, #21308 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19402 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19739 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19404, #21470 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19405, #19708, #21520 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19409, #19410, #19411, #19412, #19671, #20428, #20435, #20945, #20946, #20950, #20956 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19414, #20944 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #20886 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20884 `Ca <- (Al<=0, ID<=15, K<=0.1, Na<=1.1) [RHS<=2]` | #19418, #19420, #19442, #19443, #20439, #20896, #21399 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19421 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #20951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19423 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #19424, #20438, #20608, #20955 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20171, #20949 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19428, #19715, #21260 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21274 `Ca <- (ID<=13, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19431, #20164, #21261, #21400, #21409 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19432 `Ca <- (Al<=0.1, ID<=9, K<=1.5, Na<=0.5, Si<=0.5) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20173, #20484, #20609, #20940, #21508 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20434, #20897 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441, #19743, #21402 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19444, #19651, #19673, #20177, #20645, #20789, #20819, #21265, #21291 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19449, #19486, #19941, #19979, #20120, #20160 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19452, #19475, #19478, #19921, #19956, #19960, #19961, #19980, #20130, #20146, #20150, #20327, #20917, #21062, #21136, #21313 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19920, #19967, #20121, #20123, #20188 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19455 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #19512, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19457 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.7, Si<=1.3, Type<=2) [RHS<=2]` | #19462, #19889, #20334, #20336, #20575, #20727, #20920, #21118, #21201, #21222, #21339, #21344, #21437 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19459, #19469, #19521, #20068, #20069, #20070, #20681, #20709, #21182, #21194, #21195, #21196, #21197, #21198, #21199, #21200, #21203, #21204, #21249 | condizione ridondante × 14; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #19461, #19476, #19477, #19479, #20338, #21122, #21138, #21251, #21252, #21254 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19463, #19480, #19510, #19554, #19562, #19890, #20259, #20563, #20726, #20919, #21114, #21236, #21450 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19495, #19551, #19837, #19881, #19900, #20055, #20080, #20578, #20579, #20755, #21237, #21238 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20557 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #19468, #19485, #19504, #19584, #19590, #19807, #19878, #19994, #20128, #20840, #21147, #21149, #21488, #21489, #21491 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19949, #20153 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19481 `Ca <- (Ba<=0, Mg<=0.1, Na<=1, Si<=1.4, Type<=1) [RHS<=2]` | #20098, #20108, #20337, #20593, #20922, #21340, #21342, #21343, #21345, #21439 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19542 `Ca <- (Ba<=0, K<=1.5, Mg<=0.7, Na<=0.7, Si<=0.4) [RHS<=2]` | #19482, #19487, #19547, #20040, #20739 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19483, #21070 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19497, #19816, #19885, #20196, #20209, #21103 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19505 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.4, Si<=1.5) [RHS<=2]` | #19895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #19506, #20104, #20583 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20737 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.4) [RHS<=2]` | #19508, #20047 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19555, #19791, #19793, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20410 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19516, #19533, #20923, #21112 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19517, #21333, #21337, #21341, #21436, #21451 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20703, #20926, #21125 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19523, #20005, #20668, #20678, #20753, #20852, #20981, #21224 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19558, #20700, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #20344, #21132, #21449 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19773, #19781, #19828, #19856, #19859, #19865, #19866, #19867, #19882, #20302, #21530, #21540 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19896, #19897, #19898, #19901, #20093, #20270, #20304, #20736, #20740 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #20086, #20738, #20757, #21234 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20385 `Ca <- (Al<=0.8, K<=0, Mg<=1.4, Si<=0.1) [RHS<=2]` | #19549, #20383 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19560, #19998, #20413, #20519, #20549, #20688, #21457, #21475 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20392 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #19567, #19573, #19764, #19776, #20376, #20843, #20908, #21531 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19571, #19572, #19576, #20358, #20364, #20841 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19582 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.6, Type<=0) [RHS<=2]` | #19587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19589 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20832 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #19597 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19599 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19600, #21541 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19649, #19661, #20474, #20991 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #20986, #20987, #20988 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #19731, #21005, #21387, #21469 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #21021, #21461 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #20798, #21013, #21020, #21162 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19630, #21088 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20796, #21011, #21161 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20803, #21019, #21166, #21463 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #21040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #20802, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21397 `Ca <- (Al<=0.1, ID<=4, K<=1.5, Si<=0.5) [RHS<=2]` | #19650, #19716, #19719, #20494, #20939, #21390 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894, #20898 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21420 `Ca <- (Ba<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #19653, #19709, #19710, #21174, #21561 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21415 `Ca <- (Al<=0.8, ID<=3, K<=0, Si<=0.9) [RHS<=2]` | #19656, #20934, #20935, #21417 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19657, #19824 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19712, #21370 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713, #21407 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19721 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19723, #21411 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19752 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.4, Si<=1.5) [RHS<=2]` | #19999, #20332, #20659, #20666, #20676, #21181 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #19758, #20001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19756, #20825, #21478, #21497 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19757, #20695 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20097, #20260, #20702 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19760, #20003, #21135 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19763, #20503, #20517 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19819 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19769, #19820, #19821, #19863, #20204, #20222, #20226 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19801, #19803, #20236, #20371, #21190 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19772, #19788, #20231, #20232, #20233, #20234, #21192, #21529 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19873, #19874, #20010, #20201, #20202, #20205, #20283, #20284, #20285, #20287, #20291, #20293, #20300, #21205 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #19778, #19861, #20011, #20066, #20292, #20301, #20859, #20868, #20964, #20977, #21193, #21526, #21534 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19798, #20218, #20692 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19800, #20230, #20694, #20697, #21220 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19802 `Ca <- (Al<=1.1, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19893, #20657, #20696, #20698 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20658 `Ca <- (Al<=1.5, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19808, #20656, #20758 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19810, #19811, #19813, #19830, #19832, #19888, #19891, #20216, #20261, #20262, #20271, #20272, #20274, #20275, #20685, #20754, #21208 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #21245 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19814, #19923, #19965, #20198, #20258 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19815, #20197, #20199, #20273 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #19818, #20016, #20017, #20305 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20031, #20863, #20975, #21527 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #19964, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19838, #19854, #20207, #20208, #20210, #20303 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20718 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.3, Si<=1.5) [RHS<=2]` | #19839, #21248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215, #20719, #21212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19904, #19966, #20306, #21186 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19857, #20220, #20228, #20229, #21188, #21216 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19868, #20268, #20350, #20701 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19927 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.5, Si<=1.2, Type<=3) [RHS<=2]` | #19903, #20760 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19907, #20826, #20833, #21496 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485, #21494 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21484 `Ca <- (Al<=0.1, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=2]` | #19912, #19968, #19969, #19970, #20321 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19937 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19913, #19995 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #20131, #20142, #20144 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21121 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #19926, #20328, #21099 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19932, #19978, #20340, #20514, #21318, #21448 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19934, #20731, #20967 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #19935, #19955, #20054 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19959 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Si<=1.2, Type<=0) [RHS<=2]` | #19947, #19951, #19953, #19958, #20237, #20246, #20251, #20256, #20257, #20308, #21185 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19954 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #19984, #20307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19973 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=2]` | #20157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20154 `Ca <- (K<=0.4, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19977, #20152 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #20555, #21146, #21476 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19997 `Ca <- (Al<=0.9, Ba<=2, K<=1.3, Mg<=0, Na<=0.4, Si<=0.4) [RHS<=2]` | #20186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20002 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20000, #21214 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20008 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #20007, #20855, #20856, #20867 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20013, #20869 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20029 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #20076, #21211, #21250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20038, #20042 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #20051, #20062, #20088, #20096, #20101, #20102, #21432 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20979, #20983 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21239 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #20071, #20090 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21453 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20073 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21454 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #20074 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20395 `Ca <- (Fe<=0, ID<=1, K<=1.3, Na<=0.7, Si<=1.1) [RHS<=2]` | #20110, #20114, #20116, #20779 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20132, #20134, #20137, #20185, #20192, #20193, #20323, #20324, #20621, #20625, #20626, #20851, #21356, #21366, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20122, #20143, #20145, #20147, #20148, #20149, #20151, #20155, #20156, #20162, #20187, #20253, #20254, #20264, #20265, #20266, #20310, #20311, #20316, #21120, #21124, #21127, #21140, #21228 | condizione ridondante × 24 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20133, #20161, #20240, #20242, #20280, #20281, #20282, #21130 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20139 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #20141, #20319, #21116 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #20158, #20362, #20405, #20556, #20831, #20907, #21145, #21151, #21152, #21498 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #21067, #21126, #21139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20165 `Ca <- (ID<=12, K<=0.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #20169, #20534, #20535 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20172, #20530, #20533, #20543, #20544 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20174 `Ca <- (ID<=12, K<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #20542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20194, #20239, #20667, #21524 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20728 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3, Si<=1.4) [RHS<=2]` | #20238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20245, #20247, #20277 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #20290, #20982 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21123, #21137 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20670 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Si<=1.5) [RHS<=2]` | #20347, #20672, #21456 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #20377, #21528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20378, #20965 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20396, #20602, #21505 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20408, #21434 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21113, #21338, #21440, #21441 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21442, #21445, #21447 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20432, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #20436, #21082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20481 `Ca <- (Al<=0.2, K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #21492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #20483, #21282, #21507, #21512 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #20500, #20891, #21412 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21452 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20512, #20924, #21101, #21102, #21104, #21105, #21106, #21119 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #20777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20805 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649, #20806, #21091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21097 `Ca <- (Al<=0.8, K<=1.3, Mg<=0, Na<=0.4, Type<=2) [RHS<=2]` | #20665, #20675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #20683 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #20759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20710 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #21229 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #21202 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21092 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20813, #21033 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20837 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.1) [RHS<=2]` | #20878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #20849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20895 `Ca <- (Al<=0.1, ID<=8, K<=0, Na<=1.5) [RHS<=2]` | #20900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #20916, #21311 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20936 `Ca <- (ID<=4, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #21424 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21018 `Ca <- (Al<=0.2, ID<=10, K<=0.4, Mg<=1.5, Na<=1) [RHS<=2]` | #21022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21063, #21128 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #21107 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #21433, #21435 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21232 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Na<=1.5, Si<=0.6, Type<=4) [RHS<=2]` | #21349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #21280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21564 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #21565, #21566, #21569, #21571, #21572, #21594, #21597, #21598, #21599, #21600, #21601, #21603, #21605, #21606, #21608, #21609, #21610, #21620, #21646, #21659, #21671, #21677, #21710, #21711, #21732, #21734, #21735, #21751, #21757, #21758, #21767, #21792, #21793, #21797, #21838, #21857, #21861, #21865, #21871, #21909, #21910, #21911, #21912, #21913, #21914, #21917, #21928, #21933, #21936, #21942, #21943, #21947, #21948, #21949, #21950, #22022, #22027, #22032, #22097, #22099, #22101, #22102, #22109, #22149, #22161, #22164, #22172, #22173, #22181, #22189, #22193, #22201, #22234, #22241, #22260, #22262, #22263, #22275, #22285, #22314, #22315, #22327, #22335, #22377, #22379, #22390, #22488, #22494, #22507, #22520, #22592, #22692, #22936, #22965, #22968, #22993, #22998, #23009, #23010, #23032, #23033, #23034, #23043, #23047, #23062, #23070, #23076, #23090, #23103, #23127, #23128, #23130, #23137, #23138, #23139, #23150, #23166, #23172, #23188, #23189, #23204, #23205, #23224, #23250, #23272, #23275, #23276, #23277, #23289, #23296, #23297, #23298, #23301, #23351, #23352, #23353, #23381, #23386, #23422, #23427, #23436, #23440, #23448, #23460, #23478, #23482, #23483, #23484, #23485, #23486, #23509, #23571, #23573, #23580, #23583, #23584, #23590, #23592, #23603, #23605, #23634, #23680, #23698, #23705, #23710, #23717, #23724, #23725, #23735, #23782, #23783, #23804 | condizione ridondante × 162; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #23151 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #21567, #21788, #21868, #21896, #22690, #22933, #23252, #23292, #23302, #23303, #23768, #23779, #23780 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #22608, #22629, #22639, #23207, #23222, #23560, #23633, #23759, #23760 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #22414, #23197, #23221, #23244, #23551, #23758, #23786 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #22130 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21841, #22131 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #23126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #21790, #21904, #22065, #23048 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #22066 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21582, #21806, #21839, #21843, #22079, #22243, #23055, #23686 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21618, #21844 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21708, #22242 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21848 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #21616, #22070 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22991 `Ca <- (ID<=15, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #21591, #21622, #22990, #23059, #23061, #23092 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21593, #21780, #22226, #22233 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21595, #21846, #22980, #22981, #23063 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21602 `Ca <- (Al<=0.2, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21847, #23111 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23042 `Ca <- (Ba<=1, ID<=6, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21604, #21624, #21744, #22184, #22996, #23075, #23088 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21607 `Ca <- (Al<=0.3, ID<=15, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #23057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23178 `Ca <- (ID<=3, K<=1.3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21611, #21702, #21798, #21799, #22074, #22104, #22107, #22987, #23065, #23068, #23181, #23185, #23281, #23462, #23489, #23582, #23585 | condizione ridondante × 9; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #21612, #21643, #21644, #21647, #21648, #21649, #21676, #21782, #21783, #21862, #21864, #22103, #22105, #22236, #22323, #22971, #22984, #22988, #22989, #22995, #23021, #23022, #23045, #23053, #23056, #23072, #23073, #23074, #23186, #23274, #23287, #23429, #23431, #23442, #23444, #23457, #23461, #23587, #23589, #23600, #23623, #23624, #23679, #23684 | condizione ridondante × 44 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #21752, #21835, #22174, #22190, #23599 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #21850, #23049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851, #23050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21625, #21626, #22985 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23125 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #21623 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21907, #22261, #22290 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23697 `Ca <- (Al<=0.1, ID<=3, K<=1.3, Si<=0.9) [RHS<=1]` | #21631, #21670, #21945, #22267, #23379 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21919, #21923, #21964, #22344, #23500, #23709 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21642, #21955, #21962, #22137, #22345, #22371, #23512, #23726 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21637, #21704, #21905, #21906, #22134, #22135, #22139, #22244, #22343, #23418, #23423, #23425, #23514, #23640 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21946, #23038 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22301, #22331 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21652 `Ca <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1]` | #21683, #23493 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #23494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22292 `Ca <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21654, #22273, #22348, #23374 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22269 `Ca <- (Al<=0.1, ID<=9, K<=1.3, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21655, #22300, #22336 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #21656, #21657, #21665, #22271, #22272, #22281, #22333, #22337, #22349 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22274 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21658, #21764, #21768, #22122, #22213, #22246, #22309 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675, #21685, #22276, #22279 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21662 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21661, #22354, #23367, #23496 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #22277, #23002, #23054 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21664 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21715, #21766, #22142, #22278, #22280, #22322 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #22350, #22353, #22355, #22357, #22358, #23366, #23368, #23370, #23497, #23498, #23499, #23501, #23508 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21668, #21938, #22330 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21669 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21826, #22283, #22297, #22356, #23158, #23419 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21673, #22299, #22304 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21674 `Ca <- (Al<=0, Ba<=0, ID<=9, Mg<=0.9, Si<=1.5) [RHS<=1]` | #21687, #21688, #21714, #22141, #22156, #22159, #22282, #22305, #22338, #22339, #22340, #23153, #23270, #23417 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21679, #21689, #21692, #21706, #21794, #21965, #21966, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23026, #23089, #23180, #23187, #23273, #23286, #23356, #23382, #23428, #23443, #23447, #23463, #23465, #23574, #23688, #23693, #23694, #23713, #23723, #23730, #23876, #23879, #23880, #23881 | condizione ridondante × 32; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #21762, #21765, #22210, #22312, #23014, #23084 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21681 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #22326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21712, #22364, #23375, #23495, #23678 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21690, #21697, #21705, #22140, #22266, #22287, #23184, #23426, #23438, #23439, #23464, #23491, #23513, #23586, #23641, #23674 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #21691, #21958, #22129, #22774, #23572, #23702 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21739, #21814, #21815, #21822, #21830, #22063, #22163, #22237, #22239, #22957, #23162, #23163, #23421, #23516, #23672 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21696, #21701, #21737, #21738, #21759, #21801, #21827, #22089, #22205, #23011, #23024, #23082, #23174, #23183, #23435 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #21736, #22773, #22983, #22999, #23023, #23025, #23171, #23176, #23177, #23575 | condizione ridondante × 8; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21703, #22108, #23282, #23359, #23445, #23446, #23487 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22961 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.9) [RHS<=1]` | #21707, #22725, #22726, #22778, #22932, #22962, #22963, #22966, #23148, #23149, #23268, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23067 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #21713, #21733, #21863, #22171, #22319, #22332, #22982, #23169, #23456, #23621 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23284 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #21716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719, #22250 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21820 `Ca <- (ID<=15, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #21721, #22223, #23598 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21728 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.1) [RHS<=1]` | #21722, #21727, #21729, #21730, #23157, #23646, #23647, #23677 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #22153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21724, #21725, #21726, #21781, #23304 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #21740, #23505, #23877, #23878 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21742, #22178, #22196 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756, #22183, #22200, #23081 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21745, #23280, #23283, #23360, #23458 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #21746, #21760, #22177, #22206 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22175 `Ca <- (Al<=0.3, ID<=15, K<=1.3, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #21747, #22160 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #22093, #22187 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750, #22188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753, #21755, #22195, #22197, #23029, #23078, #23080 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23027 `Ca <- (ID<=6, K<=1.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754, #22072, #23079 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21769 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22997 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21771, #21819, #21831, #22086, #22222, #22238 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #21773, #21779, #22154, #22155, #22157, #22158, #22229 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #21774, #22208, #22212, #22230 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #21776, #22231, #22232 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23441 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #21777, #22235, #23437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #21778, #22198, #23013, #23085, #23616 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785, #22041 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #21786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #21787, #21789, #22044, #22045, #22052, #22053, #22257, #22633, #22816 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21791, #21944, #22308, #23722 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23064 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800, #22064 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #21802, #22128, #22293, #22972 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #21803, #22073, #22077, #22151 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21836, #23653 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21805 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21825, #21829, #22078, #22081, #22084, #22088, #22958, #23164, #23685 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #22080, #22216, #22977, #23152, #23687 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22117 `Ca <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #21809, #22127, #22138, #22249, #22265, #22296, #22321, #22979, #23018, #23492, #23610, #23660, #23671 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22082 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #21810, #22083, #22220 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #21811, #21812, #21813, #21818, #22069, #22359, #22361, #22362, #22363, #23371, #23376, #23506, #23650, #23874 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #22165 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #21821, #22199, #22219 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21823 `Ca <- (ID<=15, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #23642, #23675, #23676 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23001 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #21824, #22087, #23608, #23613 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21834 `Ca <- (ID<=11, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23161 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21842 `Ca <- (Al<=0.2, ID<=13, Mg<=1.5, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21845 `Ca <- (Al<=0.7, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22068, #22955, #23593 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21852 `Ca <- (Al<=0.2, ID<=7, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21853 `Ca <- (Al<=0.2, ID<=12, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #22255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21854 `Ca <- (Al<=0.1, K<=1.3, Na<=0, Type<=0) [RHS<=1]` | #23099, #23104, #23468, #23476 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21866, #21877, #21878, #21880, #21881, #21883, #21886, #21894, #21895, #21897, #21900, #21902, #22442, #22443, #22444, #22458, #22459, #22605, #22635, #22714, #22780, #22823, #22824, #22944, #22945, #23199, #23209, #23256, #23261, #23321, #23322, #23323, #23339, #23343, #23396, #23536, #23631, #23743, #23754, #23821, #23822 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22940 `Ca <- (Al<=1, K<=0, Mg<=1.4, Si<=0) [RHS<=1]` | #21867, #22034, #22049, #22050, #22376, #22490, #22524, #22941, #23291, #23305, #23824 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #21872, #22470, #23236 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23636 `Ca <- (Al<=0.4, Mg<=1, Si<=0, Type<=1) [RHS<=1]` | #21870, #21893, #22392, #22393, #22394, #22410, #22432, #22521, #22522, #22523, #22588, #22604, #22935, #22950, #23266, #23316, #23348, #23402, #23792, #23810, #23814, #23838, #23859, #23866 | condizione ridondante × 20; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22384, #22385, #22425, #22600, #22602, #22694, #22722 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #21885, #23312, #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22951 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #21875, #21887, #21898, #22465, #22513, #22525, #23247, #23264, #23317 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23107 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #21879, #22059, #22401, #22431, #22441, #22457, #22528, #22545, #22573, #22707, #22708, #22822, #22905, #22943, #23192, #23212, #23393, #23559, #23817, #23830 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #21882, #23344 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22924 `Ca <- (Al<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1]` | #21888, #22035, #22451, #23299 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21889 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #22421, #22617, #22789 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #21892, #22003, #22618, #22791 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22456, #22474, #22533, #22706, #22850, #22889, #23246, #23412, #23861 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21908, #21961, #21963, #22291, #22352, #23035, #23490 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21918, #21920, #21921, #21922, #21959, #21960, #22143, #23036 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23706 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #21916 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21927 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.4, Si<=0.3) [RHS<=1]` | #21930, #22136, #22347, #22967, #23510 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #21929, #22240, #23017 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21931 `Ca <- (Al<=0.1, ID<=11, K<=0, Na<=0.4, Si<=1.5) [RHS<=1]` | #21932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21934 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #21939, #23113 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21935 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #21937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22286 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #21940, #23424, #23511 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #21941, #22113, #22324, #22325, #22369, #22370, #23576, #23696, #23720, #23882 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23140 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #21953, #23129, #23141, #23800 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23385 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #21967, #23731 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22596 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=1]` | #21969, #21970, #21972, #22004, #22593, #22603, #22693 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #21971, #22389, #23315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21973, #21975, #22606, #22645, #22701, #23223, #23539 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #21984, #21996, #22628, #22642, #22678, #22713 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22691 `Ca <- (Al<=1.1, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.8, Si<=0.4) [RHS<=1]` | #21978, #22002, #22643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979, #22625, #22661 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980, #23328, #23329 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21983, #21988, #22676, #22704 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22664, #22689 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #21987, #21997, #22001, #22655 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989, #22659 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21991 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #21993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #21998, #22447, #22702, #22827, #23523, #23752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #21999, #22000, #22007, #22008, #22623, #22630, #22631, #22688, #22720, #23200, #23206, #23208, #23319, #23327, #23330, #23331, #23332, #23337, #23540, #23549 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #23198, #23541, #23819 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #22752, #22856, #23554 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22921 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #22016, #22051, #22060, #22399, #22400, #22477, #22527, #22553, #22562, #22564, #22571, #22578, #22586, #22731, #22781, #22925, #23106, #23201, #23294, #23414, #23479, #23776, #23778, #23787, #23795, #23796, #23797 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #22947 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1]` | #22017, #22402, #22519, #22561, #22568, #22585, #22745, #22782, #23342, #23403, #23413, #23568, #23635, #23784, #23785, #23839 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22018, #22026, #22388, #22412, #22497, #22556, #22582, #22756, #22757, #22860, #22869 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22023 `Ca <- (Ba<=1, K<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22506, #23147 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #22028, #22029, #22033, #23239, #23751 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23740 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #22030, #23748 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22047 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22048, #22382, #22391, #22450, #22487, #22489, #22505, #22536, #22853, #22854, #22894, #23813, #23825, #23858, #23871 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #23051 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22067 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #22075 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23044 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22090, #23689 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22091 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.8, Si<=0.4, Type<=0) [RHS<=1]` | #23507, #23673 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22095 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #23100, #23102, #23756, #23762 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23134, #23285, #23581, #23803 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22115 `Ca <- (ID<=5, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22294, #23695, #23875 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22116, #22123, #22295, #22320 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22152, #22248, #22310, #22329, #22365, #23649 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22124 `Ca <- (ID<=7, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23015, #23086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #22125, #23003 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22144 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #23595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22146, #22148, #22251, #22252, #22253 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22167 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #23503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22168, #22170, #22217 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22541 `Ca <- (Ba<=1, ID<=1, Na<=0) [RHS<=1]` | #22179, #22192, #22202, #22203, #22204, #22258, #22346, #22372, #22413, #22495, #22496, #22599, #22724, #22953, #22973, #23041, #23046, #23058, #23069, #23071, #23087, #23121, #23203, #23350, #23380, #23383, #23387, #23459, #23515, #23588, #23591, #23601, #23604, #23734, #23745, #23763, #23781, #23801 | condizione ridondante × 38 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22180, #22225, #23615 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22259 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22185, #22264, #22307, #23622 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22191, #23004 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23060 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #22194 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22207 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22209, #22318, #22360, #23372, #23373, #23873 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23006 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #22211 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22218, #22245, #22334, #22956, #23160, #23369, #23504, #23612, #23617, #23643, #23644, #23645, #23658, #23663, #23668 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22221 `Ca <- (Al<=1.5, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23614, #23656, #23657, #23659 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23154, #23155, #23669, #23670 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #22227, #23596 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247, #23609 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22374, #22906 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #23816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22381 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=0.8, Si<=0.2) [RHS<=1]` | #22398, #22594, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22386 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=1]` | #22700 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #22387, #23872 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #22396, #23791 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22397 `Ca <- (Al<=1.5, K<=0.1, Mg<=1.4, Na<=0.7, Si<=0) [RHS<=1]` | #22572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23217 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22437, #22438, #23211, #23216 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22480, #22790 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22420 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #22615 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22616 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22486 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #22424, #22509, #22510, #22535, #22619, #22646, #22699, #23857, #23869, #23870 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22514 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=1, Si<=0.1) [RHS<=1]` | #22429, #22466, #22627 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22430 `Ca <- (Al<=1.5, K<=0.3, Mg<=0.7, Na<=0.8, Si<=0) [RHS<=1]` | #22440, #22529, #23202 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22448, #22449, #22826, #22828, #22829 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22439 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #23218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22880, #23233, #23547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22574 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #22515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23234 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22479, #22665 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22467 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #22473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22471, #22476, #22482, #22485, #22511, #22683, #23144, #23196, #23237 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22481, #22512, #22840, #22851, #22888, #22890, #22891, #23232, #23548, #23862 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #22658, #23226, #23544 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22499 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #22677, #22705 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22501, #22887, #23243, #23251, #23562 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23480 `Ca <- (K<=0.3, Mg<=1, Na<=0.3, Si<=0) [RHS<=1]` | #22502, #22539, #23777 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22532, #23860 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22508 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22698 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22526 `Ca <- (Al<=0.1, K<=0.8, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #22723, #22907 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #23254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22534 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #23563, #23564, #23565 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22542 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22893, #23566 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22543, #22565, #22657, #23227, #23543 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #22551, #22552, #22803, #22810, #23526 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22913 `Ca <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #22560, #22569, #22570, #22746, #22747, #22748, #22749, #22750, #22914, #22915, #23637, #23638, #23732, #23833, #23849, #23850, #23864 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22566, #22587, #23190 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23770 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #22567, #22589 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22576, #22898 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22595, #22607, #22634, #22654, #22703, #23324, #23325, #23326, #23333 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22721 `Ca <- (Al<=0.5, Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=0.6) [RHS<=1]` | #22598, #22716, #23314, #23347, #23349 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22614 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #22649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22620, #22641, #22653, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22621, #22663, #22670, #22681 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22626 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #22636, #23537 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #22632, #22662, #22762 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22638 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #23313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22652, #22675, #22685 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #23335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22671, #22672, #22684 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22736 `Ca <- (K<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #22696, #22744 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23194, #23334 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23346 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1, Si<=0.3, Type<=3) [RHS<=1]` | #22712, #22715, #23345 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22717, #23245 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23214 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.7, Si<=0.7) [RHS<=1]` | #22718, #23632 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #22719, #23400, #23755 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22727 `Ca <- (K<=0, Mg<=1.1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22730, #22743, #22770, #22897, #22903, #23467 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22728, #22729, #22738, #22742, #22771, #22772, #22873, #22877, #22882, #22895, #22896, #22899, #22900, #22901, #22902 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22732, #22737, #23471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22911 `Ca <- (K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22739, #22753, #22858, #22884 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878, #23470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22741 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #22792 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22754, #22881 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22767, #22870, #22874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22875, #22883 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22871, #22872, #22876 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22783 `Ca <- (Al<=0, K<=0.6, Mg<=1.5, Na<=1.5, Si<=0.2, Type<=4) [RHS<=1]` | #23338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22841 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22784, #22836, #22846, #23521, #23545 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22831 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22785, #22786, #22811 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22787, #23868 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22866 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22793, #22830, #22861 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22892 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22794, #22845 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22795 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23475 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22802, #22804, #22805, #22806, #22807, #22808, #22917, #23473, #23524, #23525, #23527, #23528, #23567 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22916 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.5, Type<=0) [RHS<=1]` | #22798, #23398, #23399, #23466, #23529, #23827, #23836, #23847 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23832 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1]` | #22809, #23846 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23532 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22813, #22814, #22815 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22817 `Ca <- (Al<=0.1, K<=0, Mg<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #22818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22819, #22821, #22852, #22857, #23408, #23534, #23555, #23834, #23848 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863, #22864, #23520, #23557 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22837 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22835, #23538 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23844 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #22838, #23397, #23404, #23405, #23406, #23407, #23411, #23530, #23542, #23823, #23826, #23835, #23837, #23840, #23841, #23845, #23855, #23856 | sbilanciata × 13; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22842 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22843 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22844, #22885, #23517, #23552 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23852 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22847, #23410, #23550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23863, #23865 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22969 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #23031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22975 `Ca <- (ID<=10, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=1]` | #23114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22986 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23007 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #23020, #23607, #23611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23083 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #23012, #23052 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #23016 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #23136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23213 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23225 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23793 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #23241 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23271 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23278 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #23279, #23432, #23434 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23318 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #23320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #23341 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23363 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #23708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23389 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23394 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #23818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23401, #23828, #23853 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23625 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #23627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23744 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0) [RHS<=1]` | #23630 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23648 `Ca <- (Al<=1.5, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #23654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23662 `Ca <- (Al<=0.9, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=0.8, Si<=0.6) [RHS<=1]` | #23661, #23665, #23666 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23664 `Ca <- (Al<=0.3, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23883 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #23884, #23885, #23886, #23887, #23888, #23889, #23890, #23891, #23892, #23893, #23895, #23900, #23908, #23909, #23910, #23911, #23912, #23913, #23914, #23917, #23918, #23919, #23920, #23921, #23922, #23923, #23924, #23931, #23934, #23935, #23936, #23937, #23938, #23939, #23942, #23943, #23944, #23945, #23947, #23948, #23949, #23950, #23954, #23955, #23956, #23957, #23960, #23961, #23962, #23963, #23964, #23965, #23966, #23967, #23968, #23971, #23974, #23976, #23979, #23980, #23981, #23982, #23983, #23984, #23986, #23987, #23988, #23990, #23991, #23992, #23993, #23994, #23995, #23996, #23997, #24009, #24011, #24014, #24017, #24021, #24022, #24023, #24024, #24028, #24030, #24031, #24032, #24033, #24034, #24036, #24038, #24040, #24041, #24042, #24043, #24044, #24045, #24046, #24047, #24048, #24049, #24050, #24051, #24052, #24053, #24054, #24055, #24057, #24063, #24065, #24066, #24067, #24068, #24069, #24070, #24072, #24075, #24076, #24078, #24079, #24081, #24082, #24083, #24085, #24092, #24093, #24095, #24099, #24100, #24102, #24103, #24104, #24105, #24106, #24107, #24108, #24109, #24110, #24112, #24113, #24114, #24119, #24121, #24124, #24127, #24129, #24132, #24137, #24156, #24160, #24163, #24165, #24167, #24173, #24182, #24184, #24187, #24190, #24193, #24195, #24197, #24201, #24203, #24208, #24210, #24219, #24223, #24225, #24230, #24234, #24237, #24239, #24241, #24245, #24247, #24270, #24272, #24274, #24280, #24282, #24284, #24320, #24325, #24328, #24334, #24336, #24338, #24340, #24348, #24350, #24354, #24358, #24360, #24364, #24366, #24370, #24373, #24375, #24378, #24381, #24385, #24387, #24389, #24396, #24400, #24402, #24407, #24410, #24420, #24423, #24425, #24427, #24430, #24433, #24438, #24440, #24446, #24448, #24453, #24454, #24455, #24456, #24457, #24458, #24459, #24466, #24467, #24470, #24472, #24474, #24475, #24476, #24477, #24478, #24479, #24482, #24484, #24485, #24487, #24488, #24490, #24493, #24494 | condizione ridondante × 239; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #23896, #23951, #23959, #24178, #24222, #24486 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23940, #23958, #23970, #24155, #24176, #24180, #24226, #24361, #24434, #24443, #24464, #24471, #24473 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #23972 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #23930, #23952, #24013, #24018, #24020, #24025, #24026, #24029, #24056, #24059, #24060, #24061, #24062, #24071, #24077, #24096, #24097, #24101, #24117, #24123, #24143, #24151, #24162, #24205, #24207, #24213, #24215, #24269, #24275, #24276, #24279, #24327, #24330, #24355, #24372, #24411, #24445, #24450, #24480, #24498, #24499 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #23969, #24134, #24135, #24142, #24175, #24177, #24268, #24329, #24352, #24353, #24357, #24392, #24415, #24500 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #23973 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24027, #24098, #24139 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #23975 `Ca <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24012 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #24035, #24058, #24080 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24016 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #24019, #24094, #24206, #24218 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #24111 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #24118, #24120, #24122, #24125, #24128, #24131, #24136, #24152, #24159, #24161, #24164, #24166, #24168, #24174, #24183, #24186, #24189, #24192, #24194, #24196, #24200, #24202, #24204, #24209, #24211, #24220, #24224, #24229, #24231, #24236, #24238, #24240, #24242, #24246, #24249, #24271, #24273, #24277, #24281, #24283, #24319, #24324, #24326, #24332, #24335, #24337, #24339, #24341, #24349, #24351, #24356, #24359, #24362, #24365, #24369, #24371, #24374, #24376, #24380, #24382, #24386, #24388, #24390, #24401, #24405, #24408, #24413, #24421, #24424, #24426, #24429, #24432, #24437, #24439, #24441, #24447, #24449 | condizione ridondante × 72; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #24278 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #24130, #24138, #24171, #24403 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24133 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #24321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24140 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #24147, #24322, #24323, #24342 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24141 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24452 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #24148, #24227, #24235, #24344 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24150 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #24149, #24345 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24214 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24157, #24158, #24179, #24198 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24244 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #24250, #24259, #24263, #24301, #24302, #24303, #24306, #24312 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24258 `Ca <- (Al<=0, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=1) [RHS<=0]` | #24298, #24311, #24314 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24290 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #24304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24343 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24431 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #24347 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24379 `Ca <- (Al<=0.3, Ba<=0, ID<=15, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24505, #24506, #24507, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24730 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24565, #24643, #24704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24624, #24659, #24722, #24821, #24845, #24866, #24895, #24938, #24941 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24627, #24678, #24690, #24691, #24706, #24740, #24789, #24843, #24848, #24868, #24885, #24887, #24893, #24898, #24910, #24934, #24958 | condizione ridondante × 21; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24808 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24850 `Ba <- (K<=0.1, Mg<=1.5, Type<=2) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24891 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24538, #24615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24636 `Ba <- (Al<=0, Mg<=1.5, Type<=1) [RHS<=2]` | #24542, #24547, #24739, #24857, #24888, #24930, #24933 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24543, #24680, #24909 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24719, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24692 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24549, #24613, #24833, #24907 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24834 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=2]` | #24550, #24629, #24631, #24679, #24698, #24711, #24828, #24829, #24831, #24836, #24864, #24875, #24876, #24879, #24882, #24959 | sbilanciata × 9; condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24588, #24630, #24677, #24716, #24765, #24766, #24767, #24776, #24784, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 15 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24605, #24688, #24693, #24694, #24696, #24825, #24906, #24913 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628, #24654, #24783, #24827 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24559, #24658, #24815 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24563, #24942 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24612, #24662, #24701, #24792 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24849 `Ba <- (Al<=0.6, Ca<=3, K<=0.6, Si<=0.5) [RHS<=2]` | #24568, #24571 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24647, #24703, #24769, #24921 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24572, #24581, #24584, #24585, #24791, #24794 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24712 `Ba <- (Al<=0.1, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24573 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24669, #24717, #24775, #24780 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24702, #24768 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24700, #24715, #24770, #24772, #24915 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24578, #24590, #24664 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24695 `Ba <- (Al<=1.3, K<=1.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24586, #24779, #24835, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24757 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #24591, #24600, #24665, #24668, #24707, #24709, #24759, #24762, #24854, #24859 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24593, #24666 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24596, #24597, #24609, #24771, #24777, #24919 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24602, #24728, #24774, #24786 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24608, #24639, #24645 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24638, #24644, #24782, #24798, #24803, #24920 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24683 `Ba <- (Al<=0.6, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24614, #24661, #24710, #24853 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24616, #24674, #24741, #24748, #24847, #24861 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24672, #24761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24755 `Ba <- (Al<=0.4, K<=1.3, Na<=0.7, Si<=0.5) [RHS<=2]` | #24621, #24670 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24812 `Ba <- (Al<=0.8, ID<=15, Si<=1.5) [RHS<=2]` | #24632, #24713, #24811, #24923, #24943 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24635, #24790, #24908, #24911 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24947 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #24646, #24826, #24874 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24863, #24937 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24656, #24773, #24800, #24832, #24945 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24675 `Ba <- (Al<=1, Ca<=3, K<=0.5, Si<=1.2, Type<=4) [RHS<=2]` | #24714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24705 `Ba <- (Al<=0.2, K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24723 `Ba <- (Na<=1.5, Si<=0, Type<=4) [RHS<=2]` | #24917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24884, #24926 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24738, #24749, #24750, #24844 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24892 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #24763, #24842 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24818 `Ba <- (ID<=15, K<=0.1, Mg<=1.5) [RHS<=2]` | #24785, #24840, #24852 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24837 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.5) [RHS<=2]` | #24819, #24870, #24886, #24897 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24862 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24890 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24903, #24935 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25611 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25150, #25497, #25612, #25712 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #24964, #25802 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25600 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #24967, #25076, #25077, #25082, #25085, #25125, #25636, #25725, #25788 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24968 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=1.5, Type<=4) [RHS<=1]` | #25011, #25048 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25254, #25471, #25476, #25569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25107, #25239, #25481, #25483, #25881 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25617 `Ba <- (Al<=1.3, ID<=15, K<=0.7, Na<=0.1) [RHS<=1]` | #24972, #24991, #24996, #25069, #25118, #25245, #25264, #25292, #25423, #25487, #25538, #25694, #25699, #25887 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25115, #25248 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25294, #25716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24979 `Ba <- (Al<=0.6, ID<=15, K<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #25157, #25715, #25800 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24980 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #25275, #25276, #25288, #25289, #25314, #25331, #25374, #25375, #25376, #25683, #25911 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24986 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #25322, #25684, #25913, #25914 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25572 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25262, #25291, #25490, #25493, #25544, #25554, #25700, #25776 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25543 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #24993, #25614, #25692 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25126, #25127, #25279, #25284, #25285, #25302, #25309, #25516, #25517, #25603, #25720, #25726, #25728 | condizione ridondante × 15 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25768, #25769, #25822 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25057 `Ba <- (Ca<=0, K<=0.3, Na<=0.5, Si<=0.9) [RHS<=1]` | #24999, #25333, #25338, #25732 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25317 `Ba <- (Ca<=0, K<=0.3, Mg<=1.4, Si<=1.5) [RHS<=1]` | #25000, #25210, #25318, #25319, #25339, #25340, #25341, #25360, #25362, #25363, #25393, #25645, #25813 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25844 `Ba <- (Ca<=0, K<=0.1, Mg<=1.4) [RHS<=1]` | #25002, #25120, #25767, #25773, #25856 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25749, #25796, #25797, #25860, #25861, #25862 | condizione ridondante × 15; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25458 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #25004, #25863 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25529 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25009, #25422, #25542, #25545, #25566, #25618, #25688, #25697, #25698, #25885 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25007, #25060, #25234, #25690, #25877 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25616 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #25008, #25134, #25530, #25678, #25693 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25420 `Ba <- (Ca<=2, ID<=15, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25687, #25691, #25695 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #25012, #25269 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25723 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.8) [RHS<=1]` | #25013, #25014, #25270, #25271, #25633, #25634, #25846 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25015, #25701 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25175, #25308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25017 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #25094, #25777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25774 `Ba <- (K<=0.1, Mg<=1.5, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25185, #25733, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25158, #25428 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427, #25685 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25161, #25897 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25315 `Ba <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25030, #25358, #25444 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25124, #25462, #25525, #25581, #25661, #25902, #25939, #25940 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #25033, #25036, #25196, #25197, #25198, #25209, #25212, #25218, #25220, #25224, #25380, #25381, #25382, #25383, #25388, #25389, #25390, #25391, #25392, #25394, #25413, #25414, #25518, #25519, #25562, #25637, #25639, #25640, #25641, #25642, #25644, #25648, #25649, #25778, #25789, #25790 | condizione ridondante × 35; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25320 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25035, #25042, #25043, #25321, #25448, #25814 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25847 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25142, #25144, #25274, #25282, #25290, #25466, #25604, #25609, #25931, #25932, #25933, #25943 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25831 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25941 `Ba <- (Al<=0.6, K<=0.6, Mg<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25041, #25143, #25927, #25929 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25621, #25729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25354, #25582, #25587, #25589 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25050 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #25527, #25795 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25523, #25574 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25054, #25086, #25091, #25092, #25162, #25524, #25792, #25793 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25465, #25573, #25752, #25753, #25918 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25186 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #25058, #25760, #25782, #25919 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25103, #25233, #25258, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25061 `Ba <- (Al<=0.6, ID<=15, K<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #25063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25263, #25475 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25251, #25871 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25065, #25136, #25235, #25424, #25570, #25809 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25066, #25067, #25128, #25371, #25373, #25872 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25152, #25261, #25505, #25531, #25869, #25870 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25936 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25287, #25304, #25305, #25306, #25930, #25935, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25229 `Ba <- (Al<=0.7, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25230 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25810 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25088, #25089, #25090, #25464 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #25473, #25565, #25878 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25469 `Ba <- (Al<=0.8, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #25101, #25495 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25484, #25613 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25109, #25110, #25367, #25482, #25510, #25615, #25854, #25857, #25874 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #25479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25112, #25151, #25498, #25610, #25886, #25924 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25250, #25491, #25888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25123, #25332, #25342, #25343, #25345, #25346, #25347, #25350, #25351, #25352, #25353, #25355, #25356, #25364, #25431, #25434, #25436, #25437, #25441, #25449, #25451, #25522, #25526, #25623, #25643, #25646, #25647, #25650, #25652, #25653, #25654, #25668, #25669, #25673, #25766 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25135 `Ba <- (Al<=0.8, ID<=15, K<=1.3, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25146 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25149, #25242, #25369, #25680, #25884 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25296 `Ba <- (Ca<=0, ID<=15, Si<=0.5) [RHS<=1]` | #25153, #25222, #25237, #25238, #25265, #25266, #25267, #25297, #25361, #25507, #25508, #25509, #25596, #25597, #25771, #25772, #25798, #25841, #25843, #25866, #25925 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25155, #25156 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25934 `Ba <- (Al<=1, K<=1.2, Mg<=0, Si<=1.3, Type<=0) [RHS<=1]` | #25159, #25278, #25303 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25193 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #25160, #25357, #25365, #25419, #25675 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25575 `Ba <- (Al<=1.3, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25163, #25164, #25177 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25786 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #25167, #25417 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25326 `Ba <- (Al<=0.4, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25168, #25169, #25172, #25180, #25192, #25418, #25433, #25903, #25904 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25174 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #25300 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25898 `Ba <- (Al<=0.6, Ca<=3, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25181, #25432, #25901 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25591 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #25194, #25446, #25631, #25721, #25762, #25845 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25195 `Ba <- (Al<=0.2, Ca<=0, Na<=1.5, Si<=0.5) [RHS<=1]` | #25204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25893 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25199, #25200, #25213, #25406, #25894 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25895 `Ba <- (Ca<=0, Na<=1, Si<=0.1) [RHS<=1]` | #25201, #25215, #25794 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25203 `Ba <- (Al<=0.4, Ca<=0, Na<=1.1, Si<=0.8) [RHS<=1]` | #25384, #25385, #25386, #25387, #25397, #25408, #25411, #25429, #25520, #25638, #25663, #25665, #25666, #25783, #25791 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25848 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #25205, #25348, #25349, #25396, #25399, #25400, #25410, #25430, #25521, #25660, #25667 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25206 `Ba <- (Al<=0.2, Ca<=0, Na<=1.3, Si<=0.9) [RHS<=1]` | #25336, #25337, #25344, #25407, #25409, #25435, #25662, #25664, #25672 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25207, #25440, #25561, #25758, #25759, #25764, #25823 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25208 `Ba <- (Al<=0.3, Ca<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #25439, #25785 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25211 `Ba <- (Al<=0.2, Ca<=0, Na<=1, Si<=1) [RHS<=1]` | #25450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25779 `Ba <- (Ca<=0, Na<=0.5, Type<=4) [RHS<=1]` | #25214, #25395, #25405, #25412, #25415, #25658, #25674 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25216 `Ba <- (Al<=0.4, Ca<=0, Na<=1.2, Si<=0.1) [RHS<=1]` | #25398, #25401, #25402, #25404, #25416, #25655, #25657 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25780 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #25219, #25221, #25359, #25564, #25731, #25765, #25770, #25892 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #25223, #25563 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25232, #25625, #25730, #25818 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25679 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.7, Na<=0.4) [RHS<=1]` | #25241, #25882 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #25246, #25256, #25805 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25494 `Ba <- (Al<=1.2, Ca<=2, ID<=4, Na<=0.5) [RHS<=1]` | #25257, #25496 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25828 `Ba <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293, #25803 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25704 `Ba <- (Al<=0.8, ID<=15, Si<=0.1) [RHS<=1]` | #25295, #25558 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25442 `Ba <- (Al<=0, ID<=15) [RHS<=1]` | #25298, #25819 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25316 `Ba <- (Ca<=6, K<=0.4, Mg<=0.2, Si<=0) [RHS<=1]` | #25325, #25606, #25736, #25737, #25836, #25912 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 1 | #25324 `Ba <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25328, #25445, #25463, #25588, #25761, #25834, #25906 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25378 `Ba <- (K<=0, Na<=1.5, Si<=0) [RHS<=1]` | #25552, #25917 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25403 `Ba <- (Al<=0.7, Ca<=0, Na<=1.1, Si<=0.6, Type<=4) [RHS<=1]` | #25651, #25656, #25659 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25757 `Ba <- (Al<=0.2, Ca<=0, K<=0.5, Si<=0.2) [RHS<=1]` | #25438, #25670, #25671 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25920 `Ba <- (Ca<=2, ID<=15, Na<=0) [RHS<=1]` | #25453 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25799, #25867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25865 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25502 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25849 `Ba <- (Al<=0.8, ID<=2, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25500, #25837 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25514 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #25501, #25801 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25576 `Ba <- (Al<=1.2, K<=0.3, Na<=1.2, Si<=0) [RHS<=1]` | #25607, #25734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25812 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25629, #25808, #25875 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25735 `Ba <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=1]` | #25915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25781 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #25763, #25821 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #26035 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26028 `Ba <- (Al<=0.3, ID<=6, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #25948, #26054, #26057, #26060, #26102, #26158 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25950 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #25967, #26178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25951 `Ba <- (Al<=0.6, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #26055, #26058, #26061, #26159 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26251 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #25952, #26034, #26105 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26030, #26032, #26040, #26100, #26106, #26231 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25973, #26014, #26015, #26090, #26133, #26137, #26150, #26172, #26192, #26212, #26214, #26244, #26245, #26248 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25961 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #26012, #26180 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #25988, #26003, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25992, #25993, #26046, #26050, #26127, #26176, #26182, #26219, #26271 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26115, #26126, #26130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25974 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #26216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25976 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #26091, #26098, #26211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25977 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #26089 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26081, #26145 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26073 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #25987, #26077, #26079, #26086, #26088 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26224 `Ba <- (Al<=0, ID<=14, K<=0.3) [RHS<=0]` | #25990, #25991, #26004, #26037, #26064, #26117, #26118, #26187, #26218, #26260 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26227 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #25995, #25996, #26021, #26168, #26169, #26186, #26222, #26223, #26259 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #26179 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #25997, #26002, #26019, #26025, #26031, #26042, #26043, #26047, #26069, #26080, #26181 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26221 `Ba <- (Al<=0, ID<=15, K<=0.4, Mg<=0.6) [RHS<=0]` | #26022 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26023 `Ba <- (Al<=0, ID<=9, K<=1.3, Mg<=0.6, Na<=0.8) [RHS<=0]` | #26163, #26170 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26024 `Ba <- (Al<=0, ID<=15, K<=1.3, Mg<=0.1, Na<=0.8) [RHS<=0]` | #26066, #26161, #26171 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26029, #26059, #26099, #26103, #26157, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #26033 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #26062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26184 `Ba <- (Al<=0, ID<=7, K<=1.3, Si<=1.1) [RHS<=0]` | #26036, #26038, #26063, #26108, #26109, #26162, #26185, #26265 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26039 `Ba <- (Al<=0, ID<=15, K<=1.3, Na<=0.6, Si<=0.5) [RHS<=0]` | #26111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26048 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #26049, #26128 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #26052, #26154, #26228, #26229 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26206 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #26072, #26076, #26096, #26196, #26197 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #26208 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0, Si<=0.5) [RHS<=0]` | #26074 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26204 `Ba <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0]` | #26094, #26202 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26188 `Ba <- (Al<=0, ID<=9, K<=1.3, Si<=1) [RHS<=0]` | #26110, #26164, #26266 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #26121, #26254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26147 `Ba <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.5) [RHS<=0]` | #26146 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26189 `Ba <- (Al<=0, ID<=14, K<=1.3, Si<=0.5) [RHS<=0]` | #26166, #26261 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #26249, #26264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26207 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #26230, #26234, #26236 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26242 `Ba <- (Al<=0.3, ID<=13, Na<=0.3, Si<=0.1) [RHS<=0]` | #26243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26273, #26277, #26278, #26279, #26281 | sbilanciata × 5 |
| RHS=Fe, soglia 1 | #26274 `Fe <- (Na<=1.5) [RHS<=1]` | #26276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26422, #26469, #26470, #26577 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26284, #26341, #26423, #26433, #26511, #26543, #26545, #26605 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424, #26494 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26588 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26379, #26405, #26441 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26415, #26562, #26593 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26302, #26329, #26406, #26414, #26419, #26446, #26447, #26528, #26561, #26615 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26303, #26309, #26310, #26371, #26417, #26425, #26466, #26523, #26558 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26304, #26305 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26367, #26462, #26552, #26613 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #26326, #26331 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #26332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26318, #26319, #26344, #26354, #26357, #26374, #26384, #26407, #26529, #26535, #26540, #26595 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26321, #26385, #26503, #26504 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26403, #26465, #26524, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26330 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #26353, #26356, #26589, #26592 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26334 `Fe <- (Al<=0.7, Mg<=1.5, Si<=0) [RHS<=0]` | #26440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26335 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26444, #26473, #26483, #26567 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26396, #26426, #26536 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26338, #26460, #26513, #26515 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26339, #26573 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26346, #26471, #26556 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26373, #26377, #26386, #26404, #26420, #26436, #26539, #26560, #26564, #26565, #26590, #26591 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26347, #26348, #26368, #26370, #26451 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26350 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #26546, #26581 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26612 `Fe <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=0]` | #26365 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26490, #26499 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26376, #26474, #26505, #26506, #26507, #26568 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26421 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #26381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26388 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Si<=1.5) [RHS<=0]` | #26390, #26416, #26525, #26530, #26532 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26389, #26566, #26571, #26597 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26412 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #26467, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26428 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #26431, #26582 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26487 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26485 `Fe <- (Al<=0.3, ID<=7, Si<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26432, #26542, #26544, #26603 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26520 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437, #26527 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26450, #26559 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548, #26575 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26459, #26518, #26551, #26553, #26555, #26557, #26614 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579, #26580 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26516 `Fe <- (ID<=8, Mg<=0.5, Na<=1.5) [RHS<=0]` | #26461, #26496, #26498, #26500 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26509 `Fe <- (Al<=0, Mg<=1.5) [RHS<=0]` | #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26626 `Type <- (Ba<=15) [RHS<=6]` | #26619, #26620, #26621, #26622, #26623, #26624, #26625 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638, #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26639, #26640, #26642 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26636 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #26631, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #26645 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #26643 | condizione ridondante × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #26659 `Type <- (Al<=0.2, Mg<=0.4, Na<=0, Si<=0.3) [RHS<=4]` | #26650, #26664, #26665, #26666 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 3 | #26671 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #26667 | condizione ridondante × 1 |
| RHS=Type, soglia 3 | #26668 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #26670, #26672 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26674 `Type <- (Al<=0.5, ID<=15, Na<=0.3) [RHS<=2]` | #26675, #26768 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26683, #26685, #26690, #26691, #26700, #26701, #26730, #26735, #26741, #26760, #26766, #26769, #26770, #26772 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26744 `Type <- (Al<=0, Mg<=0.9, Si<=0) [RHS<=2]` | #26679, #26686, #26687, #26688, #26694, #26703, #26716, #26719, #26721, #26722, #26751, #26762, #26763 | condizione ridondante × 13 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26717 `Type <- (Al<=0, K<=0.5, Mg<=0.5, Si<=0.1) [RHS<=2]` | #26689, #26720, #26756 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26737 `Type <- (Al<=0, Ca<=2, Mg<=0.4, Si<=0.1) [RHS<=2]` | #26692, #26755, #26759 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26698 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #26705, #26758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26702, #26718, #26743, #26754 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26764 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27018 `Type <- (Al<=1.5, ID<=3, Mg<=1.5) [RHS<=1]` | #26774, #26775, #26845, #26898, #26899, #26921, #26939, #26943 | sbilanciata × 8 |
| RHS=Type, soglia 1 | #26981 `Type <- (Ba<=1, ID<=7, Na<=0.5) [RHS<=1]` | #26776, #26965, #27007, #27072, #27099 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26982, #27073, #27074, #27089 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26779, #26798, #26883, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26780, #26968, #26983, #27006, #27075, #27098 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26986 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26969, #26973, #26984, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #27060, #27082 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #27083 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26786 `Type <- (Al<=0, ID<=7, Na<=1.5) [RHS<=1]` | #26870, #26960 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26787 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #26861 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26920, #26929, #26933, #26935, #26947, #26948, #26949, #27012, #27016, #27026 | condizione ridondante × 13; sbilanciata × 6 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #26791, #26792, #27020, #27109 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #27061, #27105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26796 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26885 `Type <- (ID<=1, K<=1.3) [RHS<=1]` | #26797, #26804, #26850, #26912, #27050 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26806, #26812, #26830, #26853, #26859, #27000 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26834 `Type <- (ID<=15, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26807, #26823, #26854, #26934 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26808, #26809, #26927 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26931 `Type <- (Al<=1.5, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26810, #26817, #26822, #26856 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815, #26932, #27021, #27030 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26930, #26936, #26989 | condizione ridondante × 9 |
| RHS=Type, soglia 1 | #27092 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #26818, #26900, #26905, #26944, #27029, #27079, #27081, #27102 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26820 `Type <- (ID<=8, Mg<=1.5, Na<=0.5, Si<=1.4) [RHS<=1]` | #26924, #27085, #27086 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833, #26991, #27062 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26835, #26878, #26958, #27031 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26963 `Type <- (ID<=3, K<=0.3, Na<=1.5) [RHS<=1]` | #26838, #26961, #27033 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26901 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #26839, #26902 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #27003, #27005, #27040 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #26896, #26970, #27039, #27043 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26860 `Type <- (Al<=0, ID<=15, K<=0.1, Na<=1.5) [RHS<=1]` | #27110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #26866, #26886, #26916, #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26928, #26987 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26872 `Type <- (Al<=0.4, Ca<=1, ID<=14, K<=0.3, Na<=0.5) [RHS<=1]` | #26873, #26887, #26992, #26993, #27046 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26995 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26889, #26891 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26890 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #26998, #27100, #27107 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #27084 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27067, #27069, #27070 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26911, #26954, #27015 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27095 `Type <- (ID<=15, Na<=0, Si<=0.3) [RHS<=1]` | #26953, #26979, #27035, #27053 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26957 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #26971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #26990, #27103 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27017 `Type <- (Al<=0, ID<=15, Mg<=1.4) [RHS<=1]` | #27057 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27055 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #27037 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27087 `Type <- (Al<=0.5, ID<=9, Na<=1.5, Si<=0.4) [RHS<=1]` | #27108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27152, #27253, #27278, #27313, #27316, #27325, #27336, #27402, #27423, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27279, #27315, #27437 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27115 `Type <- (Al<=0, ID<=10, Na<=0) [RHS<=0]` | #27122, #27128, #27145, #27150, #27151, #27173, #27176, #27177, #27178, #27179, #27180, #27184, #27185, #27213, #27214, #27215, #27216, #27217, #27218, #27219, #27220, #27221, #27222, #27225, #27226, #27231, #27232, #27233, #27234, #27235, #27236, #27238, #27240, #27243, #27245, #27246, #27247, #27259, #27261, #27264, #27265, #27266, #27275, #27282, #27283, #27284, #27285, #27286, #27288, #27289, #27290, #27291, #27292, #27294, #27295, #27296, #27297, #27298, #27299, #27302, #27305, #27308, #27319, #27331, #27333, #27342, #27344, #27348, #27352, #27356, #27358, #27360, #27378, #27380, #27381, #27382, #27383, #27384, #27385, #27390, #27394, #27397, #27407, #27408, #27417, #27418, #27419, #27420, #27422, #27435 | condizione ridondante × 87; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27441 `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | #27116, #27119, #27281, #27317, #27320, #27326, #27412, #27415, #27438 | sbilanciata × 9 |
| RHS=Type, soglia 0 | #27318 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #27117, #27413, #27439 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27118 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #27175, #27182, #27237, #27301, #27393, #27395 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27187 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #27121, #27287, #27389 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27157, #27268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27156 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27131, #27139, #27273 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27133, #27141, #27147, #27148, #27158, #27159, #27165, #27256, #27269, #27276, #27280, #27311, #27391, #27428, #27430, #27431 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27274 `Type <- (Al<=0.5, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27134, #27142, #27160, #27270 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27155, #27254, #27255, #27425, #27426, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #27154 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27172 `Type <- (Al<=0, ID<=6, K<=0.2, Na<=1.3) [RHS<=0]` | #27164, #27174, #27190, #27191, #27192, #27223, #27224, #27421 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27416 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27307, #27309, #27387, #27388 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27195 `Type <- (Ca<=2, ID<=4, K<=0, Mg<=0.2, Si<=0.1) [RHS<=0]` | #27196, #27241, #27293, #27303, #27304, #27386 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27199, #27228, #27306, #27347, #27399 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27201 `Type <- (Ca<=2, ID<=3, K<=0, Mg<=0.2, Si<=0.3) [RHS<=0]` | #27239, #27244 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27258, #27330, #27332, #27334, #27343, #27345, #27355, #27357, #27359, #27365, #27379, #27411 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27227, #27229, #27230, #27335, #27409, #27424, #27429 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27271 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27404 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #27300 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27410 `Type <- (ID<=1, Na<=0.7, Si<=1.4) [RHS<=0]` | #27321, #27346, #27392 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26618 | `Type <- (Mg<=1.5) [RHS<=6]` | 1573 |
| 26621 | `Type <- (Ca<=15) [RHS<=6]` | 1960 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 66.97%; il minimo è 66.97%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 12476 regole riduce il termine quadratico di circa **4.8 volte** ((27445/12476)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7060 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_4/soglia_15/rfd_potate_glass_86_4_soglia_15.csv`
