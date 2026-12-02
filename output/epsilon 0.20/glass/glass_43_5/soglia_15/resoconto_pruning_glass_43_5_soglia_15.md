# Potatura semantica delle RFD — glass_43_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_43_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 13101 |
| RFD rimosse | 14344 |
| Riduzione | 52.3% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 13101 |
| Cluster con più di una RFD | 2985 |
| Cluster da una sola RFD | 10116 |
| RFD con donor set vuoto (non fuse) | 8744 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.39x |

## Lettura del risultato

La riduzione è 52.3% (14344 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2985 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1.5. Cluster di 5 regole; rappresentante scelta: #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11618 | `K <- (Al<=1.4, Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | 5 | 549 | 0.4517 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11622 | `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | 4 | 562 | 0.4512 | 0.0000 | **rappresentante** |

La regola #11618 ha 5 attributi LHS contro 4 di #11622, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 41 regole; rappresentante scelta: #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 22096 | `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | 4 | 5 | 0.6667 | 0.0000 | sbilanciata (somma distanze 0.6667 contro 0.5000) |
| 23174 | `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | 4 | 6 | 6.3333 | 0.1667 | sbilanciata (somma distanze 6.3333 contro 0.5000) |
| 23182 | `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | 4 | 5 | 0.5000 | 0.0000 | **rappresentante** |
| 23183 | `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | 4 | 5 | 0.5000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #23182 ha la somma di distanze minima (0.5000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #23174 (6.3333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #349 `Na <- (Al<=1, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #12 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310, #351 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #17 `Na <- (ID<=3, Si<=0.2) [RHS<=1.5]` | #371 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #32, #33, #34, #38, #379, #380, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #26, #108, #110, #375, #376, #377, #383 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #25, #36, #88, #89, #94, #96, #98, #147, #308, #363, #364 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #211 `Na <- (Al<=0.1, K<=0, Si<=1.5, Type<=0) [RHS<=1.5]` | #28, #196, #197, #213, #382 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #39, #40, #42, #43, #44, #136, #138, #140 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #131, #137, #358, #370 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #352 `Na <- (Al<=0.9, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.5]` | #53, #105 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #68, #115 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #71, #114 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #265, #267, #339 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #242, #243, #291 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #329 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #106, #109, #301, #302, #304, #305, #307, #309 | condizione ridondante × 8 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #132 `Na <- (Al<=0.7, Fe<=0, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #139 `Na <- (Al<=0.8, Ca<=1, ID<=4, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.5]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #295 `Na <- (Fe<=0, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=1.5]` | #148 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #162, #277 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #159, #161 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #245, #247, #249, #250 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253, #350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #173 `Na <- (Al<=0.8, Ca<=1, ID<=6, Mg<=0.3, Si<=1) [RHS<=1.5]` | #273, #286 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #276 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #257 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #248, #254 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #327 `Na <- (Ca<=1, ID<=3, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #203 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #217 `Na <- (Al<=0.3, K<=0, Si<=0) [RHS<=1.5]` | #298 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #241, #292, #356, #357 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #274, #284 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #285 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #264 `Na <- (Al<=0.9, Ca<=1, ID<=13, K<=0.7, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #269 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.5]` | #270, #278 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #385, #432, #553, #597, #605, #608, #610, #641, #661 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #398, #405, #483, #541, #551, #692 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #407 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #409, #410, #411, #414 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #447 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0, Si<=1) [RHS<=1.4]` | #408 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #415, #561, #562, #563, #612, #613, #614, #622 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #665, #666, #694 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #550, #552 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #433 `Na <- (Al<=0.8, Ca<=4, ID<=14, K<=0.4, Si<=0.1) [RHS<=1.4]` | #434, #437, #470, #490, #544 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436, #558, #645 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #454 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=0.3, Si<=0.2) [RHS<=1.4]` | #444, #455, #461, #542, #554 | sbilanciata × 5 |
| RHS=Na, soglia 1.4 | #449 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=1) [RHS<=1.4]` | #446, #448, #496 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #468, #601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #475, #481 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #477 `Na <- (Al<=0.7, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #487, #488 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #631 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #479, #540, #547, #568, #619, #632 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #513, #514, #518, #581, #690, #696, #703 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #529, #535 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #584 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=1) [RHS<=1.4]` | #528 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #530 `Na <- (Al<=0.4, Ca<=1, K<=0.2, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #533, #574, #576, #578, #579 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #671 `Na <- (Ca<=2, K<=0, Si<=0) [RHS<=1.4]` | #567, #588 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #573, #670 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634, #635 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #674, #675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687, #688, #693, #697 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #799, #856, #874, #909, #924, #930, #962, #990, #996 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #718 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.3, Si<=0.7, Type<=0) [RHS<=1.3]` | #720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #800 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #719 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #721 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.3]` | #722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #724, #852, #922, #938, #947, #954, #979, #980, #1005 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #797 `Na <- (ID<=14, Mg<=1.3, Si<=0) [RHS<=1.3]` | #732 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #955, #1008, #1026, #1027, #1032, #1033 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #739, #741, #749, #750 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836, #845 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #784, #787 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #748, #754, #844 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #753 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0, Si<=1) [RHS<=1.3]` | #847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #950 `Na <- (Al<=0.5, ID<=15, Mg<=0, Si<=0.3) [RHS<=1.3]` | #774, #851, #941, #943, #945 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #825 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.4, Si<=1) [RHS<=1.3]` | #779, #824, #826, #827, #835, #867, #868, #869 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #839, #870 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #790, #792, #889, #901, #905, #1015, #1029, #1039 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #795 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #961, #968, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #801 `Na <- (ID<=8, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #812 `Na <- (Al<=0.4, Ca<=1, K<=0.3, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #816, #876, #878, #887, #892, #893, #894 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #818 `Na <- (Al<=0.4, Ca<=1, K<=0.2, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #828 `Na <- (Al<=0.2, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #829 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=1.1) [RHS<=1.3]` | #830, #843, #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #831 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=0.3, Si<=0.6) [RHS<=1.3]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #957, #971, #989, #1024 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013, #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #885, #1035 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #967 `Na <- (Al<=0.4, Ca<=4, K<=0.1, Si<=0.1, Type<=2) [RHS<=1.3]` | #903, #904, #969, #970, #1002, #1016, #1019 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020, #1025 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #915 `Na <- (Al<=0.1, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #932, #975, #1023, #1038 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #936, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #939 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #951 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #946, #952 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1028 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1065, #1083, #1174, #1214, #1225, #1230, #1248, #1258, #1265 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080, #1106, #1245, #1356 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1046 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1082, #1232, #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1131 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #1060, #1061, #1070, #1071, #1146, #1149, #1165 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1094 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #1062, #1063, #1125, #1126 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1069, #1191, #1257, #1344, #1345 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1293 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1118, #1119, #1148, #1330, #1331 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1091, #1306 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1079 `Na <- (ID<=15, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1081 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1132, #1170 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1085 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1088, #1168 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1285 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #1087, #1090, #1159, #1303, #1304 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1093 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1124 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1099, #1173, #1213 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1157, #1311, #1312 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1249, #1255, #1266 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1127 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1130 `Na <- (Ca<=1, ID<=3, K<=0, Mg<=1.5) [RHS<=1.2]` | #1147, #1166 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1199, #1208, #1235, #1318, #1320, #1353 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1143 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #1176, #1200, #1201, #1210, #1215, #1234, #1236, #1269, #1319, #1339, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1156, #1298 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1332 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1317, #1333, #1340, #1349, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1205, #1207, #1352 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1212, #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1223 `Na <- (Al<=0.1, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.2]` | #1240, #1270, #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1244 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322, #1337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1260, #1343 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1254 `Na <- (Al<=0.9, Ca<=1, ID<=2, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1481 `Na <- (ID<=15, Mg<=0, Si<=0.1) [RHS<=1.1]` | #1357 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1410, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1442 `Na <- (Al<=0.5, ID<=14, K<=0.1, Si<=0.1) [RHS<=1.1]` | #1360 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1363 `Na <- (Al<=0.5, ID<=14, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #1361, #1422 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1378 `Na <- (Al<=0.1, K<=0, Si<=0) [RHS<=1.1]` | #1366, #1385, #1391, #1398, #1401, #1403, #1431, #1435, #1465, #1470, #1473, #1474, #1478, #1480 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1447, #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1397, #1426, #1430, #1445, #1482, #1483 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1433 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #1389 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1421 `Na <- (Al<=0.4, Ca<=4, ID<=14, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1459 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1434 `Na <- (Al<=0.1, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1436 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1437, #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1485 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.1]` | #1440, #1486 | sbilanciata × 2 |
| RHS=Na, soglia 1 | #1490 `Na <- (Al<=0.2, ID<=14, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1]` | #1518, #1520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1526 `Na <- (ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #1491, #1496, #1497, #1531, #1533, #1537 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1525 `Na <- (ID<=15, K<=0.2, Mg<=1.5, Si<=0) [RHS<=1]` | #1494, #1529, #1530, #1536, #1539 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1502 `Na <- (Ca<=2, ID<=5, K<=0, Si<=0.1) [RHS<=1]` | #1495, #1541 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1513 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #1499 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1514, #1522, #1538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1521, #1534 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1508, #1512, #1542, #1547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1576 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #1556, #1560, #1585 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #1557 `Na <- (Al<=0.4, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #1564 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1578, #1579, #1588, #1589, #1592, #1594, #1608 | condizione ridondante × 9 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1590, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1568 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1577 `Na <- (ID<=4, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.9]` | #1584 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1641 `Na <- (Al<=0.5, ID<=4, Mg<=0, Si<=0.1) [RHS<=0.8]` | #1614 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #1688 `Na <- (Al<=0.1, ID<=8, Si<=0) [RHS<=0.7]` | #1663, #1664, #1681, #1682, #1686, #1697, #1698 | condizione ridondante × 7 |
| RHS=Na, soglia 0.6 | #1721 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #1703, #1704, #1705, #1706, #1707, #1708, #1712, #1725, #1734, #1735, #1737, #1741, #1742, #1745, #1747, #1756, #1758 | condizione ridondante × 17 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1765 `Na <- (Al<=0.1, ID<=9, K<=0.1, Mg<=0.1, Si<=0) [RHS<=0.5]` | #1766, #1767, #1769, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.4 | #1800 `Na <- (Al<=0.1, ID<=11, Mg<=0, Si<=0) [RHS<=0.4]` | #1798 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #1820 `Na <- (Al<=0.1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #1811 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2103 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1826, #2012, #2100 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1827, #1839, #1849, #1852, #1853, #1854, #1888, #1909, #1910, #1911, #1912, #1919, #1945, #1953, #1955, #1959, #2000, #2019, #2020, #2021, #2032, #2048, #2051, #2086, #2087, #2098, #2104, #2121, #2122, #2132, #2133, #2138, #2139, #2146 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #2120 `Mg <- (Al<=0.1, ID<=14, K<=0, Si<=0.1) [RHS<=1.5]` | #1828, #1851, #2124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1915, #2013, #2052, #2069, #2127 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1880 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Si<=0.4, Type<=1) [RHS<=1.5]` | #1831, #1834, #1881, #1883, #1989, #1992, #2028, #2029, #2055, #2056, #2059 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #1832, #2030, #2082, #2088, #2095 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1833, #1877, #1906, #1960, #1961, #1969, #1971, #1988, #2027, #2035, #2054 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #2075 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #1878, #1882, #2011, #2099 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1841, #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2006 `Mg <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1843, #1859, #1914 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1946, #1947, #1957, #2077, #2078, #2083, #2085, #2096 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1990 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1887, #1916, #2009 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1856 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1857, #1861, #1864, #1867, #1868, #1870, #2002 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #1860 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2005 `Mg <- (Al<=0.6, ID<=12, Na<=0, Si<=0.3) [RHS<=1.5]` | #1862, #1865, #1871, #1920, #1921, #1922, #1923, #1982, #2007, #2015, #2023, #2037, #2038, #2044, #2049, #2061, #2065, #2066, #2067, #2076, #2097, #2105, #2106, #2107, #2108, #2111, #2112, #2114, #2115, #2141, #2142, #2144 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.5 | #2041 `Mg <- (Al<=0, ID<=9, K<=0.2, Na<=0.8) [RHS<=1.5]` | #1863, #2003, #2010, #2043, #2060, #2128, #2129, #2130, #2131 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1866 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2050 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1874, #1879, #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #2034 `Mg <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1.5]` | #1873, #1876 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1875 `Mg <- (Al<=0.1, K<=0, Na<=1, Si<=0.1, Type<=0) [RHS<=1.5]` | #1970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #2102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1886 `Mg <- (Al<=0.1, Ba<=0, ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #1889, #1891, #1894, #1895 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1952, #1972, #1994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1968, #1986, #1995 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1902 `Mg <- (Al<=0.7, Ca<=0, Na<=0.5, Si<=0.1) [RHS<=1.5]` | #1950, #1963, #1975, #1980, #1987, #1997, #2031, #2053 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #2063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1926, #2064 | sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1928, #1936 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2101, #2116 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #2113 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1940 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=4, Na<=1.5, Si<=0.2) [RHS<=1.5]` | #2071 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #2047, #2119, #2123 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2070 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2089 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.2, Na<=0.5, Si<=0.8) [RHS<=1.5]` | #2090, #2091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2148, #2167, #2168, #2188, #2244, #2252, #2280, #2284 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2232 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Si<=0) [RHS<=1.4]` | #2149, #2150, #2156, #2251, #2263, #2265, #2268, #2270, #2272, #2297 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2247 `Mg <- (Al<=0, ID<=15, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2152, #2155, #2170, #2171, #2172, #2191 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.4 | #2154 `Mg <- (Al<=0, Ca<=2, K<=0.3, Na<=0.4, Type<=0) [RHS<=1.4]` | #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2190, #2201, #2202, #2214, #2226, #2227, #2257, #2285, #2286, #2287 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2243 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=0.5) [RHS<=1.4]` | #2165, #2282 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2174 `Mg <- (Al<=0, ID<=9, Si<=0.5, Type<=0) [RHS<=1.4]` | #2180, #2181, #2220, #2225, #2234, #2246, #2255, #2281 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2261 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2178 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2260 `Mg <- (Al<=0, ID<=5, Si<=0.5) [RHS<=1.4]` | #2179, #2217, #2219, #2224 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2242 `Mg <- (Al<=0, ID<=6, K<=0.2, Na<=1.5) [RHS<=1.4]` | #2193, #2245, #2254, #2283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2262, #2274 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2393, #2481, #2494, #2496, #2534, #2535, #2551, #2552 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2300, #2301, #2302, #2331, #2435, #2440, #2465, #2513, #2514, #2516, #2599, #2626 | condizione ridondante × 12 |
| RHS=Mg, soglia 1.3 | #2431 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=0.4) [RHS<=1.3]` | #2304, #2571 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2459 `Mg <- (Al<=0.5, Ca<=1, Na<=0, Si<=0.8, Type<=3) [RHS<=1.3]` | #2307, #2309, #2470, #2518, #2519, #2547, #2548, #2549 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2308, #2357, #2406, #2447, #2449, #2453, #2458, #2472, #2517, #2588 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2561 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2483 `Mg <- (Al<=0.2, Ca<=2, ID<=8, Na<=0) [RHS<=1.3]` | #2312, #2376, #2380, #2381, #2382, #2457, #2484, #2490, #2520, #2532, #2537, #2554, #2555, #2556, #2566, #2589, #2602, #2603, #2604, #2605 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2623 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2319 `Mg <- (Al<=0, K<=0, Na<=0.4, Type<=2) [RHS<=1.3]` | #2367, #2392, #2415, #2419, #2477, #2522, #2594 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2372, #2444 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2324 `Mg <- (Al<=0.2, ID<=10, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2325, #2328 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2487 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2493, #2610 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2340, #2433 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2335, #2366, #2411, #2420, #2422, #2439, #2463, #2478, #2524 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2336, #2339, #2545 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2338, #2500, #2521, #2528 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2354, #2437, #2461, #2598 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2370 `Mg <- (Al<=0, Ca<=1, Na<=0.1, Si<=1.1) [RHS<=1.3]` | #2410 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2385 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.4, Si<=1) [RHS<=1.3]` | #2387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2401 `Mg <- (Ca<=1, ID<=3, Na<=0.2, Si<=1) [RHS<=1.3]` | #2389, #2402 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507, #2616 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2592 `Mg <- (Al<=0, Ba<=0, Ca<=2, ID<=15, Si<=0.2) [RHS<=1.3]` | #2403 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2405 `Mg <- (Al<=0, Ba<=1, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=1.3]` | #2567 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2408, #2414, #2575, #2576, #2582 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2434 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0) [RHS<=1.3]` | #2538, #2540, #2541 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2445, #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2450 `Mg <- (Al<=0.6, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=1.3]` | #2580 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2455, #2536, #2615, #2621 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2485, #2503, #2557, #2611, #2612 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2600 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.4, Type<=3) [RHS<=1.3]` | #2562, #2564, #2573, #2627 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2679 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #2632, #2636, #2654, #2692, #2706, #2713, #2714, #2740, #2746 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.2 | #2635 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=1.2]` | #2684, #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2655 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #2643, #2644, #2645, #2659, #2660, #2661, #2662, #2720, #2722, #2723, #2727, #2730, #2734, #2735, #2736, #2744 | condizione ridondante × 16 |
| RHS=Mg, soglia 1.2 | #2646 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #2671 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2728 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2710 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2700 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #2701, #2702, #2703, #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.2 | #2741 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #2716 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2762 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #2783, #2784, #2786, #2789, #2857 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2768 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2782 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, Na<=1.5, Si<=0) [RHS<=1.1]` | #2865, #2866 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2824, #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2852, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2995, #3092, #3114 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914, #2989 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2888 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=0) [RHS<=1]` | #2891, #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3097 `Mg <- (Al<=0, Ba<=0, Ca<=2, Si<=0.1, Type<=2) [RHS<=1]` | #2893, #3098 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2942, #2944, #2947, #2960, #2965, #2968, #3012, #3035 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2972 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2974 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #2976, #3023, #3059 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055, #3058, #3108 | condizione ridondante × 6 |
| RHS=Mg, soglia 1 | #2979 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #3019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3112 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #3069, #3070, #3071, #3072, #3073 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #3336 `Mg <- (Al<=0.5, Ca<=1, ID<=8, Si<=0) [RHS<=0.9]` | #3119, #3121, #3122, #3137, #3141, #3158, #3159, #3162, #3165, #3166, #3190, #3191, #3215, #3218, #3225, #3226, #3231, #3253, #3257, #3308, #3381, #3392, #3401, #3426, #3454, #3455, #3457, #3458, #3472, #3485, #3503, #3504 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3143 `Mg <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3120, #3125, #3170, #3177, #3179, #3241, #3264, #3266, #3293, #3303, #3304, #3309, #3310, #3312, #3335, #3365, #3368, #3396, #3482, #3486 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #3131 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3363 `Mg <- (Al<=0.2, ID<=14, K<=0, Na<=0.1) [RHS<=0.9]` | #3148 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3323 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #3153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3155, #3221, #3222 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3156 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3167, #3174, #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3161 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #3176, #3342, #3344, #3345, #3469, #3470, #3471 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234, #3235 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3171 `Mg <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3240, #3311, #3314 | sbilanciata × 3 |
| RHS=Mg, soglia 0.9 | #3172 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3178 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #3183, #3329 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3417 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #3193, #3194, #3315, #3318, #3339, #3366, #3393, #3483, #3487 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.9 | #3196 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3263, #3466 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3334 `Mg <- (Al<=0, Ca<=1, ID<=14, Si<=0.5) [RHS<=0.9]` | #3210, #3230, #3403, #3406, #3407 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3217, #3459 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3237 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3460 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3324, #3473 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3270 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=1, Si<=0.4) [RHS<=0.9]` | #3286, #3432, #3433, #3434, #3435, #3443, #3444, #3445, #3452, #3491 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3276 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #3283, #3357, #3440 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3328 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #3331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3343, #3408 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3409 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3464 `Mg <- (Al<=0, Ba<=0, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.9]` | #3480 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3530, #3576, #3591, #3647, #3651, #3656, #3674, #3680, #3707, #3741, #3743 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3679, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3525 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #3561, #3566, #3584 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #3526 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #3560, #3579 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3528 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3552 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3529 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3557 `Mg <- (Al<=0.1, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.8]` | #3537 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3558, #3616, #3646, #3722, #3747 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3575 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3717 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #3737, #3742 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3727 `Mg <- (Ca<=1, K<=0.3, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761, #3906 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3803 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3857, #3858 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3896 `Mg <- (Al<=0, ID<=4, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #3798, #3903, #3907 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3810, #3849, #3869, #3887, #3888, #3895, #3898, #3908 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #3900 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3812 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #3830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3813 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #3848, #3891 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3901, #3904, #3905 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061, #4220 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4211 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #4062, #4113, #4192, #4200, #4203 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193, #4221 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4069, #4091, #4118, #4126, #4128 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4219 `Mg <- (Al<=0, Ca<=1, ID<=3, Na<=0.2) [RHS<=0.5]` | #4108, #4165, #4233 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4112, #4123, #4229, #4232 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4121 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #4122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4124, #4234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4264 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4287, #4299 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4289 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #4306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4290 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4377, #4380, #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4339 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #4367 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4351, #4395 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4373, #4382, #4392 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #4399 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4381 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4389 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #4386, #4403 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4416, #4417, #4449 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #4493 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #4435 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4447 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4481 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4478 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #4462, #4463, #4499 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #4539 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #4514 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4692, #4709, #4737, #4791 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4627 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4621, #4622, #4626, #4695, #4710, #4711, #4740, #4753, #4756, #4766, #4798, #4819 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4675 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4654 `Al <- (Ca<=3, ID<=6, Mg<=0.6) [RHS<=1.5]` | #4598, #4716 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4642 `Al <- (ID<=15, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4599, #4628, #4661, #4735, #4739, #4778, #4799 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4603 `Al <- (Ca<=5, ID<=7, Mg<=0.8, Na<=0.4) [RHS<=1.5]` | #4713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4677, #4680, #4719, #4729, #4732, #4734, #4736, #4741, #4747, #4748, #4761, #4807, #4813 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4639, #4641, #4676, #4678, #4694, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4611, #4632, #4670, #4779, #4794, #4828 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4613, #4636, #4637, #4679, #4728, #4780, #4792 | condizione ridondante × 7 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4623, #4682, #4683, #4720, #4726, #4730, #4814 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4618, #4624, #4697, #4723, #4752, #4755, #4797, #4816 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4619, #4633, #4635, #4671, #4704, #4725, #4800, #4808, #4809, #4815 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4738, #4782 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4812 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4645, #4722 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4648, #4649, #4689, #4714 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4823 `Al <- (Ca<=2, ID<=7, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4765, #4790, #4825 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4651, #4669, #4673, #4781 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4821 `Al <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.5]` | #4657, #4674, #4690, #4721, #4764, #4771, #4785, #4786, #4788 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4666 `Al <- (Ba<=0, ID<=15, Na<=0.3) [RHS<=1.5]` | #4822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681, #4733, #4803 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4731 `Al <- (Ca<=5, Mg<=0.7, Na<=1.5, Type<=0) [RHS<=1.5]` | #4749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4833, #4875, #4944, #4945 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4838, #4840, #4860, #4934 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4841, #4845, #4847, #4859, #4877, #4905 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4880, #4917, #4946 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4955 `Al <- (Na<=0, Si<=0.4, Type<=4) [RHS<=1.4]` | #4843, #4947 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4854, #4882, #4912, #4942, #4943 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4867 `Al <- (Ca<=2, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4864, #4902, #4924, #4931 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4927 `Al <- (Ba<=0, K<=0.9, Mg<=1.4, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4926 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4853, #4941 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4881, #4899 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4871 `Al <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4919 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4895 `Al <- (ID<=15, K<=1.5, Na<=0) [RHS<=1.4]` | #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4940 `Al <- (Ba<=0, Ca<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #4952, #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4959, #5066 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5080 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #4963, #4988, #5086 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5033 `Al <- (Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.3]` | #4966, #4978, #4991, #4993, #5007, #5016, #5031, #5042, #5089 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5021 `Al <- (ID<=4, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4971 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #4974, #5017, #5041, #5046, #5064, #5090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #4983 `Al <- (Ba<=0, K<=0.9, Na<=0, Si<=1.5) [RHS<=1.3]` | #4975, #4976, #4987, #5013, #5045, #5055, #5063, #5078, #5092 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4980, #5015, #5018, #5020 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5026 `Al <- (Ca<=0, Na<=0.3, Type<=1) [RHS<=1.3]` | #4985, #4992, #5005, #5034, #5037, #5053, #5075, #5077 | condizione ridondante × 8 |
| RHS=Al, soglia 1.3 | #5069 `Al <- (Ca<=2, Na<=0, Si<=0.3) [RHS<=1.3]` | #4990, #5065 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4998 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.4) [RHS<=1.3]` | #5000, #5082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #5038, #5047, #5062, #5088 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5094 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #5131, #5155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5231, #5233, #5234 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5146, #5181, #5187 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5107, #5200 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5202 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5108 `Al <- (Ca<=1, Mg<=1.4, Na<=0.3, Si<=1.1) [RHS<=1.2]` | #5124, #5125, #5143 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223, #5247 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5110 `Al <- (Ca<=0, Mg<=1.4, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5111, #5123, #5126, #5184, #5226 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5159 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #5116, #5135, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5217 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5127, #5174, #5199 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5133, #5134, #5157, #5190, #5191, #5238, #5239, #5241 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5141, #5154, #5162, #5163, #5164, #5185, #5188, #5203, #5206, #5208 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5192, #5193, #5210 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5169 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.2]` | #5183 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5180 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.2]` | #5182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5254, #5307, #5325, #5342, #5349, #5441 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5413, #5454, #5510 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5485 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.1]` | #5261, #5444 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5275 `Al <- (Ca<=1, Mg<=1.4, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5262, #5274, #5283, #5387, #5389, #5405, #5443, #5482, #5483, #5490 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5263, #5269, #5276, #5281, #5385, #5388, #5396, #5406, #5424, #5494 | condizione ridondante × 10 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5371, #5404, #5407, #5438, #5439, #5470 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5489, #5515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5272 `Al <- (Ca<=0, Mg<=0.2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #5282, #5338, #5380, #5395, #5492 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488, #5528 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5337, #5346, #5377, #5379, #5422, #5461, #5462, #5500 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5381, #5392, #5486, #5487, #5491, #5493 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5300 `Al <- (Ba<=1, K<=0.4, Mg<=0.3, Na<=0, Si<=0.3) [RHS<=1.1]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5353, #5430, #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5417, #5478, #5481, #5502 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5303 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #5375, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5305, #5324, #5410, #5442, #5456, #5459 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5509 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5310, #5411 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5348, #5359, #5420, #5429, #5445 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5331, #5355, #5370, #5373, #5469 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5374, #5505 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5365, #5378, #5382, #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5386 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.1]` | #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5449 `Al <- (K<=0.5, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5426, #5432, #5499 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415, #5517 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5436 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5530, #5551, #5555, #5557, #5599, #5675, #5711, #5713, #5722, #5753, #5800, #5808, #5811, #5819, #5842, #5861, #5887 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5531, #5556, #5600, #5685, #5750, #5812, #5818, #5841, #5862 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5843 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5532, #5653, #5723 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5534, #5652, #5696, #5770, #5790 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5535 `Al <- (ID<=15, K<=0.7, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5650 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5536, #5683, #5787, #5857 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5613, #5656, #5784, #5867, #5891 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5538, #5604, #5712, #5718, #5869, #5889 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5553, #5566, #5733, #5763, #5806, #5821, #5839, #5848, #5852 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5541, #5665, #5674, #5680, #5681, #5682, #5690, #5691, #5751, #5760, #5761, #5798, #5801, #5825 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5542, #5546, #5578, #5614, #5620, #5644, #5666, #5668, #5670, #5697, #5735, #5736, #5737, #5739, #5745, #5747, #5775, #5805, #5807, #5836, #5838, #5881 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5545 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=0.3) [RHS<=1]` | #5570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5548, #5552, #5593, #5608, #5679, #5730, #5754, #5759 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5684 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5781, #5823, #5890 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5628, #5829 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5589 `Al <- (Ca<=1, K<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #5581, #5625, #5631, #5642 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5588 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5595, #5597, #5598, #5636, #5693, #5694, #5721, #5752, #5762 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5624 `Al <- (Ca<=0, ID<=13, Si<=0.6) [RHS<=1]` | #5596, #5607, #5611, #5820, #5846 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5601 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764, #5863, #5870 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664, #5678, #5726, #5757, #5799, #5824, #5864 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5603, #5692, #5710, #5765, #5788 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5619, #5673, #5677, #5689, #5727, #5796, #5797 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5612, #5651, #5695, #5731, #5769, #5789 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5859 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #5621, #5667, #5671, #5672, #5738, #5740 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5627, #5849 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5655 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=1.4) [RHS<=1]` | #5637, #5640, #5780, #5786, #5893 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5871 `Al <- (Ba<=1, ID<=6, Na<=0.7, Si<=0.4) [RHS<=1]` | #5647, #5648, #5658, #5813, #5814, #5815, #5816, #5872 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5854 `Al <- (Mg<=0.2, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #5657, #5662, #5783, #5892 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5659 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5724 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=1]` | #5749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5758 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=1]` | #5725, #5728 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5766 `Al <- (Ba<=0, ID<=13, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768, #5874 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5785 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6086, #6180, #6185, #6224, #6310, #6311, #6338 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5898 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #5926, #5927, #5938, #6043, #6127, #6128, #6146, #6204, #6207, #6248, #6307, #6378 | condizione ridondante × 12 |
| RHS=Al, soglia 0.9 | #5899 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #6071, #6251 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5900 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=0.9]` | #6078, #6252 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6070 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5901, #5903, #5988, #6067, #6079, #6081, #6096, #6253, #6254, #6300 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #5906, #5907, #5911, #6126, #6131, #6138, #6241, #6343, #6368 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6366 `Al <- (Ca<=3, ID<=7, Na<=0) [RHS<=0.9]` | #5910, #5922, #5923 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5942, #6323, #6339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #5914, #5915, #5987, #6219 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6184 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #5916, #5917, #5929, #5931, #5989, #5990, #6164, #6176, #6231, #6232, #6233 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5946, #5957, #5980, #6100, #6194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5920 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #5956, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6267 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #5925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6328 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #5928, #6040, #6042, #6049, #6051, #6156, #6158, #6215, #6331, #6332, #6333 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #5933, #6235 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #6168, #6234 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5995, #5996, #5999, #6000, #6041, #6045, #6114, #6212, #6222, #6223, #6309, #6389 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133, #6161, #6226, #6370 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940, #5952, #5961, #6360 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5960, #5994, #6011, #6038, #6102, #6108, #6191, #6210, #6228, #6263, #6278, #6296, #6305, #6308, #6336, #6340, #6346 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5964, #6014, #6112, #6244, #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5963, #5967, #5983, #5984, #5985, #5986, #6016, #6017, #6018, #6019, #6020, #6048, #6058, #6069, #6076, #6122, #6150, #6166, #6174, #6181, #6182, #6201, #6217, #6239, #6243, #6313, #6318 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5965 `Al <- (Ba<=1, Mg<=0, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5972, #6015, #6162, #6189, #6317 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5966, #5971 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5968 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #6314, #6319 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #5976, #5979, #5981, #6037, #6121, #6192 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5977, #5982, #6113 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #5997, #5998, #6225 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6021, #6022, #6090, #6091, #6104, #6205, #6274 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6010, #6203, #6285, #6354 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6031, #6039, #6193, #6359 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6208 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6056, #6059 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6083 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6063, #6064, #6084, #6172, #6173, #6175 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6065, #6259 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6068, #6072, #6074, #6080, #6165, #6170, #6255, #6258, #6367, #6369, #6371 | condizione ridondante × 11 |
| RHS=Al, soglia 0.9 | #6082 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6256, #6260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6087 `Al <- (Ba<=0, ID<=8, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6301, #6302 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6167, #6218, #6334, #6372, #6387, #6388 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #6142, #6381 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6148 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #6261, #6262 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #6236 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6188 `Al <- (Ca<=1, ID<=15, Mg<=0.3, Na<=0.6, Si<=0.1) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6365, #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6284, #6286 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6287 `Al <- (ID<=7, K<=1.2, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6393, #6395, #6396, #6412, #6430, #6431, #6463, #6499, #6531, #6537, #6538, #6568, #6584, #6706 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6404, #6405, #6409, #6411, #6420, #6421, #6426, #6428, #6429, #6465, #6466, #6468, #6470, #6599, #6600, #6608, #6644 | condizione ridondante × 14; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6542 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.9) [RHS<=0.8]` | #6406, #6419, #6446, #6464, #6552, #6574, #6587, #6592, #6611, #6627, #6653, #6654, #6662, #6663 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6471, #6520, #6521 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6601 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6408, #6410, #6427, #6467, #6469, #6602, #6609, #6642 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6416, #6424, #6525, #6543, #6544, #6545, #6586, #6588, #6630, #6636, #6682, #6683, #6707, #6721, #6728, #6729 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6418, #6604, #6607, #6643 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6425 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #6570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6522 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6453, #6519 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6454 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6492, #6511, #6710 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6572, #6652 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6459, #6461, #6494, #6496, #6507, #6514, #6594, #6595, #6633, #6635, #6695, #6697, #6715, #6718, #6723, #6727 | condizione ridondante × 16 |
| RHS=Al, soglia 0.8 | #6473 `Al <- (ID<=15, K<=0.5, Na<=0, Type<=0) [RHS<=0.8]` | #6477, #6502, #6503, #6504 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6478, #6491, #6526, #6632, #6689, #6698, #6725, #6734 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6573, #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6688, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6638, #6680, #6686, #6690, #6735 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6486, #6487, #6500, #6556, #6569, #6637, #6640, #6673 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6488, #6582, #6679 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6736, #6739 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6508 `Al <- (K<=0.3, Mg<=1.5, Si<=0, Type<=0) [RHS<=0.8]` | #6497, #6515, #6621, #6667, #6702 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6535 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6528, #6530, #6533, #6534, #6546, #6551, #6555, #6614, #6705 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6532 `Al <- (ID<=7, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=0.8]` | #6547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6549, #6616, #6639, #6657, #6677, #6731, #6737 | condizione ridondante × 7 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6610, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6585, #6617, #6672, #6678, #6693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6766, #6777, #6779, #6782, #6854, #6868, #6869, #6898, #6916, #6963, #6982, #7031, #7034, #7077, #7102 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6752, #6826, #6911, #6914, #6931, #6943, #7117, #7120, #7122 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #6755 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.7]` | #6852, #6936, #6940 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6759, #6760, #6767, #6773, #6788, #6811, #6812, #6815, #6879, #6922, #6946, #6970, #6975, #6990, #6991, #7016, #7042, #7049 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6761, #6768, #6770, #6813, #6930, #6992, #6994 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6765, #6899, #6928, #6984, #6993, #7023, #7103, #7121, #7143 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6825, #6843, #6900, #6913, #6929, #6965, #7018, #7076, #7080, #7114, #7119, #7129 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.7 | #6778 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Si<=0) [RHS<=0.7]` | #6895 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6792, #6873, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6816, #6831, #6872, #6883, #6884, #6885 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6832, #6876, #6878, #6880, #6888 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6814, #6945, #7000, #7047, #7100, #7101 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6818, #6865, #6890, #6949, #6950, #6952, #6976, #6977, #6978, #7008, #7032 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7001 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6820, #6877, #6889 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #7019, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6833 `Al <- (Ca<=2, ID<=15, Na<=0, Si<=0.7) [RHS<=0.7]` | #7127, #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7010, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133, #7135 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6844, #7026, #7082, #7086, #7090, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #6979, #7021, #7037, #7083 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856, #7030 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6866 `Al <- (Ba<=0, ID<=7, K<=1.5, Na<=0, Type<=0) [RHS<=0.7]` | #6891, #7020, #7057 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6909 `Al <- (ID<=10, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #6886 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6892 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6920, #6986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937, #6941, #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6904, #6908, #6926, #6999, #7006 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6912 `Al <- (ID<=8, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6924, #6947, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7124 `Al <- (Fe<=0, ID<=1, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.7]` | #6968, #6974 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7025, #7084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7028 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7071 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #7038 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7050 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #7099 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7144, #7147, #7150, #7218, #7259, #7453, #7463, #7464, #7470, #7472, #7515, #7521, #7551, #7553 | condizione ridondante × 14 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7145, #7146, #7180, #7235, #7236, #7254, #7255, #7260, #7327, #7360, #7374, #7375, #7376, #7389, #7401, #7409, #7413, #7461 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7278 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7148, #7287, #7437 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7280 `Al <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.6]` | #7149, #7288, #7337, #7439, #7471, #7508, #7518, #7552 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7159 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #7153, #7161, #7174, #7212, #7248, #7252, #7309, #7355, #7412, #7423, #7532, #7537 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7173, #7175, #7176, #7185, #7208, #7210, #7324, #7354, #7362, #7452, #7479, #7519 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7177 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #7386 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7383, #7388, #7473, #7506, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7187, #7257, #7356, #7359, #7373, #7481, #7493, #7507, #7509, #7528 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490, #7495 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7467, #7483, #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7261 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7357 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #7213, #7250, #7336 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7504 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0.6]` | #7225, #7227, #7538 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7377 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7237, #7369, #7372, #7382, #7406, #7419, #7539, #7541 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7404 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7239, #7240, #7243, #7402, #7405, #7410 | sbilanciata × 6 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7241, #7292, #7293, #7298, #7308, #7370, #7378, #7379, #7403, #7422, #7426, #7427, #7434, #7482, #7496, #7499, #7510, #7511, #7513, #7522, #7540 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7242, #7300, #7329, #7411, #7435, #7436 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7527 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7253, #7256 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7258 `Al <- (Ba<=0, ID<=5, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.6]` | #7274, #7307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7492 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7294, #7301, #7431, #7440, #7497 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7297, #7303, #7430 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7505 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7296, #7302, #7330, #7331 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7381 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7432, #7503 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7340, #7361, #7465, #7526 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7520 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.6]` | #7441 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7631 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7564, #7792, #7819, #7851, #7865 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7626 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #7566, #7633, #7704, #7764, #7789, #7817, #7836, #7868 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7593, #7594, #7641, #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7592, #7629, #7654, #7782, #7807, #7860, #7867 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7653 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #7598, #7660, #7671, #7672, #7718, #7734, #7745, #7750, #7751, #7767, #7768, #7780, #7790, #7843, #7866, #7869, #7874, #7889, #7890 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7708, #7806, #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7831 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0.5]` | #7649, #7650, #7778, #7852, #7875 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7744 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #7662, #7665, #7714, #7759, #7766, #7784, #7803, #7822, #7888 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7749 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #7667, #7791 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7752 `Al <- (ID<=6, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.5]` | #7758, #7769, #7815 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7770, #7793 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7779, #7783, #7887 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7903 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #7900, #7990, #7997, #8000 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8007, #8035, #8059, #8068 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7929 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #7970, #7971, #8018, #8074, #8075 | condizione ridondante × 5 |
| RHS=Al, soglia 0.4 | #7932 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #7974, #8002, #8010, #8014, #8089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8094 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #8129, #8136 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8254, #8530, #8531, #8549 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8356, #8475, #8507, #8607 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8259, #8290, #8323, #8343, #8345, #8381, #8389, #8433, #8473, #8550, #8551, #8558, #8572, #8591, #8595, #8605, #8615, #8638 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.5 | #8532 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8265, #8366, #8561 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8456 `Si <- (Al<=0.1, Ca<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8266, #8277, #8278, #8306, #8316, #8332, #8360, #8361, #8362, #8398, #8399, #8400, #8401, #8405, #8464, #8467, #8470, #8499, #8501, #8502, #8505, #8517, #8554, #8555, #8556, #8557, #8562, #8608, #8612 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8279 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8347 `Si <- (Ca<=3, ID<=6, K<=0, Mg<=0.4) [RHS<=1.5]` | #8281, #8282, #8287, #8408, #8414, #8452, #8453, #8477, #8478, #8479, #8494 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8284, #8434, #8444, #8460, #8461, #8491, #8492, #8493, #8538, #8567, #8568, #8585, #8601, #8623, #8634, #8653 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8454 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8288 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8291, #8295, #8319, #8328, #8337, #8376, #8377, #8409, #8424, #8503, #8518, #8525, #8527, #8635, #8639 | condizione ridondante × 10; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574, #8575, #8577, #8583 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8516, #8641, #8642 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8509 `Si <- (Ca<=1, K<=0.7, Mg<=0.4, Na<=0.4, Type<=2) [RHS<=1.5]` | #8310, #8331, #8504, #8508 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519, #8637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8459, #8496 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368, #8395 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8369, #8386, #8390, #8404, #8528 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8396, #8402 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8425 `Si <- (Al<=0.2, K<=0.1, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8397, #8403, #8563 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8588 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0.7, Na<=1) [RHS<=1.5]` | #8448, #8582 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8495, #8537, #8573, #8622 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8465 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.1) [RHS<=1.5]` | #8472, #8570, #8571, #8636 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8654 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.6, Na<=1) [RHS<=1.5]` | #8482, #8566, #8587, #8655, #8656 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8485 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.1, Na<=1.2) [RHS<=1.5]` | #8535, #8536, #8539, #8542, #8624, #8625, #8626, #8648 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8521 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8660, #8729, #8878 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8669, #8672, #8799, #8834, #8879, #8907 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8882 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.9) [RHS<=1.4]` | #8673, #8676, #8698, #8701, #8702, #8711, #8718, #8721, #8722, #8749, #8753, #8770, #8796, #8804, #8805, #8806, #8824, #8825, #8852, #8853, #8883 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8675, #8682, #8684, #8692, #8709, #8710, #8715, #8733, #8734, #8735, #8736, #8815, #8820, #8856 | condizione ridondante × 14 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8797 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8685 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8838, #8839, #8870, #8871, #8905 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8696, #8813, #8861, #8901, #8903, #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8836, #8845 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8731 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #8827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8742, #8773, #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8741, #8890 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8745 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=1.4]` | #8857, #8858 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772, #8873 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8819, #8887 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9287 `Si <- (Al<=0.1, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #8918, #8980, #8986, #8988, #8998, #9031, #9039, #9052, #9125, #9127, #9175, #9177, #9226, #9250 | condizione ridondante × 14 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #8923, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9285 `Si <- (Al<=0.4, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9262 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8936, #9064, #9143 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9100, #9103, #9116 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8946, #8957, #8958, #8959, #8962, #8970, #8971, #8972, #8974, #9034, #9042, #9093, #9094, #9146, #9167, #9198, #9234 | condizione ridondante × 17 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #8951, #8955, #8956, #9195, #9200, #9204, #9270, #9274 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8966, #8969 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967, #9118, #9133, #9228 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9107, #9284, #9286 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9246, #9292 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #9013, #9060, #9066, #9068 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9017, #9085, #9121, #9148, #9168, #9169, #9171, #9209, #9235, #9236, #9237, #9251, #9257, #9277, #9313 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9314 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9028, #9105, #9113, #9114, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124, #9276 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073, #9184, #9191 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9174 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9032, #9227, #9271 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9045, #9075, #9076, #9120, #9126, #9173, #9193, #9201, #9224, #9275, #9288, #9304 | condizione ridondante × 12 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9059, #9063, #9142, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9210, #9310 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9097, #9123, #9252 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9141, #9272, #9273 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9326, #9437, #9643, #9730, #9770 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9327 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.2]` | #9378, #9388, #9420, #9655, #9656, #9681 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9329, #9428 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9500, #9575, #9608, #9700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9506 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9334, #9350, #9351, #9429, #9509, #9533, #9560, #9562, #9576, #9581, #9582, #9585, #9587, #9588, #9613, #9627, #9675, #9737, #9747 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9403, #9443, #9458, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9771 `Si <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=1.2]` | #9338, #9339, #9410, #9513, #9516, #9549, #9590, #9763 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621, #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9352, #9514, #9550, #9552, #9553, #9561, #9563, #9628 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9356, #9407, #9491, #9495, #9527, #9529, #9530, #9543, #9580, #9589, #9591, #9660, #9676, #9677, #9679, #9689, #9692, #9712, #9738, #9742, #9744, #9745 | condizione ridondante × 16; sbilanciata × 6 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9558, #9564, #9753, #9756, #9757, #9759 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383, #9598 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9364, #9413, #9438, #9467, #9468, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9367 `Si <- (Ba<=0, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9450, #9470, #9542, #9605, #9618, #9723, #9748 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9374, #9375, #9475, #9477, #9481, #9532, #9601, #9606, #9625, #9657, #9707, #9750 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9400, #9510 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9504, #9578 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9441, #9456, #9565, #9694, #9696 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9630 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9442 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9449, #9617, #9659, #9704 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9635, #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9462 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9614, #9636, #9695, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9469 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9476, #9541, #9574, #9599 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9487, #9555, #9556, #9638, #9639 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508, #9612 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9579, #9583, #9584, #9685, #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9642 `Si <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=1.2]` | #9531, #9711 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626, #9706 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9792, #9870, #9896, #9911, #9915, #9960, #9964, #9966, #9967, #9986, #10002, #10008, #10028, #10029 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9785 `Si <- (Al<=0.4, Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #10037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9874, #9878, #9893 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9788, #9877, #10034, #10035, #10082 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9801, #9806, #9808, #9863, #9867, #9869, #9931, #9935, #9936, #9940, #10016 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9799 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.2) [RHS<=1.1]` | #10017 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #9822, #10087, #10090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9861, #9917, #9973, #10093 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #9880, #9943, #9998, #10052, #10084, #10086 | condizione ridondante × 8 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9947, #9949 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9902 `Si <- (Ca<=1, ID<=4, K<=0, Mg<=1.5, Na<=0.6) [RHS<=1.1]` | #9983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9918 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #9948, #10044 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979, #10071, #10102 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9930, #9984, #9989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9938 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10023 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031, #10032 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10030 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10079 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #10055 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10436, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10399, #10404, #10415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10119, #10244, #10345, #10350, #10405, #10406, #10410, #10490, #10493 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10234, #10281 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10139, #10158, #10170, #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10209, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10153, #10181, #10376, #10377, #10391, #10434, #10563 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10154 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #10353 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10359 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10516 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176, #10524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10177 `Si <- (ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #10199, #10201, #10293, #10322, #10327, #10329, #10332 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10212, #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10205, #10207, #10210, #10325, #10334, #10348, #10358, #10361, #10462, #10484 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10211 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10354, #10532 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10239, #10384, #10534, #10542, #10559 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10380, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10813 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #10580, #10631, #10658, #10673, #10716, #10762, #10857, #10874 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10587, #10609, #10774 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10592 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10593 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10604, #10605, #10769 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #10689, #10728 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10621 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #10675, #10719, #10732 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718, #10727 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10694 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=0.9]` | #10652 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10698, #10699, #10782, #10787, #10790, #10794, #10806, #10812, #10829, #10832, #10837, #10838 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #10671 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10710, #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10889, #10890, #10909, #10910, #10919, #10944, #10947, #10948, #10949, #10958, #10988, #10990, #11016, #11022, #11030, #11054, #11057, #11078, #11081, #11086, #11095, #11099, #11115, #11116, #11117, #11125, #11127, #11169, #11201, #11206, #11209, #11211, #11212, #11216 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10946, #10954, #10959, #11013, #11059, #11065, #11164, #11219 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10950 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #10951, #10989, #11024, #11031, #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #11123, #11124, #11168 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #11025, #11109 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11063, #11165 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11111 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #11126, #11129, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11286, #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331, #11373, #11374, #11403 | condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450, #11452, #11463, #11482, #11498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11679 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11655 `K <- (Al<=1.5, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11609, #11621, #11677, #11682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11628, #11629, #11642, #11658 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11648 `K <- (Al<=1.3, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.5]` | #11612, #11647 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11620 `K <- (Ba<=1, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11619 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11625, #11664, #11665, #11667 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11632, #11635, #11644, #11645, #11646, #11673 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11657, #11663 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808, #11837, #11959, #11998, #12032 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11693 `K <- (Al<=0.6, ID<=7, Na<=0.1) [RHS<=1.4]` | #11737, #12175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11870, #11980 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11697, #11698, #11722, #11745, #11751, #11753, #11772, #11773, #11830, #11834, #11954, #11970, #11974, #11976, #12010, #12044, #12046, #12053, #12054, #12057, #12063, #12064, #12075, #12076, #12115, #12116, #12167 | condizione ridondante × 27 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12018, #12047, #12055, #12074, #12134 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11700, #11701, #11702, #11732, #11760, #11817, #11826, #12029, #12048, #12065, #12068, #12090, #12117 | condizione ridondante × 13 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #11704, #11835, #12094, #12163, #12164, #12169 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11708, #11771, #11823, #11866, #11958, #12024, #12031, #12121 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11710, #11918, #11925, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056, #12070, #12100, #12162 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11797, #11875, #11881, #11889, #11914, #11960, #12005, #12009, #12073, #12084, #12085, #12086, #12127, #12129, #12130, #12172 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11717, #11794, #11961, #11972, #11983, #11993, #12171, #12187 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11865 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11756, #11758, #11919, #12019, #12022, #12088, #12110, #12135 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11836, #11938, #11967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724, #11735 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11888 `K <- (Ba<=1, Ca<=2, ID<=13, Na<=1.5, Type<=0) [RHS<=1.4]` | #11725, #11937, #12006, #12007 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812, #11942 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11949, #11953, #12089, #12141 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11780, #11807, #11906 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11742 `K <- (Ca<=2, Mg<=1.5, Na<=0.9, Si<=1.2) [RHS<=1.4]` | #11739, #11774, #11814, #11815, #11816, #11885, #11887, #12023, #12049, #12114 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12151 `K <- (Al<=0.4, Mg<=0.1, Na<=1, Si<=1.5) [RHS<=1.4]` | #11743, #12097, #12102, #12149 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11744, #12082, #12152, #12153 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11746, #11747, #11768, #11770, #12150 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12098, #12099, #12104, #12105, #12106, #12154, #12155, #12161 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11749, #11824, #12027, #12028, #12072 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11750 `K <- (Ca<=2, Mg<=0.4, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12077 `K <- (Al<=0.5, Mg<=0.7, Si<=1.3, Type<=4) [RHS<=1.4]` | #11752, #11819, #11822, #11886, #11941, #12045, #12078, #12079, #12080 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #11757, #12026, #12137 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11821, #11894, #11896 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11944, #11951, #12158, #12160 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11892, #12050 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11859 `K <- (Ca<=2, ID<=15, Si<=0.4) [RHS<=1.4]` | #11775, #11863, #12043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11776, #11963, #12034, #12036 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11779 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.3, Type<=0) [RHS<=1.4]` | #11777, #11805, #11848, #11868, #11929, #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11890, #11903, #11930, #11931 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12183 `K <- (Ca<=2, ID<=4, Na<=1.5) [RHS<=1.4]` | #11781, #11796, #11810, #11860, #11882, #11911, #11989, #12124, #12126 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11783 `K <- (Al<=1.1, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11788, #11902, #11934, #11935, #11962 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11842 `K <- (Ca<=2, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11785, #11802 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11787, #11798, #11990 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11799, #11856, #11879, #11880, #11912, #11978, #11987, #12083, #12170 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11792 `K <- (Al<=1.1, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11790, #11936, #11986, #12035 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12000 `K <- (Al<=0.7, Ca<=4, ID<=3) [RHS<=1.4]` | #11795, #11800, #11869, #11871, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11872 `K <- (Al<=0.4, ID<=4, Mg<=1.4) [RHS<=1.4]` | #11801, #11873, #12001, #12002, #12132 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11804 `K <- (Ba<=1, Ca<=2, ID<=10, Na<=0.5) [RHS<=1.4]` | #11803, #11908 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11913 `K <- (Al<=0.2, Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11811, #11977 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12025 `K <- (Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1.4]` | #11813, #11897, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11818 `K <- (Al<=0.3, Ca<=2, Na<=1, Si<=1.4) [RHS<=1.4]` | #12021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11846 `K <- (Ca<=2, ID<=15, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11878 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #11845, #12008, #12033 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11832, #11833, #11946, #11947, #12060, #12091 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #11940, #12081 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11916 `K <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12052 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12051, #12071 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11909 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=1.4) [RHS<=1.4]` | #12133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #11928, #12146, #12165 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11920 `K <- (Al<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #12166 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12069, #12144 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #12125 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12066 `K <- (Al<=1.1, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=1.4]` | #12122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12067 `K <- (Al<=1, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=1.4]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12157, #12168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12191 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12196, #12197, #12201, #12204 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12247, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12209 `K <- (Al<=0.8, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12235, #12245 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12248 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12221, #12244 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12217 `K <- (Al<=0.6, Ca<=3, Si<=0) [RHS<=1.2]` | #12223, #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12234, #12265 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12261, #12266, #12267, #12274 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12230, #12231 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12411 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12386 `K <- (Ba<=0, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #12280, #12381 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12330, #12364, #12384 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12299, #12337, #12367, #12375, #12377, #12392, #12414, #12415, #12416 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12291, #12317, #12319, #12326, #12421, #12447, #12452 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12314, #12450 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12288, #12332, #12370, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12321, #12328, #12378, #12426, #12437 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320, #12418 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12295, #12296, #12440 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12301 `K <- (Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.4, Type<=1) [RHS<=1.1]` | #12300, #12305, #12306, #12334, #12335, #12358, #12374, #12385, #12393, #12395, #12410 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12333, #12336, #12338, #12376, #12391, #12394, #12397, #12398, #12417, #12434 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12406 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1) [RHS<=1.1]` | #12304, #12405 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12307, #12331, #12361, #12365, #12369 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12308, #12350, #12351, #12383, #12424 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12347, #12382, #12441 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12448 `K <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12318, #12443, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12323 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #12324, #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12342, #12344, #12407, #12408, #12409 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12366 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #12345 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12423 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12356 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.5) [RHS<=1.1]` | #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12387 `K <- (Ba<=0, Na<=0.7, Si<=0.1) [RHS<=1.1]` | #12400 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12419 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #12420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12432 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=1.4) [RHS<=1.1]` | #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12522, #12559, #12560, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12471, #12474, #12485, #12513, #12516, #12563, #12576, #12614, #12615, #12616, #12637, #12696 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 1 | #12599 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12589, #12605, #12683 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12459, #12460, #12465, #12507, #12508, #12526, #12535, #12539, #12540, #12621, #12623, #12624 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1 | #12675 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #12461, #12476, #12482, #12484, #12500, #12537, #12538, #12551, #12552, #12553, #12554, #12555, #12594, #12632, #12671, #12673, #12687 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12475, #12505, #12506, #12514, #12533, #12534, #12596, #12622, #12664, #12665, #12666, #12667, #12713, #12715 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12519, #12523, #12564, #12572, #12643, #12701, #12712 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12548 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=1]` | #12472, #12612 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483, #12558 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12490, #12491, #12530, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12669, #12670, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 19 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12481, #12492, #12611, #12702 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12520, #12521, #12524, #12562, #12607, #12610, #12644, #12679, #12681 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12487, #12528, #12529, #12704 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12489, #12703, #12719 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12597 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Type<=1) [RHS<=1]` | #12493, #12501, #12545, #12546, #12547, #12600, #12620, #12633, #12635, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499, #12556, #12565, #12697 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12584 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12525, #12663, #12668, #12691, #12692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12708, #12723, #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12710 `K <- (Al<=0.5, Ba<=1, Ca<=1, ID<=13) [RHS<=1]` | #12561, #12641 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12648, #12649, #12706 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12587, #12588, #12598, #12619, #12625, #12688 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12592, #12593, #12603, #12606 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12642, #12647, #12677, #12680 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12737, #12754, #12776, #12925, #12930, #12970, #12998 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #13001 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #12727, #12743, #12817, #12903, #12932, #12990, #13016 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12801, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #12952, #12993, #13002, #13015 | condizione ridondante × 26; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12729, #12731, #12800, #12816, #12818, #12830, #12831, #12832, #12871, #12931, #12974 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12894 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=0.9]` | #12732, #12744, #12877, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12867, #12872, #12873, #12874, #12917, #12918, #12919 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12736, #12739, #12741, #12787, #12789, #12790, #12791, #12792, #12794, #12826, #12846, #12851, #12853, #12854, #12856, #12887, #12888, #12924, #12926, #12927, #12928, #12963, #12964, #12965, #12968, #12969 | condizione ridondante × 26 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12738, #12753, #12769, #12775, #12884, #12885, #12886, #12910, #12941, #12957 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12740 `K <- (Ca<=0, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=0.9]` | #12825, #12852, #12857 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12782, #12785, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12938, #12953, #12954, #12985, #12986, #13000, #13018, #13019 | condizione ridondante × 20 |
| RHS=K, soglia 0.9 | #12757 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12803, #12807, #12808, #12811, #12836, #12838, #12839, #12841, #12849, #12882, #12944, #12947, #12955, #12958, #12961, #12977, #12982, #12992, #12996 | sbilanciata × 11; condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12760, #12762, #12772, #12778, #12780, #12797, #12799, #12802, #12804, #12809, #12827, #12829, #12870, #12881, #12916, #12988, #12991, #13014, #13017 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12764, #12779, #12869, #12989, #13012, #13013 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12912, #12942, #13008, #13009 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12770, #12771, #12911, #13004 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12783, #12810, #12959, #12980 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12898, #12901, #12956, #12979, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12822, #12823, #12842, #12900, #12935, #12936, #12937, #12976, #12994 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12821 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=3) [RHS<=0.9]` | #12819, #12895, #12897, #12899, #12933, #12975 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12889 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1.3, Na<=1.2) [RHS<=0.9]` | #12847, #12850, #12890, #12921, #12922, #12923, #12971 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12892 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12868, #12893, #12943 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13007, #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13143, #13452, #13453, #13484, #13485, #13495, #13526, #13532 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13253, #13259 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13026, #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13060, #13085, #13152, #13254, #13423, #13493, #13524, #13525, #13527, #13528, #13553 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13200, #13243, #13247, #13257, #13285, #13290, #13337, #13425, #13483, #13545, #13582 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13035, #13316 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13076, #13134, #13211, #13222, #13272, #13365 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13276 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13039, #13042, #13299, #13300, #13313, #13315, #13383, #13497, #13499, #13500 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13070, #13073, #13091, #13128, #13210, #13215, #13363 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13189 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #13041 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13539 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #13043, #13115, #13288, #13298, #13328, #13333, #13355, #13469, #13477, #13508 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13044, #13077, #13080, #13081, #13082, #13089, #13097, #13139, #13202, #13216, #13275, #13312, #13367, #13370, #13387, #13458, #13471, #13517, #13536 | condizione ridondante × 19 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13187, #13188, #13190, #13192, #13212, #13307, #13317, #13371, #13400, #13401, #13406, #13409, #13481, #13482 | condizione ridondante × 17 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13063, #13064, #13150, #13244, #13250, #13289, #13336, #13428, #13433, #13434, #13451 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13065 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13047, #13335 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13349, #13397 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13061 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13056, #13066, #13228, #13232, #13255, #13256, #13339, #13342, #13346, #13424, #13494, #13559 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13197 `K <- (Ca<=0, ID<=13, Si<=1) [RHS<=0.8]` | #13058, #13059, #13198, #13265, #13278, #13279, #13284, #13443, #13446, #13454, #13520, #13521, #13529, #13530, #13531, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.8 | #13062 `K <- (Ca<=1, ID<=15, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13258, #13338, #13426 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13475 `K <- (Al<=0.1, Ca<=1, Si<=1.3, Type<=4) [RHS<=0.8]` | #13071, #13234, #13293, #13376, #13505 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13072 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #13324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13074, #13465, #13519 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13294 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #13078 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13392, #13422, #13467, #13473, #13509, #13510, #13537, #13570 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13090, #13217, #13368, #13369, #13374, #13377, #13382, #13420, #13503 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13574 `K <- (Ba<=0, ID<=4, Na<=1.4, Si<=1.4) [RHS<=0.8]` | #13093, #13340, #13413, #13522, #13546 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248, #13296, #13326, #13357 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13168, #13174, #13236, #13318, #13408, #13561, #13568 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13099, #13101, #13102, #13249, #13304, #13512, #13567 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13121, #13208, #13220, #13347, #13421, #13460, #13461, #13514 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13390 `K <- (Ca<=1, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13136, #13137, #13194, #13195, #13348, #13399, #13557 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13474, #13478, #13479 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13155 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13114, #13116, #13165, #13297, #13306, #13311, #13417, #13496, #13511, #13563, #13564 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13118, #13140, #13141, #13351 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13219 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13221, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13206 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #13123, #13364 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127, #13398 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13126, #13310, #13331, #13384, #13513, #13566, #13569 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13133, #13319, #13320, #13358, #13359 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13583 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #13145, #13148, #13157, #13163, #13437, #13488, #13489 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13147 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13448 `K <- (Al<=0.7, Ca<=1, ID<=3) [RHS<=0.8]` | #13154, #13225 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13438, #13450 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13476 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13172 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13470, #13518 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13440 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=11, Na<=0.8) [RHS<=0.8]` | #13177, #13178, #13246, #13490, #13492 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13491 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=0.8]` | #13179, #13344, #13439 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13579 `K <- (Ca<=1, ID<=15, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13334, #13427, #13435, #13487 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13182, #13226, #13269, #13270, #13286, #13550, #13552 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13203, #13302, #13379, #13419, #13463, #13464, #13504 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13534 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13204, #13209, #13303, #13391, #13515, #13533, #13565 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13207 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13309, #13350, #13386, #13457 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13213, #13214, #13314, #13372, #13373 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13378 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #13218, #13375, #13380 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13238, #13240, #13407, #13472 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13345 `K <- (Ca<=1, ID<=15, Mg<=0.5, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13227, #13229, #13252 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13239 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #13516 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266, #13430, #13542 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13282 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=1.1) [RHS<=0.8]` | #13267, #13431, #13449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13353 `K <- (Ba<=0, Ca<=5, Mg<=0.4, Na<=0.8, Si<=1) [RHS<=0.8]` | #13305, #13362 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13354 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13321, #13325, #13385 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13360 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6, Si<=1.5) [RHS<=0.8]` | #13322, #13366, #13381 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523, #13544 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14267 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #13584, #13844, #14002, #14043, #14047, #14222, #14223, #14225 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13585, #13586, #13592, #13685, #14003, #14004, #14198, #14218 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13594, #13637, #13684, #13740, #14005, #14119, #14221 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13748, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13591, #13779 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13595, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13596, #13601, #13602, #13603, #13604, #13635, #13638, #13640, #13642, #13643, #13644, #13645, #13646, #13686, #13688, #13690, #13697, #13698, #13699, #13705, #13713, #13714, #13741, #13756, #13757, #13758, #13760, #13761, #13780, #13784, #13810, #13811, #13812, #13821, #13824, #13828, #13829, #13852, #13864, #13873, #13899, #13920, #13922, #13946, #13962, #13991, #14024, #14048, #14051, #14111, #14147, #14150, #14152, #14154, #14219, #14220, #14224, #14227, #14235, #14251, #14300, #14301, #14305, #14306, #14307, #14308, #14309, #14324, #14327 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #14202 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13701, #13804, #13891, #14127, #14132 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13608, #14133 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13611, #13725, #13731, #13875, #14059, #14269 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13839, #13886, #13947, #13989, #13994, #14041, #14139, #14243, #14270 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13618, #13727, #13728, #13749, #13752, #13753, #13770, #13772, #13939, #13972, #14112, #14157, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 19 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13729 `K <- (Al<=0.2, Ba<=1, Ca<=1, Na<=0.8, Si<=1.4) [RHS<=0.7]` | #13616, #14168 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13732, #13910, #13933, #14022, #14140, #14166, #14176, #14178, #14276 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13782 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #13620, #13676, #13980, #14025, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13672, #13674, #13675, #13790, #13820, #13901, #13921, #13950, #13976, #14259, #14297, #14302 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13949, #14007, #14077 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13781 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #13623, #13634, #13651, #13654, #13656, #13678, #13755, #13763, #13785, #13851, #13854, #13897, #13902, #13903, #13923, #13945, #13951, #13975, #14026, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14258, #14299, #14303 | condizione ridondante × 23; sbilanciata × 6 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #13745, #14232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13977 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13625, #13627, #13632, #13764, #13765, #13767, #13848, #13982, #13983, #14052 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13830 `K <- (Al<=0.3, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.7]` | #13626, #13719, #13800, #13801, #13893, #13984, #13985, #13986 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #13978, #13995, #14080, #14192, #14254 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13630 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13766, #13799 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13633, #13691, #13762, #13797, #13827, #13896, #13981, #14006, #14260 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13639 `K <- (Ca<=0, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13847 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13641, #13650, #14255 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #13659, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13648, #14121, #14231 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13712 `K <- (Ca<=1, ID<=2, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13649, #13788, #14049, #14187, #14317 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13909, #13958, #13959, #14017, #14036, #14117, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14293 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.9, Type<=1) [RHS<=0.7]` | #13660, #14212, #14248 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13881, #13884, #13935, #13936, #13938, #13966, #14066, #14096, #14271, #14273, #14278, #14314 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13746, #13754, #13831, #13872, #14234, #14257, #14326 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14011 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #13665, #13870, #13931, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #13882, #14040, #14237, #14268 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14084, #14145, #14148, #14193, #14304 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14027 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13680, #13816, #13953, #13979, #14123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14076 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #13681, #13682, #13967, #13968, #14086, #14089, #14279, #14280, #14281 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #14217 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13718 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13692, #13789, #13889, #14079, #14188, #14256 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14081, #14082 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14094, #14109 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13715 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13786, #13887 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13717 `K <- (Ca<=0, ID<=15, Na<=0.5, Si<=1.5) [RHS<=0.7]` | #13759, #13865, #14228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13798, #13894 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13733, #13841, #13905, #13907, #13932, #13960, #14019, #14118, #14155, #14158, #14165, #14177, #14275 | condizione ridondante × 8; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13738 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #14200, #14201 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13747 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #13783 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13773, #13774, #13777, #13911, #13912, #14042, #14099, #14101, #14294, #14295 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13769, #13877, #14023, #14069, #14113, #14236, #14284 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13843, #14056, #14061, #14065, #14068, #14310 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13787, #14229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13888 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13794, #13796, #14078 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802, #13825 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806, #13817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #14252 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #14261 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13832 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #13915, #14105 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #13925, #13930, #14009, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #14313 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #13834, #13867, #13940, #13941, #13942, #14018, #14021, #14062, #14067, #14116, #14274 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13879, #13943, #14286 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13859, #13862, #13878, #13906, #13908, #14115, #14137, #14141, #14160, #14206, #14285 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13842, #13913, #13914, #13934, #13988, #13993, #14138, #14290, #14316 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13973 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13855, #13898, #14149, #14185, #14189 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13916 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #13857, #13858 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14104, #14282, #14287, #14296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14161 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.7]` | #13904, #13955, #14035, #14053, #14102, #14156, #14162, #14170, #14171, #14173, #14180, #14182, #14211, #14214, #14244 | sbilanciata × 11; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13929, #13987 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13944 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #13992, #14032, #14216 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13954, #13961, #14172, #14179, #14204, #14207, #14213, #14292 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14031 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #14014, #14057, #14058, #14311 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #14063, #14064 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #14241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #14143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14181, #14215 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #14167 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #14194, #14250 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329, #14784 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14900, #14955, #14956, #15193 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14337, #14344, #14485, #14981, #15165, #15201 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14448, #14475, #14478, #14594, #15177, #15369 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14488, #14491, #14492, #14493, #14494, #14504, #14518, #14520, #14544, #14555, #14568, #14621, #14627, #14631, #14732, #14782, #14913, #14914, #15059, #15143, #15144, #15149, #15150, #15151, #15153, #15154, #15223, #15233, #15236, #15237, #15239, #15241, #15264, #15265, #15283, #15289, #15329, #15330, #15337, #15344, #15346 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14341, #14375, #14459, #14462, #14466, #14536, #14565, #14623, #14691, #14790, #14798, #14931, #15035, #15041, #15159, #15164, #15200, #15333 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14378, #14633, #14701, #14702, #15065, #15076, #15163, #15339 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357, #15359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14345, #14450, #14620, #14692, #14980, #15034, #15208, #15256 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14719 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14346, #14538, #15133, #15137, #15183, #15191, #15209 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14347, #14509, #14515, #14539, #14558, #14714, #15087, #15134, #15135, #15136, #15182, #15190, #15210 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14348, #14557, #14559, #15048, #15055, #15103 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14844, #14854, #14867, #14871, #15174 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14350, #14356, #14645, #15001 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14353 `K <- (Al<=0.5, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14352, #14369, #15004 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14646, #15123 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14366, #14414, #14481, #14599, #14647, #14838, #15173 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14359 `K <- (Al<=0.7, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14836, #15002, #15003 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14360 `K <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14830, #14832 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14362 `K <- (Al<=0.8, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14652, #14831, #14870, #15000 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14482, #14653 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770, #14829, #15005 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14370, #14644, #14673, #14840, #14843, #15172 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14371 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5) [RHS<=0.6]` | #14417, #14560, #15053, #15145, #15146, #15257 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14373, #14454, #14458, #14624, #14695, #14777, #15033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14503, #14898, #14906, #14970, #15320, #15338, #15340 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14379, #14385, #14389, #14392, #14463, #14521, #14858, #15030, #15108, #15224 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14402, #14827 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14412, #14641, #14667, #14826, #15175, #15180, #15206, #15248, #15287 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14425, #14464, #14523, #14581, #15107, #15244, #15272 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14712, #15098, #15252 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14390 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14396, #14411, #14759, #14760, #14817, #14819, #14992, #14994, #15047 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14768, #14839, #15007 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14393 `K <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14407, #14409, #14410 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15225 `K <- (Al<=1, Ba<=0, Ca<=1, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #14757, #14816, #14991, #15012, #15295 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14767 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14395, #14416, #14579, #14600, #14758, #14769, #14818, #14993 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14397, #14398, #14399, #14589, #14761, #14762, #14763, #14765, #14825, #15016, #15017, #15018, #15227, #15228, #15249, #15293, #15294 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15267 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #14400, #14437, #14582, #14585, #14587, #14764, #14822, #14823, #14851, #14918, #14995, #15011, #15023, #15246 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #15247 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14401, #14814 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14404, #14406, #14596, #14598, #14847, #15009, #15010, #15021, #15044, #15046 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14405, #14848, #15045 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14408 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.6]` | #14413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14415, #14771 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #14717, #15056, #15086 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15127 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #14421, #14423, #14424, #14428, #14431, #14432, #14435, #14443, #14444, #14524, #14525, #14526, #14580, #14610, #14611, #14668, #14713, #14756, #14799, #14859, #14863, #14919, #14920, #15049, #15112, #15114, #15132, #15205, #15230, #15231, #15242, #15243, #15251, #15270, #15271, #15273, #15277, #15379, #15384 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #14609, #14703, #15386 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14675 `K <- (Ca<=1, ID<=4, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #14426, #14429, #14446, #14468, #14469, #14591, #14820, #15008, #15105, #15109, #15126, #15167, #15365 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14427, #14766, #14821, #14835, #15106, #15229, #15232, #15245 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14430, #14467, #14590, #14671, #14850, #15280 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676, #15025 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15027 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14574, #14682, #14872 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14438 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #14617, #14741, #14742, #14800, #14803, #14924, #14932, #15078, #15079, #15093, #15188, #15299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14439, #14440, #14543, #14547, #14567, #14793, #14795, #14892, #14901, #14902, #14905, #14926, #15051, #15063, #15064, #15066, #15067, #15068, #15069, #15070, #15092, #15099, #15140, #15141, #15142, #15235, #15240, #15284, #15285, #15345, #15351, #15358 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #14541, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15032 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #14445, #14576, #14833, #15111, #15115, #15279, #15382 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15367 `K <- (Ba<=0, ID<=5, Na<=1.1, Si<=0.2) [RHS<=0.6]` | #14447, #14888, #15081 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14452 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=0.6]` | #14455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14507 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #14461, #14501, #14554, #14619, #14625, #14726, #14796, #14894, #14921, #14922, #14976, #14977, #14987, #14989, #14990, #15156, #15199, #15331, #15343 | condizione ridondante × 19 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812, #15024 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #15368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14608 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #14476, #14577, #14649, #14864, #14879 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14489 `K <- (Ca<=0, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=0.6]` | #14490, #14519, #15054, #15058, #15254, #15258 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #15212, #15310 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14938, #14953, #15037 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #15213, #15307 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14962, #15314 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14508, #14804, #14923, #14927, #14928, #14930, #15094, #15296, #15297, #15298 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15211 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14510, #14513, #14540, #15083, #15181 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #14511, #14605, #14737, #14738, #14755, #14934, #14939, #14974, #15040, #15088, #15184, #15187, #15301, #15325, #15326 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14512, #14516, #14604, #14606, #14929, #14935, #15090, #15302, #15303, #15305, #15306 | condizione ridondante × 11 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14711, #15082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #15060 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14754, #14786, #14788, #14890, #15198, #15216, #15219 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14546, #14551, #14570, #14663, #15217 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15204 `K <- (Al<=0.3, Ba<=2, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14548, #14632, #14968, #15316, #15322 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14550 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #14943, #14951, #14983, #15039, #15101 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14781 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14556, #14746, #14749, #14779, #14780, #15192, #15215, #15222 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14563 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #14907, #15052, #15350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #14704 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14578 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14583 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3) [RHS<=0.6]` | #14917, #15113 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14593 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #14680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14602, #14707, #15160, #15161, #15378, #15385 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14947 `K <- (Al<=1.1, Ba<=0, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=0.6]` | #14607, #14736, #14946, #14948, #15038, #15186, #15189 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14635 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #15323, #15342 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14638, #15019, #15028, #15116, #15117, #15119, #15169, #15178, #15291 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14824, #14997, #15020, #15120, #15170, #15292 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #15014 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14640, #14689, #14828, #14996, #14998, #15121 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14643 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14648, #15125 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869, #15364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657, #14658 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #15171 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14881 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14684, #15363 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14874, #15006, #15176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14958 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14699, #14700, #14957, #14959, #14961 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #14705, #14706, #15110, #15370 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14720, #14941, #14949, #15089, #15259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14731 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #15348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14971 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.6]` | #14735, #14743, #15185 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744, #14750, #15072, #15075 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14745, #14747, #14778, #14783, #15194, #15214, #15218 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14967 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14748, #14752, #14753, #14963, #14966, #15195, #15196, #15197, #15315, #15318, #15319, #15321 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #15102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14842, #14889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14877, #15371 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14885 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15050 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14896 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14937 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #14933, #14940, #15300, #15304 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14944 `K <- (Al<=1.1, Ba<=0, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=0.6]` | #14985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14950 `K <- (Al<=1.5, Ba<=0, Mg<=0, Na<=0.8, Si<=0.8) [RHS<=0.6]` | #14984, #14986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #15328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15269 `K <- (Al<=0, Ca<=1, ID<=15, Mg<=1.5) [RHS<=0.6]` | #15095, #15226 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15308 `K <- (Al<=0.9, Ca<=1, Mg<=0, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #15309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15466, #15484, #15561, #15569, #15610 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15435, #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15394, #15429, #15522, #15599, #15615 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15396, #15428, #15433, #15434, #15495, #15591, #15611, #15612 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15622, #15630, #15649 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15399 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #15652 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15404, #15405, #15423, #15424, #15430, #15446, #15447, #15464, #15474, #15478, #15514, #15552, #15558, #15559, #15571, #15580, #15586, #15588, #15604, #15605, #15608, #15633, #15634 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15403 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #15467, #15471, #15553, #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15458 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #15408, #15410, #15411, #15470, #15505, #15512, #15513, #15525, #15643, #15668, #15669 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15667 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.5]` | #15409, #15511 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15412 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #15451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15441, #15488, #15489, #15497, #15499, #15520, #15537, #15538 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15485 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #15417, #15418, #15426, #15483, #15490, #15507, #15550, #15562, #15568, #15573, #15574, #15582, #15583, #15584, #15585, #15589, #15597, #15598, #15665 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422, #15431, #15560, #15581 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15425, #15578 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15436 `K <- (Al<=0, Ba<=0, ID<=8, Mg<=0.1, Na<=1.1) [RHS<=0.5]` | #15440, #15473, #15527, #15593, #15594, #15596 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15644 `K <- (Al<=0, Ca<=1, ID<=5, Na<=1.1) [RHS<=0.5]` | #15439, #15472, #15504, #15592 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #15663 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #15442 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15448 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #15462, #15465, #15570, #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15449 `K <- (Ca<=0, Mg<=0, Na<=1.5, Type<=0) [RHS<=0.5]` | #15450, #15460, #15468 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15453 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #15621, #15647, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15455 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #15491, #15510, #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15624, #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15469 `K <- (Al<=0, Ba<=0, ID<=15, Si<=0.2) [RHS<=0.5]` | #15576 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15528 `K <- (Al<=0.2, Ca<=1, ID<=8, Na<=0.1, Si<=1.5) [RHS<=0.5]` | #15600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15653 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15547, #15618, #15625, #15629 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15675, #15782, #15789, #15808, #15809, #15811, #15819, #15828, #15848 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15739 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.7) [RHS<=0.4]` | #15676, #15696, #15697, #15740, #15742, #15743, #15745, #15750, #15756, #15775, #15776, #15779, #15813, #15829, #15833, #15836, #15837, #15838, #15839, #15840, #15847, #15850, #15851, #15853, #15854, #15864 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 11 |
| RHS=K, soglia 0.4 | #15727 `K <- (Ca<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=0.4]` | #15677, #15717, #15771, #15815, #15825 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15693 `K <- (Ca<=0, ID<=4, Mg<=0, Na<=0.7) [RHS<=0.4]` | #15681, #15685, #15694, #15709, #15721, #15728, #15729, #15730, #15732, #15733, #15734, #15763, #15764, #15765, #15769, #15842, #15844, #15868, #15884, #15885, #15886 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #15688 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15778, #15814, #15877 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15720 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.7, Si<=0.2) [RHS<=0.4]` | #15795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15737 `K <- (Al<=0.1, Ba<=0, ID<=14, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #15722, #15723, #15770, #15820, #15821 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15736 `K <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15724, #15768, #15822 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15735, #15873 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15791 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.4]` | #15810 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15875 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #15797, #15803, #15857, #15872 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #15805 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.6, Si<=0.7, Type<=0) [RHS<=0.4]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15806 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0.4]` | #15826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15900 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15891, #15918, #16007, #16022 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15895, #15929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15907 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15897, #15898, #15916, #15932, #16008 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.3 | #15901 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #15953 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15902 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15920, #15923, #15934, #15936, #15988, #15996, #16010 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #15905 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=0, Type<=0) [RHS<=0.3]` | #15924, #16038 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #16009, #16016, #16032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15933 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #15971, #16027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15938 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #15942, #15974 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15939 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #16003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #16033 `K <- (Al<=0, ID<=15, Na<=0.4, Si<=0.2) [RHS<=0.3]` | #15984, #16035 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15985 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.2, Type<=0) [RHS<=0.3]` | #16015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16051, #16052, #16058, #16060, #16093, #16096, #16098, #16113, #16119, #16122, #16123, #16236, #16237, #16252 | condizione ridondante × 15 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245, #16259, #16272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16067 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0) [RHS<=0.2]` | #16116, #16125, #16126, #16127, #16130, #16132, #16133, #16134, #16165, #16168, #16170, #16175, #16176, #16177, #16187, #16198, #16200, #16201, #16202, #16203, #16205, #16206, #16207, #16208, #16209, #16216, #16217, #16219, #16224, #16230, #16232, #16248, #16249, #16250, #16251 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.2 | #16225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #16169, #16171 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #16199 `K <- (Al<=0, Ba<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16483 `Ca <- (Ba<=15) [RHS<=11]` | #16479, #16480, #16481, #16482, #16484 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16505 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16501 `Ca <- (Ba<=0, Si<=1.5) [RHS<=9]` | #16493 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16494 `Ca <- (K<=1.5, Type<=3) [RHS<=9]` | #16507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16502, #16506 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512, #16534 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16513, #16525, #16536 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16515, #16516 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16519 `Ca <- (Al<=1.5, Si<=1.5, Type<=4) [RHS<=8]` | #16520, #16524 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16521, #16527 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16585, #16610, #16627 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16544 `Ca <- (Al<=1.5, Mg<=1.5, Na<=1.5) [RHS<=7]` | #16584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16548, #16586, #16608, #16614 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16549 `Ca <- (Ba<=1, K<=0.8, Si<=1.1) [RHS<=7]` | #16577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16554 `Ca <- (Al<=0.9, Ba<=0, Si<=1.5) [RHS<=7]` | #16551, #16557, #16561, #16600, #16601, #16602 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16556 `Ca <- (Al<=1.5, Ba<=0, Si<=0.7) [RHS<=7]` | #16552, #16603 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16620 `Ca <- (Al<=0.4, ID<=15, K<=0.3) [RHS<=7]` | #16558, #16559 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16591 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #16566, #16569 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16573 `Ca <- (Al<=0.9, Si<=1.5, Type<=4) [RHS<=7]` | #16574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16580 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #16581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16594, #16597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16615 `Ca <- (Al<=0.1, ID<=15) [RHS<=7]` | #16619 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16617 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16665, #16666 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16810 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16669, #16686, #16765 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16648 `Ca <- (Mg<=1.5, Si<=0.2, Type<=4) [RHS<=6]` | #16678, #16720 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16649 `Ca <- (ID<=15, K<=0.5, Si<=0.6) [RHS<=6]` | #16650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16780 `Ca <- (Ba<=0, K<=1.5, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16651, #16653, #16764 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16726 `Ca <- (K<=1.5, Mg<=1.5, Type<=3) [RHS<=6]` | #16654, #16695, #16721, #16722, #16734, #16744, #16762, #16782, #16788 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16656, #16663, #16723, #16772, #16773 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16658 `Ca <- (Al<=0.8, K<=1.3, Na<=1.2, Si<=0.9) [RHS<=6]` | #16657, #16659, #16664 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16736, #16742 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662, #16737 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16667, #16675, #16735, #16738, #16739, #16740, #16767, #16775, #16800 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16672, #16693, #16709, #16711, #16712, #16729, #16784 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16794 `Ca <- (Al<=0.7, K<=0.3, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16796 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16674 `Ca <- (K<=1.5, Na<=1, Si<=0.5, Type<=4) [RHS<=6]` | #16754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16677 `Ca <- (ID<=15, Na<=1, Si<=1.5, Type<=1) [RHS<=6]` | #16786 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16682 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Si<=1.5) [RHS<=6]` | #16783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16790 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16694 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=6]` | #16761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16725 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16728 `Ca <- (ID<=12, K<=1.3, Na<=1, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16715 `Ca <- (Ba<=0, Na<=0.3, Si<=1.2) [RHS<=6]` | #16771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16716 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #16812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16763 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16732 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16749 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.1, Type<=0) [RHS<=6]` | #16745, #16748 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16750, #16753 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16751, #16752 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16801 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #16756 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16766 `Ca <- (Al<=0.2, Ba<=2, K<=0.8, Si<=1.1) [RHS<=6]` | #16793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16802 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16803 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17116 `Ca <- (ID<=1, K<=1.5, Na<=0.7) [RHS<=5]` | #16818, #17192 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16821 `Ca <- (Al<=0.1, ID<=15, Na<=0.6) [RHS<=5]` | #16990, #17091 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17061 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #16828, #17110, #17148 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16932 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #16830, #16853, #16917, #16943, #16992, #17019, #17079, #17137 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #17041 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16833 `Ca <- (Al<=0.1, Na<=0.3, Si<=1.4) [RHS<=5]` | #16865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16836, #16838, #16901, #16905, #16910, #17092, #17143, #17160, #17168 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16881 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17114, #17194 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16909, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16844, #16921, #16923, #17154 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16898, #16997, #17125, #17159 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16846 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #16933, #17004, #17020, #17065 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16847 `Ca <- (Al<=0.2, Ba<=0, Si<=0) [RHS<=5]` | #16866, #16893, #16918, #16922, #17006, #17007, #17046 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16848 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Na<=0.9, Si<=1.5) [RHS<=5]` | #16873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17131 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16874, #17178 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16850 `Ca <- (Al<=0.8, Ba<=0, ID<=15, Na<=0.4, Si<=0.6) [RHS<=5]` | #16875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #16851, #16852, #16877, #17132 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16963 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #16858, #16966 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16861 `Ca <- (Al<=0.4, K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16951 `Ca <- (Al<=0, ID<=15) [RHS<=5]` | #16864, #16867, #16964, #16996 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16906 `Ca <- (K<=1.2, Mg<=1.5, Si<=0.5, Type<=4) [RHS<=5]` | #16869, #16870, #16924, #16925 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16871, #16883, #16884, #16907, #16911, #16955, #17000, #17017, #17107, #17175 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #17015 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.4) [RHS<=5]` | #16872, #17001, #17016, #17075 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17089 `Ca <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=5]` | #16876 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17129, #17172 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16880 `Ca <- (Al<=0.2, Ba<=2, K<=1.1, Mg<=1.5) [RHS<=5]` | #16879, #16882, #17200 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16888, #16900, #17123 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #17052 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17171 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #17156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16902 `Ca <- (Al<=1.5, Mg<=1.2, Type<=0) [RHS<=5]` | #17122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16998 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16903, #16947 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17198 `Ca <- (Al<=1, K<=0.7, Mg<=1.2, Type<=3) [RHS<=5]` | #16908, #16999, #17002, #17013, #17014, #17056, #17094, #17098, #17197, #17199 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #16914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16954 `Ca <- (Al<=0.7, K<=1.1, Mg<=1.5, Na<=0.9) [RHS<=5]` | #16926, #16957, #17105, #17146 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #16927 `Ca <- (Al<=1.5, ID<=10, Mg<=1.5) [RHS<=5]` | #17101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16929, #17033, #17142 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16930, #16946, #16994, #17078 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17037, #17038 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17023, #17032 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #17022, #17029, #17080 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16938 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #16940, #16941, #17035, #17036, #17039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16991, #17095, #17145 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16958, #17103 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959, #16960, #17115 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #17054 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16971 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16967, #16970 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16981 `Ca <- (Al<=0.8, ID<=11, Na<=0.4, Si<=1.5) [RHS<=5]` | #16976, #16977 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16980 `Ca <- (Al<=0.3, ID<=14, Na<=0.6, Si<=1.5) [RHS<=5]` | #16978 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16982, #16983 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17193 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112, #17150 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #17134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #17133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #17135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044, #17139 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17030 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17031 `Ca <- (Al<=0.7, K<=1.2, Na<=0.9, Si<=0.2) [RHS<=5]` | #17141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17051 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #17050, #17053 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17059 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17117 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17070 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.4) [RHS<=5]` | #17157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17071 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Si<=0.6) [RHS<=5]` | #17173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17085 `Ca <- (Al<=0.8, ID<=15, Si<=0) [RHS<=5]` | #17174 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #17093, #17144, #17165, #17169, #17176 | sbilanciata × 5 |
| RHS=Ca, soglia 5 | #17158 `Ca <- (Mg<=0, Na<=0.6, Si<=1.2) [RHS<=5]` | #17108 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17155 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=5]` | #17109 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17126, #17181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17127 `Ca <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.7) [RHS<=5]` | #17179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17208 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #17370, #17429, #17533 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476, #17592, #17596 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17364, #17365, #17431, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 4 | #17211 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #17222, #17594 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17212 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #17366, #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17323, #17328, #17617, #17619, #17621, #17649 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17512, #17557, #17560, #17609, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471, #17548 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17378, #17547, #17575 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17577 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #17220, #17499 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17351 `Ca <- (Al<=0, Na<=1.4, Si<=0.6, Type<=0) [RHS<=4]` | #17225, #17314, #17374, #17514, #17597, #17628 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17520 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #17230, #17505 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396, #17406 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17268 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17233 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.2, Si<=0.2) [RHS<=4]` | #17234, #17236, #17265 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17585 `Ca <- (ID<=15, K<=0.4, Na<=1, Si<=0.3) [RHS<=4]` | #17237, #17272, #17582, #17635 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17475, #17478, #17486, #17534, #17591 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17397, #17398, #17399 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17408, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17242 `Ca <- (Al<=0.1, K<=0.3, Na<=0.1, Type<=0) [RHS<=4]` | #17593, #17673 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243, #17297, #17496 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17245, #17285, #17334, #17363, #17393, #17435, #17519, #17610 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17335, #17342, #17445, #17447, #17461, #17464, #17531, #17666 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17357, #17456 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17337, #17358, #17360, #17362, #17450, #17459, #17501, #17529, #17564, #17668, #17671 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17250, #17465, #17527, #17532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17543 `Ca <- (K<=0.9, Mg<=1.5, Na<=1, Type<=2) [RHS<=4]` | #17252, #17258, #17325, #17470, #17555, #17563, #17654 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17376, #17387, #17388, #17416, #17549, #17562, #17603, #17644, #17653 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17256, #17279, #17420, #17472, #17473 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17257, #17327, #17424, #17652 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17259, #17394, #17395, #17626 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17262 `Ca <- (Al<=1, ID<=14, K<=1.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #17263, #17266 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17269 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17271 `Ca <- (Al<=0.3, ID<=15, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17558 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=4]` | #17273, #17275, #17336, #17448, #17457, #17460, #17565, #17667 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17274, #17277, #17278, #17321, #17324, #17326, #17330, #17338, #17443, #17444, #17446, #17451, #17467, #17468, #17469, #17510, #17530, #17544, #17545, #17556, #17561, #17636, #17637, #17669, #17672 | condizione ridondante × 17; sbilanciata × 8 |
| RHS=Ca, soglia 4 | #17281 `Ca <- (Ba<=2, K<=1.5, Mg<=0, Na<=1.4, Si<=1.1) [RHS<=4]` | #17511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17286 `Ca <- (Al<=0.1, K<=1.1, Na<=1, Si<=0.4, Type<=2) [RHS<=4]` | #17299, #17513 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17493 `Ca <- (K<=0.3, Na<=1.5, Si<=0.2, Type<=0) [RHS<=4]` | #17289 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17304 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17291, #17300, #17303, #17305 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17675 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #17313, #17676 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17315, #17485 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17320 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #17318, #17427, #17602, #17620 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17611 `Ca <- (Al<=1.2, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17322, #17598, #17601, #17615 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17604 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #17340, #17640 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17341, #17361, #17382, #17384, #17462, #17553, #17605, #17641, #17642, #17646, #17655, #17670 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17377 `Ca <- (Ba<=2, K<=1.5, Mg<=1.2, Na<=0.2) [RHS<=4]` | #17343, #17390, #17606, #17645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17345, #17354, #17355 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613, #17674 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17371 `Ca <- (K<=1.3, Na<=0.5, Si<=0.1) [RHS<=4]` | #17480 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17546 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=4]` | #17375, #17379, #17383, #17391 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17405 `Ca <- (Al<=0.2, ID<=15, Na<=1.5, Si<=0.2) [RHS<=4]` | #17400 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17541, #17542, #17665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17414 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=4]` | #17415, #17418, #17622, #17623, #17639 | sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17425, #17474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17449, #17528 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17481 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Si<=0.5) [RHS<=4]` | #17497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17488, #17495, #17500 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17507, #17632, #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17574 `Ca <- (ID<=15, K<=0, Na<=0.7) [RHS<=4]` | #17506, #17587 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17570 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #17509 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17580 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17584 `Ca <- (ID<=14, K<=0.4, Na<=1.1, Si<=0.3) [RHS<=4]` | #17657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17590 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629, #17630 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #17680, #17723, #17764, #17918, #17993, #18234, #18238, #18239, #18257, #18401, #18634, #18639, #18659, #18688, #18724, #18969, #18981, #19014, #19081 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17681, #17682, #18632, #19009, #19016, #19069, #19070 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17965, #18755 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17686, #17769, #17770, #17984, #18293, #18303, #18473, #18506, #18713 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18503 `Ca <- (ID<=13, K<=1.5, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17685, #17988, #17992, #18292, #18300, #18507, #18509, #18705, #18706 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #17687, #17963, #18753 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #17699, #18070, #18099, #18210, #18334, #18338, #18439, #18565, #18773, #18793, #18915 | condizione ridondante × 8; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #18078, #18213, #18687, #18938, #18939, #18942, #18948, #18977 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18316 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17692, #17693, #17788, #18012, #18028, #18336, #18514, #19042, #19122 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18866 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #19080, #19135, #19136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17696, #17701, #17932, #17942, #18209, #18346, #18559, #18560, #18790 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #17703, #17721, #18216, #18276, #18410, #18546, #18742, #18780 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #18349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17705 `Ca <- (Ba<=1, ID<=5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18297, #18306, #18581, #18929, #18930 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17771, #18309 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17775 `Ca <- (ID<=13, K<=0.6, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17707, #18957 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #19103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17712, #17713, #18860, #18861, #18863, #18864, #18865, #19104, #19112 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #17714, #18494, #18643, #18645, #18761, #18887 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17892, #17913, #17916, #17917, #18138, #18150, #18166, #18180, #18218, #18222, #18225, #18249, #18252, #18255, #18264, #18265, #18418, #18593, #18595, #18808, #18835, #18973, #18978, #18982, #18985, #18993, #18998, #19074, #19089, #19090, #19091 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #18077, #18932, #18956, #18974, #18976, #18980, #18983, #18989, #18990, #18991 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18954, #18987, #18999 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17866 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.9, Type<=0) [RHS<=3]` | #17722, #17898, #17900 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18638 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #17725, #18874, #18878 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726, #17730, #17741, #19015, #19021 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17727, #17729, #19095 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #17728, #17732 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18669 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #17731, #17733 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #17734, #17737, #17855, #18670, #19100 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18482 `Ca <- (ID<=14, K<=0.5, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17857, #17858, #17859, #18483, #18664, #18667, #18672, #18872, #18886, #19007, #19022, #19030, #19031, #19099 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17738, #18476, #18477, #18478, #18671, #18888, #19012, #19025, #19029 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #17848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17740, #17961, #17962, #18312, #18367, #18662, #18665, #18854, #18885, #19096 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17742, #17743, #17853 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #17744, #17745, #17746, #17854, #18881, #19098, #19101 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18006, #18155, #18371, #18385, #18388 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18162 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17752, #17955, #18270, #18271, #18272, #18422, #18474, #18602, #18674, #18738, #18739, #18740, #18750, #18853, #18868, #18877, #18994, #19108, #19109 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 3 | #17753 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #18373, #18383, #18384 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18890 `Ca <- (ID<=12, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=3]` | #17755, #18164 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18488, #18889 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19033 `Ca <- (Ba<=1, ID<=7, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=3]` | #17757 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17763, #17765, #17766, #17768, #17880, #17893, #17894, #17895, #17907, #17908, #17909, #18358, #18360, #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17882, #17884, #17899, #17901, #18243, #18323, #18572, #18575 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #19137 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17772, #17979, #18291, #18703, #18709 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17773, #17990 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18511 `Ca <- (ID<=15, K<=0.5, Mg<=0.3, Na<=1.3) [RHS<=3]` | #17776, #17777, #18298, #18302, #18510, #18512 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18241 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=3]` | #17781, #17782, #17783, #17787, #18029, #18242, #18244, #18258, #18329, #18515, #18521, #19116, #19123 | condizione ridondante × 7; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18576 `Ca <- (Al<=0.1, K<=0, Na<=1.3, Si<=0.4) [RHS<=3]` | #17784 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18173 `Ca <- (K<=0.9, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=3]` | #17793, #17794, #17897, #18107, #18184, #18188, #18208, #18676, #18787, #19114 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #18433, #18545, #18680, #18689, #18910, #18917, #18921, #18922, #18926 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17796, #17797, #17798, #17806, #17810, #17811, #17929, #18031, #18044, #18064, #18113, #18114, #18147, #18151, #18683, #18819, #18828, #18893, #18895, #19039 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17799 `Ca <- (Ba<=2, Mg<=0.4, Na<=1.1, Si<=1, Type<=2) [RHS<=3]` | #17800, #17804, #17807, #17821, #18896, #18897, #18898, #18902, #18913, #18928 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18194 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.1, Na<=1, Type<=1) [RHS<=3]` | #17801, #17803, #17823, #18192, #18900, #18961 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17802, #17824, #17952, #18062, #18412, #18549, #18557, #18566 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18520 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #17805, #18513, #18518, #18523, #18677, #19040 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18417 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #17808, #17957, #18405, #18406, #18555, #18567, #18816, #18831 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17809 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #17822, #18444 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18178 `Ca <- (K<=1.1, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=3]` | #17813, #17815, #17816, #18137, #18139, #18146, #18179, #18250, #18253, #18833, #18834, #18836 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18830 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17814, #17950, #18167, #18177, #18248, #18404, #18440, #18463, #18464, #18519, #19035 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18266 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18596, #18648 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17818, #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18556, #18820, #18924 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18907 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.7, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17825, #17831 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18102, #18274, #18314, #18335, #18350, #18779, #18802, #19041, #19058 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #17829, #18095, #18096, #18894, #18899, #18903, #18911 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18424, #18425, #18432 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18840 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17832, #17833, #17935, #17936, #18052, #18063, #18103, #18104, #18127, #18130, #18134, #18135, #18136, #18142, #18143, #18172, #18181, #18185 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17834, #17923, #17938, #17939, #18018, #18019, #18026, #18032, #18041, #18045, #18048, #18085, #18089, #18090, #18097, #18101, #18183, #18187, #18437, #18627, #18805 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #17997, #18002, #19006 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17836 `Ca <- (Al<=0.6, ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18368 `Ca <- (Al<=0.5, ID<=10, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #17838, #17839, #17840, #18369, #18376, #18390 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17842, #17844 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18635, #18876 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17846, #17847, #18377, #18378, #18396, #19019 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17850 `Ca <- (Al<=1, ID<=10, K<=1.5, Na<=1.2, Si<=0.2) [RHS<=3]` | #17849, #17851 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #17852, #17856 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18236, #18619 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17862, #17915, #18015, #18056, #18251, #18661, #18986, #19075, #19084, #19085, #19092, #19133 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17865 `Ca <- (Al<=0.1, K<=0.3, Na<=1.3, Si<=0.7, Type<=0) [RHS<=3]` | #17868, #17896 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17873, #17876 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18361, #18608, #18618 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17888 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17877 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17879, #18603 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18850 `Ca <- (ID<=2, K<=0, Na<=1.5) [RHS<=3]` | #17883, #18574, #18640, #18851, #18882 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17885, #17931, #17934, #18100, #18442, #18601, #18655 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17886 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18254 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Si<=0.1) [RHS<=3]` | #17889, #18240, #18256, #18807, #19001 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18223 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18230, #18609, #18610, #18615 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18237, #18616 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17911 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17956, #18083, #18084, #18087, #18091, #18092, #18098, #18429 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18842 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18333, #18345, #18745, #18746, #18748, #18781, #18782, #18783, #18809, #18841, #19059, #19060, #19061, #19119 | condizione ridondante × 21; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #17922, #18038, #18129 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17924, #17937, #17945, #17946, #17947, #18053, #18054, #18055, #18086, #18093, #18153, #18527, #18541, #18543, #18554 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17925, #17951, #18058, #18116, #18140, #18846 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17926, #18148, #18149, #18247, #18447, #18461, #18517 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18059, #18125, #18690, #19130 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #17928, #18068, #18526, #18536, #18544, #18817, #18843 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17930, #18040, #18170, #18430, #18431, #18441, #18458, #18551, #18552, #18623, #18624, #18625, #18682, #18803, #18919, #19034, #19121 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17940, #18021, #18030, #18073, #18094, #18109, #18126, #18409, #18436 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #17941, #18046, #18047, #18049, #18057, #18074, #18108, #18118, #18128, #18168, #18182, #18435, #18553, #18811, #18826, #19118, #19128, #19129, #19131, #19132 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17943 `Ca <- (Ba<=1, K<=1.5, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=3]` | #18547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #17954, #18069, #18141, #18414, #18445, #18446, #18564, #18844, #18923, #18927 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17953 `Ca <- (Ba<=2, K<=1.5, Mg<=0, Na<=1.5, Si<=0.5) [RHS<=3]` | #18542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18112 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.9, Si<=0.6, Type<=4) [RHS<=3]` | #17958, #18124, #18460, #18920 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19032 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=3]` | #17959, #17995 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985, #18381, #19002, #19005 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #18697 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17969, #18468, #18470, #18471, #18498 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #17970, #18287, #18469, #18699 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17974 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17981 `Ca <- (Al<=0.8, ID<=15, Mg<=0.3, Na<=1.3) [RHS<=3]` | #17975, #17980, #17986, #17989, #18711 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #17978, #18007, #18374, #18400 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18288, #18289, #18500, #18710 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18295, #18296, #18704 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18004, #18479 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18005 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #19026, #19028 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18269, #18353, #18415, #18456, #18730, #18943, #18996, #19086 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18011, #18088, #18620, #18908, #18964, #18966, #19047, #19050 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18013, #18014, #18024, #18191, #18204, #18206, #18322, #18331, #18354, #18765, #18771, #18772, #18774, #18799, #18800, #18958, #18963, #18965, #18967, #19045, #19048, #19051, #19062 | condizione ridondante × 20; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18169 `Ca <- (K<=0.2, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=3]` | #18022, #18027, #18035, #18071, #18621, #18622, #18626, #18678, #18686, #18693, #18694, #18767, #19038, #19120, #19127, #19134 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18751 `Ca <- (K<=0.2, Mg<=1.5, Na<=1, Type<=2) [RHS<=3]` | #18023, #18190, #18207, #18328, #18768, #18769, #18770, #18788, #18792, #18962 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19094 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=3]` | #18033, #18203, #18318, #18320, #18537, #18936, #18946, #18947, #18949, #18979, #19115 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18217, #18749, #18785, #18789, #18794, #18795, #18796, #18798, #18821 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18443 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18685 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=1, Type<=3) [RHS<=3]` | #18075, #18538, #18916 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18076, #18524, #18525, #18539, #18540, #18548, #18801, #18918 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18992 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.4, Type<=3) [RHS<=3]` | #18079, #18120, #18121, #18122 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18080, #18081, #19000 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18156 `Ca <- (ID<=15, K<=0.3, Na<=1.4, Si<=0.6, Type<=1) [RHS<=3]` | #18158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19027 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18285 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18160 `Ca <- (ID<=15, K<=0.2, Na<=0.8, Si<=1, Type<=1) [RHS<=3]` | #18280, #18281 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18161 `Ca <- (ID<=15, K<=1.5, Na<=0.2, Si<=0.5, Type<=1) [RHS<=3]` | #18163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #18733, #19126 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18176, #18215, #18324, #18326, #18462, #18691, #18797, #19044, #19055, #19056, #19057, #19065, #19125 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18189 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18652, #18735, #18784, #18959, #18960 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18195 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #18196, #18197, #18198, #18200, #18201, #18211, #18212, #18214, #18791, #18901, #18904, #18905 | sbilanciata × 9; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18199 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.3, Type<=3) [RHS<=3]` | #18906, #18968 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18407 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #18202, #18528, #18529, #18530, #18531, #18532, #18533, #18534, #19049, #19066 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18205, #18317, #18325, #18347, #19043, #19046, #19063, #19064 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18267 `Ca <- (Ba<=0, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18220, #18594, #19072 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18658 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18226 `Ca <- (Al<=0.2, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #19076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #18233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #18235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18275, #18351, #18352 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18277, #18278, #18321, #18340, #18342 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18279, #18747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19068 `Ca <- (Al<=0.9, ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=3]` | #18282, #19067 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18311 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.1, Type<=1) [RHS<=3]` | #18284, #18372, #18386, #18387, #18389 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18504 `Ca <- (ID<=13, K<=1.4, Mg<=0.9, Na<=1.2) [RHS<=3]` | #18286, #18495, #18707, #18715 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18290 `Ca <- (ID<=15, K<=1.4, Mg<=1.5, Na<=0.4, Si<=1.4) [RHS<=3]` | #18702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18505 `Ca <- (ID<=9, K<=1.5, Mg<=1, Na<=0.4) [RHS<=3]` | #18294 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18492 `Ca <- (ID<=13, K<=0.9, Mg<=1, Na<=1.3) [RHS<=3]` | #18299, #18301, #18493, #18496, #18592, #18716, #18760, #18763, #18764 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18305 `Ca <- (Ba<=1, ID<=7, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=3]` | #18584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18307 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.3, Si<=1.4) [RHS<=3]` | #18308, #18585, #18712, #18718 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18558, #19083, #19087, #19088 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18363 `Ca <- (Al<=0.2, K<=0.1, Si<=0.4, Type<=0) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #19071 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18563, #18818, #18925 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #18457, #18459, #18681, #18684, #18914 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475, #18502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18891 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #18668 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #18490 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18491 `Ca <- (ID<=13, K<=1.4, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18589 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18631, #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18568 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #18570, #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18698 `Ca <- (Al<=0.3, ID<=15, K<=0.9, Mg<=1, Na<=1.5) [RHS<=3]` | #18583, #18714, #18869 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18586 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18588 `Ca <- (Al<=0.9, Ba<=0, ID<=14, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18591, #18762 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18717 `Ca <- (Al<=0.8, ID<=15, K<=0.6, Mg<=1.5, Na<=0.7) [RHS<=3]` | #18590, #18696 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18641, #18642, #18870, #18883, #19018 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 3 | #18637 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Na<=0.3) [RHS<=3]` | #18629, #19008, #19013, #19102 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18649 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.3, Type<=0) [RHS<=3]` | #18650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18845, #18935 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18984 `Ca <- (Al<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18692 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18700 `Ca <- (Al<=0.6, ID<=15, K<=1.5, Mg<=1, Na<=1.1) [RHS<=3]` | #18708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18951 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18752, #18952 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18859 `Ca <- (Al<=0.7, ID<=15, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #18862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #19024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18953 `Ca <- (Al<=0.8, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19004 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Si<=1.1) [RHS<=3]` | #19113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19183, #19195, #19196, #19197, #19209, #19213, #19223, #19225, #19261, #19262, #19271, #19326, #19327, #19331, #19333, #19335, #19336, #19445, #19453, #19564, #19592, #19597, #19656, #19662, #19707, #19723, #19726, #19728, #19733, #19736, #19752, #19762, #19765, #19908, #19914, #19997, #19999, #20004, #20121, #20123, #20126, #20178, #20186, #20188, #20332, #20412, #20417, #20502, #20523, #20528, #20570, #20624, #20635, #20636, #20665, #20666, #20675, #20676, #20794, #20832, #20837, #20845, #20853, #20878, #20880, #20895, #20899, #20900, #20904, #20916, #20934, #20935, #20961, #20986, #20988, #20996, #21035, #21059, #21077, #21083, #21094, #21097, #21135, #21154, #21173, #21181, #21264, #21303, #21329, #21330, #21410, #21415, #21417, #21430, #21446 | condizione ridondante × 93; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #19176, #19236, #19438, #19441, #19447, #19602, #20175, #20444, #20470, #20495, #20793, #20891, #20897, #20936, #20939, #21022, #21278, #21412, #21416, #21419, #21424 | condizione ridondante × 21 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19202, #19654, #20447, #20778, #21268, #21398, #21504 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19148, #19415, #19692, #19720, #19724, #20176, #20179, #20959, #21004, #21036, #21129, #21308 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19146 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1, Type<=1) [RHS<=2]` | #19150, #19404, #19419, #19430, #19446, #21461, #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19147 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19154, #19403, #19738, #20606 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20892 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #19151, #19432, #19439, #20441, #21405, #21407, #21463 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19155, #19156, #19235, #19416, #19437, #20792, #20885, #21018, #21404 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19618 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19920, #19967, #21311 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #21160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #19713, #21389 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19725, #19734, #19735, #21374, #21386, #21388, #21521 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19165, #19167, #19168, #19664, #19670, #19678, #19681 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19680, #21013, #21162 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180, #19240, #19256, #19690, #19717, #19727, #19730, #19732, #20796, #20798, #21003, #21020, #21021 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19175, #19645, #19646, #19663, #21040 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19177, #20471 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #21370 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19179 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #19189, #19348, #19351, #19352, #20330, #20671, #20708, #20723, #20724, #20760, #20775, #21348, #21444 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19911, #20524, #20560 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #19528, #19839, #19894, #20056, #20057, #20058, #20718, #20721, #20722, #20925, #21100, #21131, #21248, #21332, #21336 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19187, #19345, #19346, #19349, #19350, #19354, #19756, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #19924, #19991, #19992, #20345, #20380, #20389, #20504, #20507, #20615, #20715, #20716, #20761, #21134, #21316, #21321, #21325, #21478, #21495, #21497, #21538, #21555 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19492, #19515, #19996, #20341, #20352, #20513, #20571, #20582, #20927, #21098, #21133, #21144, #21327, #21328 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #19200 `Ca <- (Al<=0.8, Ba<=1, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19705, #20450 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19285, #19706, #21423, #21559, #21563 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20487 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #19203, #19397, #20168, #20488, #20529, #21272, #21514, #21515 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #20485 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #19204, #19266, #19268, #19269, #19276, #19277, #19406, #19407, #19408, #19431, #19714, #20111, #20164, #20165, #20166, #20167, #20169, #20172, #20394, #20443, #20498, #20530, #20531, #20532, #20534, #20535, #20537, #20538, #20539, #20543, #20544, #20960, #21267, #21269, #21400, #21409, #21509, #21519 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19205, #20791, #20803 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19206, #19704, #20425, #21380 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19207 `Ca <- (ID<=11, K<=1.3, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19215, #19216, #19217, #19290, #20913 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19208, #19417, #19427, #20174, #20369, #20484, #20499, #20542, #20838, #20888, #20949 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19228 `Ca <- (ID<=15, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19210, #19214, #19295, #19310 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19614, #19617, #19623, #20448, #20547, #20633, #20814, #20879, #20912, #20993, #21073 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #20632, #20640, #20641, #20646, #20652, #20811, #21006, #21078 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19219, #19226, #19227, #19305, #21024, #21090 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19222 `Ca <- (ID<=10, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #19220, #20808, #21023, #21032, #21034 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #19224, #19286, #20180, #21465 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19258, #19259, #19260, #19679, #19700, #19701, #19702, #21285, #21292, #21293, #21306 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19233, #21394 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234, #19669, #19672, #19674, #20468, #21289 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19237 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19238, #19659, #19660, #19675, #20419, #20449, #20782, #20783, #20987, #20989, #20990, #21072, #21284 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20810 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #19239, #19243, #19249 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19242 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.8, Na<=1.5, Si<=1.5) [RHS<=2]` | #19244, #19246 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19610 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19245, #19607, #19612 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19247 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19253, #19686 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19693 `Ca <- (Al<=0.8, ID<=15, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19250, #19252, #19696, #19697, #19698 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21092 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19251, #20459, #20797, #20813, #21012, #21033 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20453 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.8) [RHS<=2]` | #19254, #19668, #19689, #19691, #21288, #21299 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19257, #19684, #19699, #20454, #21295 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19263, #19279, #19473, #19493, #19514, #19544, #19545, #20415, #20473, #20561, #20569, #20590, #20839, #20844, #20910, #20928, #20929, #20948, #20954, #20958, #21071, #21086, #21511 | condizione ridondante × 23 |
| RHS=Ca, soglia 2 | #19330 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #19264, #19265, #19341, #19343, #19358, #19468, #19504, #19550, #19571, #19572, #19576, #19590, #19767, #19768, #19775, #19787, #19807, #19817, #19877, #19878, #19883, #19884, #19916, #19917, #19918, #19928, #19930, #19931, #19933, #19939, #19940, #19994, #20128, #20288, #20289, #20355, #20358, #20361, #20362, #20364, #20375, #20403, #20405, #20554, #20557, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20840, #20841, #20861, #20865, #20875, #20876, #20907, #20962, #20968, #20969, #20970, #20971, #20972, #20973, #20984, #21147, #21149, #21158, #21159, #21258, #21361, #21367, #21392, #21426, #21458, #21488, #21489, #21491, #21492, #21525, #21552, #21553, #21554 | condizione ridondante × 86 |
| RHS=Ca, soglia 2 | #19565 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #19272, #19566, #19781, #19824, #19828, #19867, #20302, #20906, #21530, #21540 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19273, #19274, #19568, #19569, #19657, #20824 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19275, #19339, #19378, #19519, #19537, #19556, #19559, #19561, #19588, #19589, #19593, #19658, #20007, #20008, #20013, #20051, #20062, #20084, #20088, #20096, #20101, #20102, #20109, #20503, #20517, #20587, #20588, #20592, #20834, #20835, #20854, #20855, #20856, #20858, #20867, #20869, #21334, #21335, #21431, #21432 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280, #20496, #21282, #21512 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19281 `Ca <- (Ba<=1, ID<=1, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20116, #20395, #20497, #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20933 `Ca <- (ID<=1, K<=0.3, Si<=1.1, Type<=0) [RHS<=2]` | #19284, #19655, #19740, #19741, #19742, #20114, #20396, #20422, #20602, #20779, #21413, #21418, #21422, #21505, #21558, #21560, #21562 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19289 `Ca <- (ID<=14, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19287, #19288, #19291, #19292, #19293, #19294, #19307, #19308, #19309, #19603, #19604, #19605, #19606, #19613, #20390 | sbilanciata × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19298 `Ca <- (ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #19296, #19297, #19299, #19302, #19608 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19688 `Ca <- (Al<=0.8, ID<=10, K<=0.4, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #19300, #19301, #19303, #21298 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20427 `Ca <- (ID<=9, K<=0.4, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19304, #19609, #19611 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19653 `Ca <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #19306, #19709, #19710, #21174, #21420, #21561 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19311 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19312, #19313, #19315 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #19316, #19318, #19319, #19320 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19317, #20780, #20998, #21165 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19355, #19356, #19357, #19418, #19442, #19443, #19577, #19578, #19594, #19595, #19596, #19622, #19731, #19870, #19907, #19936, #20320, #20381, #20382, #20386, #20478, #20479, #20766, #20771, #20826, #20833, #20884, #20978, #21005, #21111, #21324, #21358, #21365, #21481, #21537, #21556 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19340, #19380, #19382, #19384, #19769, #19819, #19820, #19821, #19823, #19863, #20009, #20077, #20089, #20200, #20204, #20222, #20223, #20224, #20226, #20286, #20674, #20689, #20705, #20752, #20768, #20857, #21189, #21217, #21218, #21219 | condizione ridondante × 29; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19383, #19387, #19456, #19496, #19772, #19806, #19822, #20079, #20225, #20233, #20234, #20235, #20290, #20730, #20733, #20734, #20745, #20860, #20966, #20982, #21187, #21192, #21536 | condizione ridondante × 25 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #19851, #19852, #19853, #19903, #19904, #19927, #19966, #20100, #20306, #20866, #20871, #20872, #20873, #20963, #21186, #21243, #21244, #21257 | condizione ridondante × 10; sbilanciata × 8 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19360, #19829, #20553, #20623, #20777, #21557 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19362, #20035, #20049, #20050, #20072, #20082, #20083, #20095, #20106, #20107, #20585, #20596 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20707 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=2]` | #19363, #19364, #19373, #19381, #19393, #19394, #19525, #19526, #19813, #19830, #19832, #20026, #20052, #20067, #20078, #20271, #20272, #20274, #20275, #20706, #20711, #20725, #20741, #20742, #21184, #21223, #21235 | condizione ridondante × 17; sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19365, #19366, #19367, #19458, #19469, #19499, #19500, #19506, #19521, #19522, #19523, #19524, #20005, #20019, #20022, #20023, #20045, #20068, #20069, #20070, #20103, #20104, #20194, #20239, #20583, #20667, #20668, #20681, #20709, #20753, #20852, #20981, #21182, #21194, #21195, #21196, #21197, #21198, #21203, #21224, #21249, #21524 | condizione ridondante × 42 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19368, #19369, #19370, #19371, #19488, #19491, #19513, #19557, #20207, #20208, #20591, #20743, #20756, #21183, #21233 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #19854 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19372, #19388, #19891, #20091, #20094, #20099, #20210, #20261, #20595, #20673, #20677, #20687, #20704, #21208, #21241 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059, #20196 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19385, #19770, #19801, #19803, #20219, #20221, #20236, #20693, #20759, #20776, #21190, #21215 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #21191, #21221, #21528 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19389, #19531, #19810, #19838, #19888, #20020, #20021, #20028, #20033, #20034, #20036, #20092, #20105, #20216, #20303, #20584, #20586, #20686, #20750, #21209, #21210, #21213, #21240, #21346, #21347 | condizione ridondante × 19; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #19390, #20122, #20124, #20125, #20138, #20140, #20143, #20145, #20147, #20148, #20149, #20151, #20155, #20156, #20159, #20162, #20187, #20189, #20190, #20191, #20243, #20244, #20248, #20249, #20252, #20254, #20263, #20264, #20265, #20266, #20278, #20279, #20309, #20310, #20311, #20314, #20315, #20316, #20317, #20318, #20574, #20589, #20594, #21124, #21127, #21225, #21226, #21242 | condizione ridondante × 48 |
| RHS=Ca, soglia 2 | #20702 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #19391, #19759, #20075, #20090, #20260, #21239 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #19392, #20030, #20065 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19490, #19527, #19529, #19530, #19553, #19563, #19840, #19841, #19843, #19848, #19849, #19850, #20015, #20206, #20295, #20296, #20297, #20298, #20312, #20343, #20720, #20749, #21246 | sbilanciata × 15; condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #19396, #19472, #20163, #20313, #20597, #21067, #21126, #21139, #21255, #21256 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19399, #19400, #19413, #19423, #19429, #19440, #20941, #20943, #20947, #21411 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21000 `Ca <- (Al<=0.8, ID<=14, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19402, #19666, #21286, #21471 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19405 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #19708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19412 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #19409, #20946 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19424 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19410, #20945, #20950, #20955, #20956 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19411 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #20944 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20171 `Ca <- (ID<=15, K<=0.2, Na<=0.2, Si<=0.3, Type<=0) [RHS<=2]` | #19421, #19435, #20951, #21462, #21467 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19433 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #19422, #19739 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #19428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #20177, #20894, #20898, #21265, #21414 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19449 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19941, #20120 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21427 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484, #19976, #20325, #21546 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19452 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #20118, #20130 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19483 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #19454, #19474, #20153, #20253, #21227, #21228, #21253 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #19812, #20184, #20581 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #19457, #19462, #19481, #20108, #20334, #20336, #20350, #20575, #20593, #20727, #20763, #21118, #21201, #21202, #21222, #21339 | sbilanciata × 9; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19459, #19753, #19755, #20326, #20333, #20346, #20662, #21199, #21200, #21204, #21455 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #19461, #19476, #19477, #19479, #20338, #21122, #21138, #21251, #21252, #21254 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19757, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19464 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #19501, #19792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19465 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=1.5, Type<=5) [RHS<=2]` | #20351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19495, #19516, #19533, #19551, #19837, #19881, #19900, #20055, #20080, #20579, #20755 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #21354 `Ca <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19912, #19945, #19968, #19969, #19970, #19985, #19987, #20136, #20321, #20322, #20359, #20363, #21425 | condizione ridondante × 11; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19478, #20146, #20150 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19480, #19510, #19554, #19890, #20259, #20726 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #19815, #20040, #20047, #20197, #20199, #20273, #20737, #20739 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19486 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=0) [RHS<=2]` | #19979, #20160 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19546, #19885, #20081, #20209 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21500 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19503, #19788, #19857, #19892, #20220, #20228, #20229, #20231, #20267, #21188, #21216, #21230, #21529 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #19895, #20408, #21434 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19507, #19543, #19548, #20044, #20060, #20085, #20086, #20087, #20664, #20713, #20738, #20744, #20757, #21180, #21231, #21234 | condizione ridondante × 8; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19793 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19555, #19791, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19517, #19536, #20071, #20344, #20506, #20921, #21132, #21333, #21337, #21341, #21349, #21436, #21449, #21451, #21452 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19520, #19535, #19811, #20262, #20329, #20331, #20510, #20512, #20558, #20685, #20703, #20754, #20924, #20926, #21101, #21102, #21104, #21105, #21106, #21119, #21125, #21350, #21438, #21443 | condizione ridondante × 21; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19558, #20700, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19538 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #20006 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19773, #19856, #19859, #19882 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19896, #19897, #19898, #19901, #20093, #20270, #20304, #20736, #20740 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19552 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #19982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19560, #19905 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19562, #20410, #20578, #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19580, #19583, #19598 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19600, #19601, #20139, #20141, #20319, #20480, #20848, #20849, #21116, #21541 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #20659, #21310 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19665, #20997 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21171 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19642 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19631, #21037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19634, #21011, #21015, #21161, #21163 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #21016, #21164 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #19636, #19650, #19716, #19719, #19721, #19722, #19743, #20494, #20500, #21039, #21385, #21390, #21397 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #19638, #19641, #21031, #21038, #21167, #21169, #21172 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #21029, #21168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #19652, #21377 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #19667, #20436, #20437, #20438, #20607, #20608, #20781, #21001, #21008, #21080, #21178, #21287, #21290, #21309 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435, #20643, #20649, #21262 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19673, #20789, #20819, #20820, #21291 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21294 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #19676, #19677, #19682, #19703, #21296, #21300 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19683, #19687, #21297 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21307 `Ca <- (Ba<=0, ID<=15, K<=0.9, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19694, #20628, #20629, #21304 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20800 `Ca <- (Al<=0.5, Ba<=0, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=2]` | #19695, #21305 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711, #21379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19715 `Ca <- (Al<=0.8, ID<=8, K<=0.2, Mg<=1.5, Si<=0.3) [RHS<=2]` | #20472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #19747, #21381 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001, #21214 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20000, #20002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #20003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19761 `Ca <- (Al<=1.2, K<=0, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #19763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19778, #19861, #19874, #20010, #20011, #20066, #20201, #20202, #20205, #20300, #20301, #21193, #21205, #21526 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #21533 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20211, #21549 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20384, #21207 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19794, #19923, #19965, #19971 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19808 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19798, #19809, #20218, #20656, #20658, #20692, #20758 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20697 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #19800, #19804, #20230, #20694, #21220 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19802, #19893, #20657, #20696, #20698 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #20039, #20198, #20258 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #19818, #19902, #20016, #20017, #20032, #20305 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19873 `Ca <- (Al<=0.7, K<=1, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=2]` | #19827, #20031, #20283, #20284, #20285, #20287, #20291, #20292, #20293, #20859, #20863, #20868, #20964, #20975, #20976, #20977, #21527, #21534 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #19964, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215, #20719, #21212 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19855 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #20041, #20043 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19865 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=2]` | #19866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19868, #19889, #20073, #20098, #20268, #20337, #20701, #20922, #21340, #21342, #21343, #21344, #21345, #21437, #21439, #21453 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074, #21454 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19880, #19978, #19981, #20340, #20413, #20519, #20562, #20576, #21318, #21448 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21494 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=2]` | #19909 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913, #19937, #19995, #21369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21313 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19921 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19922 `Ca <- (Al<=0.5, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #19935, #19955, #20054 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19942, #19943, #19944, #21357 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #19946, #19948, #19950, #19952, #21326 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19953, #19959 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #19960, #19961, #19980 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #19963, #20307, #20308 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19962 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19974, #19975, #20119, #20185, #20323, #20324, #20621, #20625, #20626, #20851, #21539, #21545, #21547, #21551 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20152 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19977, #20154 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #21146, #21150, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20407, #20688, #21457 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #20029, #20076, #21211, #21250 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20974, #20983 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20269 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #20097, #21232 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20501 `Ca <- (Al<=0.7, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20110 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21266 `Ca <- (ID<=2, K<=0.3, Na<=1.4, Si<=0.2) [RHS<=2]` | #20112, #20393, #21396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20132, #20137, #20157, #20193 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20241, #20282 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20161, #20240, #20242, #20280, #20281, #21110, #21128, #21130 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #20173, #20416, #20609, #20940 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21356 `Ca <- (Al<=0.6, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #20192, #21366, #21523 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #20203, #21206, #21535 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20217 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=4) [RHS<=2]` | #21245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21107 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20237, #20256, #20257 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #20238, #21433 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20245, #20246, #20247, #20251, #20277, #21185 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21070 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #20328, #21099, #21120, #21121, #21140 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21065, #21123, #21137 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20347 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #20670, #20672, #21456 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20680, #20682, #20699, #20729 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20400, #20486 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #20402, #21056, #21391 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #20511, #21103, #21113, #21338, #21435, #21440, #21441 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21442, #21445, #21447 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20418, #20426, #20432, #20804, #20806, #21027, #21091 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20420 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=1.4, Si<=1) [RHS<=2]` | #20433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20421 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.4, Si<=1.3) [RHS<=2]` | #20429, #20430, #20431, #20461, #20464, #21301 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #20423, #20424 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21280 `Ca <- (ID<=6, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=2]` | #20434 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20642 `Ca <- (ID<=10, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445, #20474, #20630, #20801, #20816, #20991 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20807 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=1) [RHS<=2]` | #20446, #21028 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20452 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=0.2, Si<=1.5) [RHS<=2]` | #20790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21085 `Ca <- (Ba<=1, ID<=12, K<=1.5, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20455, #20784, #20985, #20994, #20999, #21007, #21017, #21074, #21081, #21087, #21179 | sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20456 `Ca <- (Ba<=0, ID<=15, Mg<=0.6, Na<=0.8, Si<=1.4) [RHS<=2]` | #20457, #20785, #20995 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20462, #20475, #20817, #21041, #21088, #21096 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20463 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #20465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20469 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=2]` | #20812, #20818, #21043, #21044, #21045, #21089, #21095, #21302 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21375 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20533, #20536 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #20728, #20762 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #21485 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #20647, #20805 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20650 `Ca <- (ID<=7, K<=0.4, Mg<=1.3, Na<=1) [RHS<=2]` | #20802, #20815 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20684 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20735 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=2]` | #21247 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #20786, #20886, #20890, #21508 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21075 `Ca <- (Ba<=1, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20788, #20795, #20992, #21009, #21010, #21076, #21084 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20809 `Ca <- (Al<=0.7, Ba<=0, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #20952, #21263 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20953 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #20957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21093 `Ca <- (Ba<=1, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #21002, #21014, #21025, #21026, #21082 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21238 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.7, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #21236, #21237 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #21274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21363 `Ca <- (Al<=0.1, Mg<=1, Si<=1.3, Type<=0) [RHS<=2]` | #21362, #21364, #21544, #21548 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21484 `Ca <- (Al<=0.1, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=2]` | #21501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #22608, #22629, #22639, #22893, #23207, #23222, #23560, #23566, #23633, #23759, #23760 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #22414, #22863, #23197, #23221, #23244, #23518, #23519, #23551, #23557, #23758, #23786 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21573, #21576, #21578, #21621, #21627, #21668, #21684, #21701, #21703, #21753, #21755, #21762, #21772, #21774, #21777, #21800, #21802, #21806, #21839, #21915, #21918, #21920, #21921, #21922, #21938, #21945, #21954, #21959, #22067, #22079, #22098, #22108, #22114, #22115, #22128, #22143, #22195, #22198, #22210, #22228, #22230, #22235, #22293, #22294, #22301, #22326, #22330, #22970, #22972, #22978, #23005, #23029, #23036, #23051, #23052, #23055, #23078, #23080, #23083, #23126, #23282, #23284, #23359, #23379, #23435, #23441, #23445, #23446, #23487, #23686, #23697, #23706, #23719, #23728 | condizione ridondante × 66; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21574, #21583, #21587, #21592, #21618, #21628, #21651, #21666, #21749, #21769, #21771, #21814, #21819, #21831, #21840, #21844, #21853, #22086, #22093, #22130, #22144, #22187, #22191, #22215, #22222, #22238, #22255, #22331, #22974, #22976, #22985, #22986, #22997, #23004, #23030, #23077, #23154, #23495, #23595, #23669 | condizione ridondante × 40 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21582, #21708, #21841, #21843, #22131, #23593, #23655 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #21631, #21670, #21672, #21673, #21696, #21716, #21717, #21719, #21723, #21773, #21775, #21776, #21779, #21801, #21916, #21960, #22096, #22153, #22197, #22216, #22224, #22229, #22231, #22232, #22250, #22256, #22267, #22299, #22300, #22302, #22304, #22336, #22958, #23019, #23164, #23174, #23183, #23437 | condizione ridondante × 37; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #21791, #21944, #22065, #23048, #23384, #23721, #23722 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23136 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #21580, #21581, #21590, #21591, #21602, #21616, #21622, #21654, #21660, #21663, #21675, #21766, #21842, #21850, #21851, #21939, #22066, #22070, #22126, #22132, #22194, #22247, #22254, #22273, #22276, #22277, #22280, #22303, #22322, #22733, #22969, #22990, #23031, #23061, #23718 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21845, #22068, #22955 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21799 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #21585, #21604, #21611, #21619, #21624, #21625, #21626, #21702, #21720, #21721, #21742, #21744, #21750, #21754, #21803, #21848, #21937, #22072, #22073, #22074, #22077, #22107, #22178, #22188, #22223, #22987, #22992, #22994, #22996, #23027, #23042, #23065, #23068, #23075, #23079, #23088, #23091, #23178, #23181, #23462 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21593, #21629, #21686, #21712, #21780, #22160, #22226, #22233, #22364, #23375, #23415, #23494, #23678 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21589, #21709, #22186, #22292, #22348, #23067, #23374 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21594, #21597, #21638, #21688, #21714, #21788, #21866, #21868, #21877, #21878, #21883, #21886, #21896, #21897, #21902, #21914, #21928, #21950, #22035, #22046, #22054, #22056, #22141, #22149, #22156, #22159, #22282, #22297, #22327, #22340, #22356, #22441, #22442, #22444, #22457, #22459, #22528, #22551, #22552, #22605, #22635, #22707, #22708, #22714, #22780, #22798, #22803, #22810, #22822, #22823, #22916, #22933, #22942, #22944, #23108, #23192, #23199, #23212, #23252, #23261, #23270, #23321, #23322, #23323, #23339, #23369, #23398, #23399, #23417, #23466, #23526, #23529, #23536, #23559, #23618, #23710, #23766, #23821, #23827, #23831, #23836, #23847 | condizione ridondante × 74; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #21595, #21607, #21614, #21617, #21623, #21639, #21790, #21846, #21847, #21849, #21852, #21904, #21934, #21946, #22060, #22075, #22116, #22295, #22320, #22328, #22751, #22980, #22981, #23002, #23015, #23016, #23038, #23049, #23050, #23054, #23060, #23063, #23086, #23111, #23114, #23123, #23124, #23125, #23131, #23135, #23609, #23711, #23716 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #23483 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #21608, #21610, #21612, #21620, #21632, #21634, #21635, #21637, #21642, #21644, #21648, #21649, #21676, #21690, #21691, #21693, #21694, #21697, #21700, #21713, #21732, #21733, #21735, #21751, #21782, #21783, #21786, #21787, #21789, #21795, #21826, #21828, #21832, #21861, #21862, #21863, #21864, #21905, #21906, #21908, #21909, #21910, #21911, #21912, #21913, #21919, #21923, #21927, #21930, #21931, #21932, #21940, #21955, #21958, #21961, #21962, #21963, #21964, #22010, #22011, #22024, #22025, #22028, #22029, #22030, #22033, #22042, #22043, #22044, #22045, #22047, #22052, #22053, #22062, #22090, #22092, #22094, #22100, #22103, #22105, #22111, #22117, #22127, #22129, #22134, #22135, #22138, #22139, #22140, #22161, #22164, #22167, #22171, #22173, #22181, #22185, #22189, #22193, #22218, #22234, #22236, #22241, #22244, #22245, #22249, #22257, #22262, #22265, #22266, #22285, #22286, #22287, #22291, #22296, #22311, #22315, #22319, #22321, #22323, #22332, #22334, #22335, #22343, #22344, #22345, #22346, #22347, #22378, #22383, #22436, #22580, #22599, #22633, #22652, #22675, #22685, #22692, #22696, #22736, #22744, #22755, #22758, #22760, #22763, #22774, #22816, #22842, #22859, #22865, #22868, #22875, #22883, #22956, #22959, #22960, #22967, #22968, #22971, #22979, #22982, #22984, #22988, #22989, #22993, #22995, #23018, #23021, #23022, #23032, #23033, #23035, #23037, #23041, #23043, #23044, #23045, #23056, #23071, #23072, #23073, #23074, #23095, #23096, #23097, #23098, #23153, #23156, #23158, #23159, #23160, #23166, #23168, #23169, #23173, #23184, #23186, #23239, #23241, #23274, #23277, #23287, #23288, #23302, #23336, #23357, #23358, #23362, #23363, #23418, #23422, #23423, #23424, #23425, #23426, #23429, #23431, #23436, #23438, #23439, #23440, #23442, #23444, #23456, #23457, #23459, #23460, #23461, #23464, #23488, #23490, #23491, #23504, #23509, #23511, #23514, #23556, #23558, #23572, #23577, #23586, #23587, #23589, #23590, #23591, #23592, #23600, #23601, #23604, #23605, #23610, #23612, #23617, #23621, #23623, #23624, #23640, #23641, #23643, #23644, #23645, #23658, #23660, #23663, #23668, #23689, #23700, #23702, #23707, #23708, #23709, #23714, #23715, #23726, #23729, #23733, #23734, #23735, #23740, #23746, #23748, #23750, #23751, #23753, #23774, #23793 | condizione ridondante × 285 |
| RHS=Ca, soglia 1 | #21613 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21615, #21695, #21731, #21739, #21752, #21815, #21822, #21830, #21834, #21835, #22063, #22162, #22163, #22174, #22180, #22190, #22225, #22237, #22239, #22957, #23161, #23162, #23163, #23420, #23421, #23516, #23599, #23615, #23672 | condizione ridondante × 25; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21652 `Ca <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1]` | #22208, #22212, #22317, #23664 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21662 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21653, #21727, #22354, #23367, #23496 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21655 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21656, #21657, #21661, #21665, #22147, #22148, #22150, #22154, #22155, #22157, #22158, #22168, #22251, #22252, #22253, #22269, #22270, #22271, #22272, #22281, #22298, #22333, #22337, #22349, #23155, #23416, #23430, #23667, #23670 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768, #22213, #22274, #22310 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21664 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21685, #21715, #22142, #22278, #22279 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #21718, #21722, #21724, #21725, #21726, #21728, #21729, #21730, #21781, #22146, #22350, #22353, #22355, #22357, #22358, #23157, #23269, #23304, #23366, #23368, #23370, #23497, #23498, #23499, #23501, #23508, #23646, #23647, #23677 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21678, #21736, #22113, #22324, #22325, #22369, #22370, #22999, #23025, #23696, #23882 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21679, #21689, #21707, #21966, #21967, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #22725, #22778, #22932, #22961, #22963, #22966, #23026, #23089, #23148, #23149, #23268, #23382, #23385, #23574, #23693, #23694, #23713, #23723, #23730, #23731, #23798, #23876, #23879, #23880, #23881 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #23176 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.3) [RHS<=1]` | #21680, #21699, #21737, #21738, #21748, #21759, #21765, #21827, #22089, #22205, #22312, #22983, #23011, #23014, #23024, #23082, #23084, #23177, #23695, #23875 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21681 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22123, #22124, #22313 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21682, #22207 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21683 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21740, #23493 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #23273, #23286, #23356, #23428, #23443, #23447, #23463, #23465, #23688 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #23432, #23434 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #21704, #21705, #21809, #22136, #22137, #22352, #22371, #22644, #23492, #23500, #23510, #23512, #23513, #23671, #23674 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #21741 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #21746, #21760, #22133, #22176, #22177, #22206, #23642, #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756, #21805, #21807, #21808, #21816, #21825, #21829, #22064, #22078, #22080, #22081, #22084, #22088, #22183, #22200, #23081, #23152, #23685, #23687 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21745, #21941, #22773, #23023, #23093, #23271, #23278, #23279, #23280, #23283, #23360, #23365, #23433, #23458, #23575, #23576, #23720 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #21811 `Ca <- (ID<=15, K<=0.5, Mg<=1, Na<=1.1, Si<=0.4, Type<=0) [RHS<=1]` | #21747, #22091, #22175, #22242, #23606 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21761 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=1]` | #21763, #21770 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23085 `Ca <- (Ba<=0, ID<=7, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #21778, #21824, #22087, #22125, #22182, #22211, #22243, #23001, #23003, #23006, #23012, #23013, #23028, #23608, #23613, #23616 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785, #21969, #21970, #21972, #22004, #22055, #22594, #22603, #22693, #23313 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21794, #21965, #22106, #22726, #22962, #23064, #23134, #23285, #23581, #23803 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21953, #23129, #23140, #23185, #23582, #23585, #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21804 `Ca <- (ID<=15, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #21833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21810, #22082, #22083, #22170, #22209, #22214, #22220, #22360, #23372, #23373, #23657, #23659, #23661, #23662, #23665, #23666, #23692, #23873 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #21812, #21813, #21818, #22069, #22120, #22359, #22361, #22362, #22363, #23371, #23376, #23874, #23877, #23878 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #21817, #22018, #22026, #22085, #22756, #22757, #22762, #23069, #23087, #23603 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21820, #21935, #21957, #22151, #22184, #22196, #23066, #23120, #23141, #23281, #23489, #23598 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22199 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=1.5) [RHS<=1]` | #21821, #22165, #22219, #22221, #23607, #23611, #23614 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22166 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #21836, #22169, #22217 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #21872, #22470, #23236 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #21971, #22041, #22380, #22381, #22389, #22398, #22425, #22602, #22638, #22722, #23315, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #21885, #21976, #21987, #21997, #22001, #22387, #22595, #22598, #22607, #22634, #22654, #22655, #22687, #22700, #22703, #22716, #22721, #23312, #23314, #23324, #23325, #23326, #23333, #23347, #23349, #23625, #23626, #23627, #23628, #23736, #23737, #23738 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #22914 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #21875, #21887, #21898, #22017, #22399, #22400, #22402, #22430, #22440, #22465, #22502, #22513, #22519, #22525, #22529, #22539, #22560, #22561, #22562, #22564, #22568, #22570, #22571, #22572, #22585, #22588, #22745, #22747, #22748, #22749, #22750, #22781, #22782, #22915, #22921, #22951, #23202, #23247, #23264, #23342, #23402, #23403, #23413, #23414, #23480, #23568, #23635, #23636, #23637, #23777, #23778, #23784, #23785, #23787, #23833, #23839, #23849, #23850, #23859, #23864, #23866 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21895, #23209, #23631, #23743, #23754 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #21882, #23344 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610, #22809, #23832, #23846 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #21889, #21891, #22427, #22467, #22617, #22789 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22462 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21890, #22005 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21892 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22003, #22423, #22618, #22791 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22456, #22474, #22706, #22850, #22889, #23218, #23246, #23412, #23564, #23861 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #23854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21973, #21975, #22645, #22701, #23191, #23213, #23223, #23539 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22628 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #21977, #21984, #21992, #21994, #21996, #22642, #22678, #22697, #22713 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #21978, #22002, #22616, #22643, #22691, #23329 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #21979, #22625, #22648, #22650, #22661 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #21980, #22651, #23328 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22704 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #21983 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22664 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #21985, #21986, #22668, #22689 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22676 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #21988, #21990, #22680, #22682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #21999, #22000, #22623, #22630, #22631, #22688, #22719, #23208, #23210, #23330, #23331, #23332, #23337, #23400, #23523, #23632, #23755 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22454, #22540, #22779, #22886, #22904, #23198, #23541, #23819 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22702, #22718, #22720, #23206, #23214, #23319, #23327, #23540, #23549 | condizione ridondante × 9; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22012, #22406, #22538, #22547, #22550, #22554, #22555, #22576, #22581, #22898, #22906, #23389, #23394, #23809, #23818 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #23395, #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22014, #22549, #22584 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22121, #22122 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22145 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Mg<=1.1, Na<=0.4, Si<=0.5) [RHS<=1]` | #23648, #23653, #23654, #23675 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #22152, #22248, #22365, #23594, #23649 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23596 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=0.3, Si<=0.6) [RHS<=1]` | #22227, #23602 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22309 `Ca <- (Al<=0.3, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22246 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502, #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461, #23194 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22374 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=1]` | #23057, #23092, #23597 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #23816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22385, #22386, #22593, #22596, #22600 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22429, #22437, #22438, #22466, #22481, #22512, #22514, #22531, #22534, #22537, #22627, #22840, #22851, #22888, #22890, #22891, #22948, #23211, #23216, #23217, #23232, #23254, #23548, #23563, #23565, #23862 | condizione ridondante × 26; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611, #23747 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22575 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.2, Si<=0.4, Type<=3) [RHS<=1]` | #22415, #22835, #22837, #23538 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22418, #22419, #22480, #22647, #22717, #22790, #23245 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23857 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #22420, #22424, #22486, #22503, #22509, #22510, #22532, #22535, #22615, #22619, #22646, #22695, #22699, #23860, #23869, #23870 | sbilanciata × 9; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22508 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22433, #22698 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22447, #22566, #22587, #22827 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22446, #22449, #22626, #22636, #22826, #22829, #23318, #23537 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22828, #23219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23233, #23547 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22665, #23234 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613, #22614, #22666, #23335 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22478 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22484, #23238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #22530, #23229, #23544 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22493 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #22659 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22499 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #22620, #22621, #22622, #22641, #22653, #22656, #22663, #22670, #22673, #22677, #22681, #22705 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #23243 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22501, #22516, #22887, #23251, #23562 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22542 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22814, #22843, #23517, #23532, #23823, #23856 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22543, #22565, #22567, #22577, #22589, #23227, #23543 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22544 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23741 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #22606, #23629, #23742 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22671 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22672, #22684 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23334 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #22715, #23345, #23346 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #22724, #22965, #23053, #23267, #23679, #23684, #23690, #23799 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22795, #22817, #22818, #22897, #22903, #23453, #23467, #23469, #23842, #23843, #23867, #23872 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22729, #22741, #22742, #22766, #22772, #22873, #22877, #22882, #22895, #22899, #22900, #22901, #22902 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #23471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22785, #22896 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22911 `Ca <- (K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22739, #22787, #23868 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22752 `Ca <- (K<=1.3, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22819, #22821, #22852, #22856, #22857, #23820, #23834, #23848 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22754, #22764, #22858, #22881, #22884, #23865 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22768, #22872, #22874, #22876 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22811 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=0.8, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22815, #22831 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788, #22864, #23520 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22792, #22794, #22871, #22892 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22802, #22804, #22805, #22806, #22807, #22808, #22838, #22917, #23404, #23405, #23406, #23411, #23475, #23524, #23525, #23527, #23528, #23530, #23542, #23567, #23826, #23835, #23837, #23840, #23841, #23844, #23845, #23855 | condizione ridondante × 19; sbilanciata × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22830 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22813, #22861 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22844, #22847, #23535, #23550 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22841, #23545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22885 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.1, Na<=1.5, Si<=0.7, Type<=0) [RHS<=1]` | #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #22975, #22991, #23059, #23113, #23829 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #22918, #23190, #23397, #23407, #23474 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23000, #23007, #23020, #23656 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #23110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23225, #23770 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23409, #23410 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23507 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.3) [RHS<=1]` | #23505, #23506, #23650, #23673 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23852, #23853, #23863 | sbilanciata × 3 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23890, #23891, #23893, #23942, #23949, #23957, #23963, #23964, #23965, #23966, #23968, #23972, #23975, #23976, #23982, #23986, #23987, #23989, #23997, #24011, #24012, #24013, #24016, #24018, #24019, #24020, #24021, #24025, #24026, #24028, #24029, #24035, #24038, #24040, #24041, #24050, #24053, #24054, #24055, #24056, #24057, #24058, #24059, #24060, #24061, #24062, #24071, #24072, #24077, #24080, #24082, #24087, #24088, #24090, #24092, #24093, #24094, #24095, #24096, #24097, #24101, #24102, #24103, #24104, #24117, #24123, #24127, #24143, #24148, #24151, #24156, #24161, #24162, #24182, #24183, #24205, #24206, #24207, #24213, #24215, #24218, #24220, #24227, #24236, #24237, #24238, #24239, #24240, #24269, #24270, #24271, #24272, #24273, #24274, #24275, #24276, #24277, #24279, #24319, #24324, #24325, #24327, #24328, #24330, #24334, #24335, #24336, #24341, #24344, #24349, #24350, #24354, #24355, #24356, #24358, #24359, #24362, #24365, #24366, #24369, #24370, #24371, #24372, #24373, #24374, #24378, #24381, #24382, #24386, #24388, #24389, #24390, #24391, #24393, #24411, #24430, #24432, #24445, #24450, #24458, #24470, #24472, #24480, #24498, #24499 | condizione ridondante × 129; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #23894, #23896, #23925, #23929, #23933, #23940, #23951, #23958, #23959, #23969, #23970, #24004, #24006, #24067, #24075, #24134, #24135, #24142, #24155, #24157, #24158, #24169, #24175, #24176, #24177, #24179, #24180, #24198, #24212, #24214, #24222, #24226, #24248, #24260, #24268, #24290, #24304, #24313, #24329, #24352, #24353, #24357, #24361, #24379, #24383, #24392, #24415, #24434, #24443, #24464, #24471, #24473, #24486, #24500 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23901 `Ca <- (Al<=0.1, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24377, #24384 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24111 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23930, #23952, #24133, #24217, #24321, #24428 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #23953, #24228, #24492 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24027 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24039, #24098, #24139, #24178 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24037 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24149, #24150, #24343, #24345, #24347, #24404, #24431 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24216 `Ca <- (Al<=0.1, ID<=2, K<=0.4, Mg<=0.1, Si<=1) [RHS<=0]` | #24140, #24141, #24147, #24221, #24322, #24323, #24342, #24412 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24505, #24506, #24507, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24515 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #24541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24598, #24642, #24856 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24870 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #24523, #24524, #24525, #24678, #24843, #24848, #24887 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24529, #24627, #24690, #24691, #24706, #24740, #24789, #24837, #24885, #24886, #24910, #24958 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24898 `Ba <- (Al<=0.1, K<=0.7, Na<=1.3) [RHS<=2]` | #24530, #24533, #24534, #24893, #24897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24712 `Ba <- (Al<=0.1, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24531, #24573 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24603 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #24532, #24601 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24779 `Ba <- (K<=1.3, Na<=0.3, Si<=1.4, Type<=4) [RHS<=2]` | #24535, #24586 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24625, #24890, #24891, #24900 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24538 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #24582 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24547 `Ba <- (Al<=0, Si<=1.5, Type<=1) [RHS<=2]` | #24542, #24565, #24636, #24643, #24704, #24930, #24933 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24543, #24680, #24739, #24857, #24888, #24909 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24719, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24553 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #24549, #24561, #24613, #24669, #24688, #24692, #24693, #24694, #24696, #24717, #24825, #24833, #24865, #24907, #24913 | sbilanciata × 10; condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24830 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #24550, #24552, #24630, #24716, #24765, #24873, #24878, #24880 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24551, #24672, #24681, #24718 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24724, #24942, #24946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24827 `Ba <- (K<=1.2, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24635, #24648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24701 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24567, #24579, #24745 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24568 `Ba <- (Al<=0.5, K<=0.8, Na<=1.5, Si<=0.6, Type<=3) [RHS<=2]` | #24571, #24793 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24703, #24769 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24711 `Ba <- (Al<=0.8, K<=0.7, Si<=1.3, Type<=1) [RHS<=2]` | #24570, #24698, #24710 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24572 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.5, Type<=3) [RHS<=2]` | #24581, #24585, #24791 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24780 `Ba <- (K<=1.3, Na<=0.6, Si<=1, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24775 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24578, #24590, #24702, #24708, #24768 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24770 `Ba <- (K<=1.3, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24592, #24593, #24715, #24772 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24589 `Ba <- (Al<=0.4, K<=1, Na<=1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24757 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24600, #24707, #24709, #24759, #24762 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24761 `Ba <- (Al<=0.4, K<=1.3, Na<=0.8, Si<=0.3) [RHS<=2]` | #24594 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24774 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24604, #24809, #24822, #24823, #24850 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24605 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #24810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24808 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24606, #24787, #24817, #24820 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24607, #24646, #24874 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24608 `Ba <- (Ca<=3, K<=0.4, Si<=1.3, Type<=4) [RHS<=2]` | #24675, #24714 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24920 `Ba <- (K<=0.8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24638, #24644, #24725, #24798 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24611, #24728 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24871 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #24612, #24616, #24838, #24929, #24935 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24864 `Ba <- (Ca<=2, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24614, #24661 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24615, #24664, #24795, #24796 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24621, #24649, #24670, #24671 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24620, #24650, #24667, #24676 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24622 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #24662, #24903 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24828 `Ba <- (K<=1, Mg<=1.5, Na<=1, Si<=1) [RHS<=2]` | #24629, #24631, #24829, #24831, #24834, #24836, #24875, #24876, #24879 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24633 `Ba <- (Ca<=2, ID<=15, Si<=0.7) [RHS<=2]` | #24632, #24785, #24924 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24639, #24645, #24801, #24832, #24921 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24647, #24853, #24862, #24882, #24959 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24937 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24651, #24863 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24654, #24657, #24783 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24781 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24656 `Ba <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=2]` | #24945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24906 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24859 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #24665, #24668, #24854 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24666, #24700, #24855 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24847 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.5) [RHS<=2]` | #24674, #24846, #24861 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24677, #24679, #24683, #24794, #24860, #24881 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24689 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24695, #24877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24746 `Ba <- (Al<=0.2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #24705, #24741, #24748 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24713 `Ba <- (Al<=1.3, Ca<=2, ID<=15, Si<=1.5) [RHS<=2]` | #24923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24722 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24738, #24844, #24884, #24926 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24819 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.5) [RHS<=2]` | #24731, #24790, #24868, #24908, #24911, #24934 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24736 `Ba <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=2]` | #24943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24742 `Ba <- (Al<=0.3, K<=1.3, Na<=0.8, Si<=0.5) [RHS<=2]` | #24755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24749, #24750 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24751, #24753, #24792 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24899 `Ba <- (Al<=0.1, K<=1.1, Na<=0.6) [RHS<=2]` | #24752 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24767 `Ba <- (K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24773, #24776 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24782, #24803 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24818, #24840 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24941 `Ba <- (Ca<=4, Na<=0, Si<=1.4) [RHS<=2]` | #24821, #24866 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24948 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #24849 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24947 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #24967, #25076, #25077, #25082, #25084, #25226, #25600, #25788 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25016, #25119, #25179, #25627, #25702 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25099, #25234, #25254, #25471, #25569, #25877 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25007, #25060, #25239, #25483, #25690, #25881 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25264 `Ba <- (Ca<=2, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1]` | #24972, #24991, #24996, #25111, #25118, #25245, #25292, #25423, #25538, #25694, #25699, #25887 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973, #25061, #25062, #25063, #25141, #25475 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25115 `Ba <- (Al<=0.6, ID<=6, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24974, #25248, #25488 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489, #25555, #25806 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25148 `Ba <- (Al<=0.3, ID<=15, Si<=0.9, Type<=0) [RHS<=1]` | #24976, #24978, #25294, #25716, #25739, #25800 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #24977, #25147, #25155, #25158, #25246, #25268, #25501 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25840 `Ba <- (Ca<=1, ID<=15, Mg<=0.3, Si<=1.5) [RHS<=1]` | #24979, #24980, #25145, #25157, #25715 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #24983, #25605, #25735, #25915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25442 `Ba <- (Al<=0, ID<=15) [RHS<=1]` | #24988, #25018, #25591, #25819 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25262 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.5) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25291, #25490, #25493, #25544, #25700, #25776 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25293, #25696 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25481 `Ba <- (Al<=0.4, ID<=11, Na<=0.4, Si<=1.4) [RHS<=1]` | #24993, #25107, #25241, #25543, #25679, #25692 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25085, #25125, #25126, #25127, #25516, #25517, #25603, #25636, #25720, #25725, #25726, #25728 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #24999, #25000, #25033, #25036, #25057, #25123, #25196, #25197, #25198, #25199, #25200, #25201, #25203, #25205, #25208, #25209, #25210, #25212, #25213, #25214, #25215, #25216, #25218, #25219, #25220, #25221, #25222, #25223, #25224, #25317, #25318, #25319, #25332, #25333, #25334, #25338, #25339, #25340, #25341, #25342, #25343, #25345, #25346, #25347, #25348, #25349, #25350, #25351, #25352, #25353, #25355, #25356, #25359, #25360, #25361, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25395, #25396, #25397, #25398, #25399, #25400, #25401, #25402, #25403, #25404, #25405, #25406, #25408, #25410, #25411, #25412, #25413, #25414, #25415, #25416, #25429, #25430, #25431, #25434, #25436, #25437, #25438, #25439, #25441, #25449, #25451, #25518, #25519, #25520, #25521, #25522, #25526, #25562, #25563, #25564, #25594, #25595, #25597, #25623, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25645, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25655, #25656, #25657, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25670, #25671, #25673, #25674, #25731, #25732, #25765, #25766, #25770, #25771, #25772, #25778, #25779, #25780, #25783, #25785, #25789, #25790, #25791, #25794, #25813, #25848, #25892, #25893, #25894, #25895 | condizione ridondante × 161; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25003, #25071, #25131, #25138, #25139, #25140, #25235, #25252, #25259, #25371, #25373, #25421, #25456, #25457, #25460, #25504, #25570, #25620, #25852, #25865 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25149 `Ba <- (Al<=0.1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25004, #25369, #25513, #25857, #25858, #25863, #25884 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25368, #25512 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25545 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25565, #25566, #25688, #25885 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25008, #25009, #25134, #25422, #25530, #25616, #25618, #25678, #25693, #25697, #25698 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25015, #25701 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25602, #25625, #25724, #25730, #25818 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25774 `Ba <- (K<=0.1, Mg<=1.5, Type<=0) [RHS<=1]` | #25022, #25024, #25040, #25096, #25185, #25227, #25461, #25733, #25824, #25825, #25827, #25831, #25833 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026, #25428, #25805 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25136, #25424, #25426, #25427 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25028 `Ba <- (Ca<=2, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #25050, #25161, #25301, #25527, #25795, #25897 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25315 `Ba <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25030, #25444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25320, #25448, #25635, #25814 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25180, #25902, #25903 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25037, #25188, #25190 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25274, #25282, #25290, #25466, #25604, #25609, #25932, #25943 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25462 `Ba <- (Al<=1.3, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #25044, #25939, #25940 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25191, #25225, #25889 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25052 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #25051, #25166, #25176, #25181, #25183, #25335, #25432, #25523, #25810, #25898, #25901 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25054, #25160, #25162, #25175, #25193, #25308, #25357, #25358, #25365, #25419, #25524, #25675, #25793 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25164, #25165, #25177, #25575 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25059, #25102, #25233, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064, #25502 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25872 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25868, #25873, #25875 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25479 `Ba <- (Al<=0.5, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1]` | #25069, #25487, #25617 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25133, #25152, #25261, #25505, #25531, #25686, #25869, #25870 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25930 `Ba <- (Al<=0.8, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25287, #25304, #25305, #25306, #25935, #25936, #25937 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25584 `Ba <- (Al<=1.3, K<=1.1, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25571, #25574 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25078, #25081, #25354, #25587, #25589 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25091, #25092 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25088, #25089, #25090, #25464, #25581 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25098 `Ba <- (Al<=0.8, ID<=2, Mg<=1, Na<=0.6) [RHS<=1]` | #25467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #25878, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25101 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #25469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25491 `Ba <- (Al<=0.8, ID<=7, Na<=0.4, Si<=1.3) [RHS<=1]` | #25103, #25116, #25250, #25888 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25106, #25240, #25613 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25482 `Ba <- (Al<=0.1, ID<=11, Na<=0.5, Si<=1.4) [RHS<=1]` | #25109, #25242, #25615, #25680 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25110, #25367, #25458, #25510, #25854, #25874 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25112, #25151, #25498, #25610, #25742, #25886 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25124, #25167, #25168, #25169, #25172, #25326, #25433, #25525, #25661, #25904 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25503 `Ba <- (Al<=0.3, Ca<=3, ID<=10, Si<=1.5) [RHS<=1]` | #25128, #25130, #25132, #25685 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25933, #25941 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25801, #25883 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25156, #25514 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25159 `Ba <- (Al<=1, ID<=15, K<=1.2, Mg<=0, Si<=1.5, Type<=0) [RHS<=1]` | #25303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25909 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25174 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #25300, #25307 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25786 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #25192, #25417, #25418 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25194 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.5) [RHS<=1]` | #25572, #25762 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25251, #25515, #25839, #25850 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372, #25529 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25284 `Ba <- (K<=1.2, Mg<=1, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25279, #25285, #25302, #25309, #25927, #25929 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25328, #25445, #25463, #25553, #25588, #25761, #25834, #25906 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330, #25910 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25867 `Ba <- (Al<=0.8, Ca<=4, ID<=10, K<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25781, #25821, #25845 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25717 `Ba <- (ID<=8, K<=0.1, Mg<=1.5) [RHS<=1]` | #25455, #25557 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25528 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25473, #25629 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532, #25853 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25495 `Ba <- (Al<=0.4, Ca<=3, ID<=4, Na<=0.6) [RHS<=1]` | #25496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25500 `Ba <- (Al<=0.7, Ca<=3, ID<=2, Si<=1.5) [RHS<=1]` | #25837, #25849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25540, #25541, #25619, #25681, #25749, #25796, #25860, #25861, #25862 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25554 `Ba <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=1]` | #25803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25808 `Ba <- (ID<=9, K<=1.2, Na<=0.8, Si<=0.9) [RHS<=1]` | #25809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25812 `Ba <- (Ca<=2, K<=1.3, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #25899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25990, #25991, #26004, #26020, #26022, #26024, #26035, #26037, #26039, #26064, #26066, #26067, #26111, #26161, #26166, #26171, #26187, #26189, #26218, #26221, #26224, #26260, #26261, #26269 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25946 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #25952, #26028, #26034, #26054, #26057, #26060, #26102, #26105, #26158, #26250, #26251 | condizione ridondante × 11 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25948, #25949, #26242 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25950, #25951, #25967, #26055, #26058, #26061, #26121, #26159, #26178, #26183, #26246, #26249, #26254, #26264 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #26243 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0]` | #25953, #26030, #26032, #26040, #26100, #26106, #26231 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25992, #25993, #26025, #26050, #26176, #26219, #26271 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #26117 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.8) [RHS<=0]` | #25966, #26010, #26071, #26115, #26118, #26130 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26126, #26146, #26147 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26081, #26128, #26145 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26182 `Ba <- (Al<=0.1, ID<=10, K<=0, Si<=0.5) [RHS<=0]` | #25987, #25997, #26002, #26019, #26031, #26042, #26046, #26047, #26049, #26073 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26059, #26099, #26157 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26027, #26029, #26103, #26232 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26262 `Ba <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26206 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #26072, #26076, #26096, #26196, #26197, #26210 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26080 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #26127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26273, #26274, #26276, #26277, #26278, #26279, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26469, #26470, #26577 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26288, #26294 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26295 `Fe <- (Al<=0.3, Na<=1.3, Si<=0.4) [RHS<=0]` | #26291, #26314 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26292 `Fe <- (Al<=0.5, Na<=0.8, Si<=0.2) [RHS<=0]` | #26315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26588 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26400 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26587 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26397 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26360, #26379, #26405, #26441 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26300 `Fe <- (Mg<=1.5, Si<=0.1, Type<=2) [RHS<=0]` | #26328, #26333, #26415, #26562, #26593 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26302, #26309, #26310, #26419, #26425, #26615 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26303, #26335, #26406 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26305, #26338, #26340, #26346, #26460, #26461, #26471, #26500, #26513, #26515, #26516, #26556, #26613 | condizione ridondante × 9; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26462, #26552, #26580 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26312, #26345, #26361, #26362, #26364, #26452, #26548, #26575 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26595 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #26318, #26319, #26323, #26344, #26354, #26357, #26374, #26384, #26407, #26529, #26535, #26540 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26352 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26331 `Fe <- (Al<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26326, #26449 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26327 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #26332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26329, #26414, #26417, #26446, #26447, #26466, #26523, #26528, #26558, #26561 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26330, #26353, #26356, #26373, #26376, #26386, #26505, #26506, #26507, #26531, #26560, #26564, #26565, #26568, #26572, #26589, #26590, #26591, #26592 | condizione ridondante × 19 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26473 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337, #26395 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26339, #26573 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26347, #26348, #26501, #26517, #26518, #26546, #26555, #26557, #26614 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26428 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #26350, #26431, #26582 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26351, #26578 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26358, #26586 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26365 `Fe <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.4) [RHS<=0]` | #26549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26368 `Fe <- (Ca<=2, ID<=9, Na<=1.1, Si<=0.5) [RHS<=0]` | #26367, #26370, #26451, #26547 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26490, #26499 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26377 `Fe <- (Al<=0.5, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26378 `Fe <- (Al<=0.7, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #26541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26381, #26421 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26387, #26483, #26567 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26390 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.4, Si<=1.5) [RHS<=0]` | #26388, #26416, #26525, #26530, #26532 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26448, #26450, #26463, #26481, #26559, #26566, #26571, #26597 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26496, #26498 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26495 `Fe <- (ID<=1, Mg<=1.5) [RHS<=0]` | #26412, #26467 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26485 `Fe <- (Al<=0.3, ID<=7, Si<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26603 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #26432, #26542, #26544 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26433, #26511, #26545, #26605 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26520 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26459, #26551, #26553, #26581 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26488, #26576 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26620, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26639, #26640, #26642, #26643, #26645 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #26647 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #26648, #26650, #26664 | condizione ridondante × 3 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26752 `Type <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.2) [RHS<=2]` | #26683, #26684 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26764, #26765 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26845 `Type <- (Ba<=1, ID<=3, Mg<=1.5) [RHS<=1]` | #26774, #26775, #26898, #26899, #26921, #26939, #26943, #27018 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26853, #26924, #26965, #26981, #27000, #27007, #27072, #27085, #27099 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26966, #26972, #26982, #27073, #27089 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #27074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26779, #26798, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26983 `Type <- (Ba<=1, ID<=3, Na<=0.8) [RHS<=1]` | #26780, #26957, #26968, #26971, #27006, #27075, #27098 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #27060, #27082 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26973, #26984, #26999, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26789, #26790, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26920, #26929, #26935, #26942, #26947, #26948, #26949, #26954, #27012, #27016 | condizione ridondante × 19 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805, #27020 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27105 `Type <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.6) [RHS<=1]` | #26793, #27027, #27061 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26802 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26796 `Type <- (Al<=0.5, ID<=15, Mg<=1.4, Na<=0.8, Si<=1.3) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26804 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #26797, #26850, #26885, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26859 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26969 `Type <- (ID<=15, K<=0.1, Na<=0) [RHS<=1]` | #26801, #27095 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26808, #26809, #26811, #26833, #26927, #26992, #26993 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26810 `Type <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26817, #26822, #26856, #26931 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26824, #26836, #26857, #26936 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #26818, #26904, #26997, #27029, #27079, #27087, #27108 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26821, #26847, #26930, #26988, #26989 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26825, #26991 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26827 `Type <- (ID<=15, K<=0.1, Mg<=1.4, Na<=0.8) [RHS<=1]` | #26826, #26828, #26950 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26970 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #26829, #26835, #26865, #26878, #26916 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26831, #26897 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26838 `Type <- (ID<=3, K<=0.3, Si<=1.4) [RHS<=1]` | #27033 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #27003, #27005, #27040 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26843, #27015 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26877 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Si<=1.5) [RHS<=1]` | #26871, #26876, #26882, #27011, #27045 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26873 `Type <- (Al<=0.4, Ca<=1, ID<=15, K<=0.1, Na<=0.5) [RHS<=1]` | #26872, #26887, #27046 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019, #27068 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26883, #26963, #26995 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26891 `Type <- (Al<=0.3, ID<=13, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26889, #26892 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26944 `Type <- (ID<=7, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26900, #27081, #27092, #27102 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26901 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27069, #27070 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26925 `Type <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1]` | #27064, #27104 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26928, #26987 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26932, #27021 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26933 `Type <- (Al<=0.7, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=1]` | #27026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26986, #27017, #27110 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26961 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27063 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #26990, #27103 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025, #27067 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27084 `Type <- (Al<=0.2, ID<=9, Na<=0.7, Si<=0.8) [RHS<=1]` | #27086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27316, #27325, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27279, #27317 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27119, #27281, #27326, #27412, #27415, #27438, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27146, #27160, #27318, #27413, #27416 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27142 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #27270, #27274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27152, #27253, #27336, #27402, #27423 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27153, #27155, #27254, #27255, #27335, #27409, #27425, #27426, #27427, #27429 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27320 `Type <- (ID<=2, K<=1.3, Na<=0.2) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27321 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #27346, #27392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27434 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26272 | `Fe <- (Mg<=1.5) [RHS<=1]` | 752 |
| 26281 | `Fe <- (Type<=15) [RHS<=1]` | 1428 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 53.12%; il minimo è 53.12%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 13101 regole riduce il termine quadratico di circa **4.4 volte** ((27445/13101)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8744 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_5/soglia_15/rfd_potate_glass_43_5_soglia_15.csv`
