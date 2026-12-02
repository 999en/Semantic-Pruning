# Potatura semantica delle RFD — glass_22_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_22_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 14213 |
| RFD rimosse | 13232 |
| Riduzione | 48.2% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 14213 |
| Cluster con più di una RFD | 3036 |
| Cluster da una sola RFD | 11177 |
| RFD con donor set vuoto (non fuse) | 9783 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.73x |

## Lettura del risultato

La riduzione è 48.2% (13232 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3036 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=5. Cluster di 13 regole; rappresentante scelta: #16907 `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16907 | `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | 4 | 341 | 0.7079 | 0.0000 | **rappresentante** |
| 16908 | `Ca <- (K<=1, Mg<=1.2, Si<=1.5, Type<=4) [RHS<=5]` | 4 | 334 | 0.7429 | 0.0205 | sbilanciata (somma distanze 0.7429 contro 0.7079) |
| 17000 | `Ca <- (Ba<=2, K<=1.1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | 5 | 310 | 0.6726 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17000 ha 5 attributi LHS contro 4 di #16907, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.8. Cluster di 46 regole; rappresentante scelta: #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 13024 | `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | 4 | 18 | 1.8144 | 0.0000 | **rappresentante** |
| 13025 | `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | 4 | 19 | 3.2456 | 0.0526 | sbilanciata (somma distanze 3.2456 contro 1.8144) |
| 13026 | `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | 4 | 16 | 6.8035 | 0.1667 | sbilanciata (somma distanze 6.8035 contro 1.8144) |
| 13144 | `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.3) [RHS<=0.8]` | 4 | 17 | 6.6822 | 0.1667 | sbilanciata (somma distanze 6.6822 contro 1.8144) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #13024 ha la somma di distanze minima (1.8144). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #13026 (6.8035). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #12, #14, #15, #53, #105, #310, #349, #352, #354 | condizione ridondante × 9 |
| RHS=Na, soglia 1.5 | #17 `Na <- (ID<=3, Si<=0.2) [RHS<=1.5]` | #327 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #24, #25, #96, #98, #108, #110, #377 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #36, #88, #89, #375, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #28, #54, #55, #83, #196, #197, #211, #213, #221, #222, #223, #300, #355, #382 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.5 | #43 `Na <- (Ca<=1, ID<=13, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.5]` | #39, #44, #133 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #111 `Na <- (Al<=0.4, Ca<=2, K<=0.3, Mg<=0.7, Si<=0.6, Type<=0) [RHS<=1.5]` | #40, #112, #113 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #42, #137, #199, #204, #358, #370 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #102, #104 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #58, #60, #106, #107, #109, #205, #206, #208, #209, #210, #301, #302, #303, #304, #305, #307, #309 | condizione ridondante × 17 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61, #342 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #71, #114, #135 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #373 `Na <- (ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.5]` | #73 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #94, #383 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #173 `Na <- (Al<=0.8, Ca<=1, ID<=6, Mg<=0.3, Si<=1) [RHS<=1.5]` | #99, #273, #285 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #265, #267, #339 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #101, #241, #242, #243, #291, #356, #357 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #329 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #115 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #131 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #132 `Na <- (Al<=0.7, Fe<=0, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #149, #226 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #138 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=1.3, Si<=0.7, Type<=0) [RHS<=1.5]` | #136, #140 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #203 `Na <- (Ca<=1, ID<=4, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.5]` | #139 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #147, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #151, #172, #176, #257, #272 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #152, #162, #269, #270, #277, #278 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #157 `Na <- (Al<=0.4, Ca<=1, ID<=15, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #276 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #164, #165, #170, #245, #264, #266 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #166, #292, #334, #340 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #347 `Na <- (Al<=0.2, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1.5]` | #169 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259, #286 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #248, #254 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #290, #343 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #261 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #247 `Na <- (Ca<=1, ID<=13, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #249, #250 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #274 `Na <- (Al<=1.1, Ca<=1, ID<=5, K<=0.5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #559 `Na <- (Ca<=2, ID<=15, K<=0, Si<=0.1) [RHS<=1.4]` | #385, #432, #551, #552, #553, #610, #641, #661, #673, #674 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #483, #518, #541, #688, #697 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #407 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #409, #410, #411, #440, #442 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #439, #527 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510, #550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490, #544, #643, #644, #645 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #659 `Na <- (Al<=0.1, Ca<=0, ID<=13, K<=0.1) [RHS<=1.4]` | #435, #438, #609 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #695 `Na <- (Al<=0.1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455, #460, #485, #543, #545, #554, #555, #569 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #448, #449, #451, #453 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #454 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=0.3, Si<=0.2) [RHS<=1.4]` | #461, #542 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #456 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #486 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #474, #477, #487, #488, #492, #494, #495, #496 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #475, #481 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #479, #540, #547, #568, #617, #618, #619, #631, #633, #634, #635 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696, #703 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #514, #685, #687 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #531, #534 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #565 `Na <- (Al<=0.6, Ca<=0, K<=0.3, Si<=0.1) [RHS<=1.4]` | #533, #574, #576, #578, #579, #582, #586 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #698 `Na <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.4]` | #535 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #606, #701 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #680, #689, #700 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #709, #710, #736, #745, #747, #801, #828, #831, #832, #833, #843, #844, #846, #850, #957, #973, #974, #975, #989, #1023, #1024, #1038 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #723 `Na <- (Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #718, #808, #813, #814, #815, #817, #818, #819 | sbilanciata × 8 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #720, #721, #722, #726 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #725 `Na <- (ID<=8, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.3]` | #993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #729, #958 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #739, #749, #750, #783 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #845 `Na <- (Al<=0.7, ID<=8, K<=0.2, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #836, #839, #870 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #742, #785, #848 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #748 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #752, #778, #849 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #798, #853, #928, #961, #968, #988, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #787 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #770, #784 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #824, #825, #826, #827, #835, #867, #868, #869, #939 | condizione ridondante × 10 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #780, #841 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #812, #822, #823, #913, #951, #992, #1028 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1030, #1039 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792, #830 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #800 `Na <- (ID<=15, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1031, #1036 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #807, #816, #876, #877, #878, #886, #887, #890, #892, #893, #894, #899, #900, #908, #910, #965, #997, #998, #1003 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #820, #821 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #855, #903, #904, #926, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #971 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #912, #917, #946, #952, #966, #978, #1004, #1009, #1020, #1025 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #929 `Na <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.3]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #1011 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1120 `Na <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.2]` | #1043, #1064, #1069, #1077, #1078, #1087, #1089, #1091, #1099, #1182, #1186, #1191, #1231, #1244, #1245, #1257, #1259, #1268, #1276, #1299, #1301, #1310, #1332, #1344, #1345, #1356 | condizione ridondante × 26 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1090, #1130, #1134, #1145, #1147, #1159, #1164, #1166, #1176, #1181, #1187, #1188, #1199, #1234, #1281, #1285, #1293, #1302, #1303, #1304, #1339 | condizione ridondante × 22 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1295, #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1076, #1106, #1144, #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1148 `Na <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1088, #1105, #1118, #1119, #1168, #1330, #1331 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1180 `Na <- (Ca<=2, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #1100, #1101, #1127, #1128, #1162, #1308 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1157, #1294, #1311, #1312 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1107, #1173, #1197, #1213, #1228, #1229, #1246, #1260, #1273 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1208, #1235, #1318, #1320, #1338, #1353 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1156, #1298 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1185 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #1169, #1307 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1254, #1261, #1343 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1269 `Na <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.2]` | #1315, #1335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1409, #1410, #1421, #1436, #1437, #1440, #1446, #1449, #1459, #1460, #1461, #1462, #1471, #1475, #1477, #1484, #1485, #1486 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1359, #1362, #1364, #1371, #1373, #1401, #1407, #1411, #1413, #1415, #1433, #1443, #1444, #1448, #1450, #1453, #1454 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1361, #1363, #1422, #1423, #1442, #1447, #1451 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1463 `Na <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=1.1]` | #1432, #1441 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1513 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #1490, #1499, #1500, #1518, #1520, #1535, #1540 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1492, #1495, #1496, #1497, #1502, #1507, #1509, #1514, #1515, #1522, #1531, #1533, #1537, #1538, #1541 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1521, #1534 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1555, #1556, #1558, #1560, #1564, #1566, #1568, #1584, #1585, #1590, #1591, #1593, #1611, #1612 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1578, #1579, #1592, #1594, #1608 | condizione ridondante × 8 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1614, #1615, #1618, #1619, #1621, #1631, #1646, #1651 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1752 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #1710, #1711, #1717, #1718, #1719, #1726, #1744, #1746 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #1938 `Mg <- (Ca<=1, ID<=3, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1826, #2071, #2103 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1935 `Mg <- (Al<=0.8, Ca<=0, ID<=14, Na<=0.6, Si<=0.6) [RHS<=1.5]` | #1830, #1941, #1963, #1976, #1983, #2072 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1831, #1833, #1834, #1877, #1880, #1883, #1971, #1988, #1989, #2027, #2028, #2029, #2035, #2054, #2055, #2056, #2059 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1965, #1972, #1994, #2030, #2082, #2088, #2095 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1837, #1977, #1981, #2057, #2079, #2080, #2081, #2093, #2134 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1841, #1873, #1876, #1900, #1901, #1964, #1968, #1979, #1986, #1995, #2000, #2034 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #2006 `Mg <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1843, #1855, #1859, #1887, #1890, #1893, #1914, #1916, #2009, #2012, #2100 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1957, #2022, #2031, #2077, #2078, #2085, #2089, #2090, #2091, #2096 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1869 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1885, #1934, #2025, #2102 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915, #2069 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1924 `Mg <- (Al<=0.4, Ca<=1, ID<=10, Na<=0.3, Si<=0.1) [RHS<=1.5]` | #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1926 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2063 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1929, #2064 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024, #2101, #2116 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1940, #1942, #2113 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1953 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.1, Si<=0) [RHS<=1.5]` | #1955, #1959, #2086, #2087, #2138 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1974 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1954, #1956, #1984, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2016, #2070 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2148, #2177, #2252, #2261, #2284 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149, #2150, #2263 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196, #2238 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2244 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2280 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2192, #2216, #2274 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2195 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1.4]` | #2250 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2208, #2265 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2393, #2481, #2494, #2496, #2534, #2535, #2551 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2435 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.8, Si<=0) [RHS<=1.3]` | #2300, #2301, #2302, #2513, #2514, #2516, #2626 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2414 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.5, Si<=0.9) [RHS<=1.3]` | #2303 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2409 `Mg <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.9, Si<=0) [RHS<=1.3]` | #2305, #2436, #2568, #2572 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2308, #2309, #2406, #2447, #2449, #2453, #2458, #2459, #2472, #2517, #2518, #2519, #2547, #2549, #2588 | condizione ridondante × 16 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2623 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2323, #2340, #2358, #2369, #2372, #2434, #2440, #2444, #2465, #2500, #2521, #2527, #2528, #2538, #2540, #2541 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2480, #2485, #2487, #2493, #2557, #2593, #2612 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2338, #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2336, #2339, #2545 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2412, #2467, #2558, #2559, #2582, #2583 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2508, #2515, #2539, #2543 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2373 `Mg <- (Al<=0.3, Ca<=2, ID<=2, Na<=0.8, Si<=0.4) [RHS<=1.3]` | #2395, #2591 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2377 `Mg <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2402 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2398 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2384, #2387 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2624 `Mg <- (Ca<=4, ID<=2, Na<=0.1) [RHS<=1.3]` | #2386, #2616 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2391, #2495, #2590 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2546 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536, #2550 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2610, #2611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2636 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=2) [RHS<=1.2]` | #2692, #2706, #2707, #2713, #2714 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2637 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=2) [RHS<=1.2]` | #2708, #2719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2647 `Mg <- (Ca<=1, K<=0, Na<=0.3, Si<=0) [RHS<=1.2]` | #2641, #2649, #2651, #2652, #2653, #2669, #2670, #2672, #2673, #2679, #2681, #2694, #2695, #2696, #2699, #2700, #2701, #2702, #2703, #2704, #2709, #2710, #2718, #2743, #2745 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.2 | #2738 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #2642, #2665, #2687, #2688, #2725, #2726, #2729 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #2668 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #2728, #2731, #2732 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2730 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1.2]` | #2686, #2690, #2691 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2751, #2753, #2776, #2777, #2778, #2781, #2820, #2844, #2845, #2846, #2851, #2855, #2856 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2808 `Mg <- (Al<=0.3, ID<=3, Na<=0.4, Si<=0.1) [RHS<=1.1]` | #2772, #2804, #2809 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2805, #2807, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2793, #2824, #2852, #2853, #2880 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2817 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #2827, #2828, #2830 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2995, #3092, #3114 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2885 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #2989 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3112 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #2887, #3061 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2888 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=0) [RHS<=1]` | #2891, #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2922 `Mg <- (Al<=0.5, Ca<=0, ID<=13, Na<=0.6, Si<=1.1) [RHS<=1]` | #2890, #2892, #2925, #2928, #2934, #2937, #2970, #3024, #3025, #3026, #3040, #3060, #3117 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #2902 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #2904, #2958, #2990, #2991, #3006, #3007, #3008, #3033, #3034, #3039, #3043, #3044 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #2905, #2911, #2966, #2972, #3100 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2910 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #3054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2933 `Mg <- (Ca<=4, ID<=2, Na<=0.1, Si<=1.1) [RHS<=1]` | #2979, #2980, #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2978, #2994 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3070 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #3005 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #3016 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3019 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Na<=0.7) [RHS<=1]` | #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3130 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #3124, #3180, #3429 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3178 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #3138, #3183, #3187, #3328, #3329, #3331 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3408 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3149, #3404 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3150 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3152 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3151, #3169, #3340, #3343, #3385 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3153, #3168, #3234 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3473 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3155 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3171 `Mg <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3233, #3240, #3311, #3459 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3205 `Mg <- (Al<=0.8, Ca<=0, ID<=15, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3206, #3207, #3208, #3209, #3211, #3214, #3227, #3248, #3249, #3250, #3255, #3351, #3352, #3353, #3354, #3372, #3373, #3374, #3375, #3378, #3389, #3420, #3421, #3422, #3423, #3424, #3425, #3502 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #3221 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3232, #3236, #3237, #3460 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3235, #3239, #3313, #3314, #3319, #3320 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3301 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3391 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3392 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=0.9]` | #3426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3656, #3680, #3741 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #3517 `Mg <- (Al<=0.4, K<=0, Na<=0.1, Si<=0) [RHS<=0.8]` | #3512, #3519, #3521, #3522, #3572, #3604, #3606, #3650, #3710, #3712, #3727, #3730, #3732 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530, #3557, #3707, #3737, #3738 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3594 `Mg <- (Al<=0.5, ID<=1, Si<=0.2) [RHS<=0.8]` | #3531, #3532, #3533, #3534, #3535, #3538, #3539, #3540, #3541, #3542, #3543, #3545, #3548, #3554, #3562, #3596, #3597, #3598, #3599, #3601, #3602, #3632, #3640, #3645, #3659, #3660, #3661, #3662, #3663, #3664, #3666, #3668, #3669, #3671, #3744 | condizione ridondante × 35 |
| RHS=Mg, soglia 0.8 | #3679 `Mg <- (ID<=1, K<=0, Na<=0.9, Si<=1.5) [RHS<=0.8]` | #3584 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3591, #3647, #3674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3785 `Mg <- (Al<=0.1, Ca<=0, ID<=14, K<=0.1, Si<=0.8) [RHS<=0.7]` | #3758 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3909 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #3759, #3770, #3772, #3774, #3775, #3778, #3780, #3783, #3786, #3787, #3818, #3819, #3820, #3823, #3824, #3827, #3828, #3838, #3839, #3847, #3860, #3861, #3862, #3866, #3867, #3868 | condizione ridondante × 26 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3762 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1) [RHS<=0.7]` | #3802 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3811, #3817, #3852, #3900, #3901, #3904, #3905, #3916 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3797, #3887, #3888, #3897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3810 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3872 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #3857, #3858 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3898 `Mg <- (Al<=0.2, ID<=1, Na<=1.5, Si<=0.6) [RHS<=0.7]` | #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3954 `Mg <- (Al<=0.1, Ca<=0, ID<=13, K<=0.1, Si<=0.5) [RHS<=0.6]` | #3919, #3957 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #4051 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #3934, #3975, #3976 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4063 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #4111, #4174, #4180, #4193 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4238 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #4092, #4100, #4129, #4130, #4131, #4133, #4134, #4135, #4146, #4162, #4166, #4173, #4176, #4178, #4179, #4181, #4183, #4184, #4185, #4186, #4187, #4188, #4189, #4190, #4191, #4205, #4210, #4215, #4223, #4224, #4244 | condizione ridondante × 31 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4112, #4123, #4220, #4229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4124, #4234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4126, #4128, #4143, #4192 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4221 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #4260 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #4248, #4250, #4261, #4264, #4299, #4302 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #4329 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #4312, #4319, #4331, #4339, #4358, #4359, #4381, #4410, #4412 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #4402 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #4332, #4341, #4354, #4395, #4398, #4415 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.2 | #4438 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #4417, #4418, #4432 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4649, #4657, #4674, #4689, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 17 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4625, #4626, #4629, #4652, #4654, #4695, #4711, #4716, #4738, #4740, #4753, #4754, #4756, #4798 | condizione ridondante × 19 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4596, #4643, #4672, #4684, #4685, #4696, #4739, #4770 | condizione ridondante × 8 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4599, #4628, #4642, #4661, #4675, #4735, #4778, #4783, #4799 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4602 `Al <- (Ca<=5, ID<=1, Mg<=1, Na<=1.2) [RHS<=1.5]` | #4712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4615, #4648, #4667, #4713, #4714, #4762 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4663, #4677, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4747, #4748, #4749, #4761, #4807, #4813 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4608 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Type<=4) [RHS<=1.5]` | #4613, #4636, #4637, #4679, #4728, #4780, #4792 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4639, #4641, #4676, #4678, #4694, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4651 `Al <- (Ca<=0, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4611, #4619, #4632, #4633, #4635, #4669, #4670, #4671, #4673, #4704, #4706, #4725, #4745, #4776, #4779, #4781, #4794, #4800, #4808, #4809, #4815, #4820, #4828 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612, #4817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4614, #4620, #4623, #4682, #4683, #4720, #4726, #4803 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4624 `Al <- (Ba<=0, Ca<=1, ID<=8, Mg<=1.5) [RHS<=1.5]` | #4618, #4697, #4797, #4816 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4658, #4691, #4722, #4723, #4752, #4755 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4668, #4741 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4710, #4724, #4766, #4782, #4790, #4819, #4823, #4825 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4653, #4656, #4701, #4742, #4751, #4773, #4789 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4666 `Al <- (Ba<=0, ID<=15, Na<=0.3) [RHS<=1.5]` | #4822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4703, #4705 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4730 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4891 `Al <- (ID<=13, Mg<=0.2, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4893, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839, #4889 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4841, #4845, #4847, #4859, #4860, #4877, #4905, #4934 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4883, #4917, #4919, #4946, #4955 | condizione ridondante × 9 |
| RHS=Al, soglia 1.4 | #4843 `Al <- (K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1.4]` | #4947 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4852 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #4846, #4856 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4854, #4882, #4912, #4942, #4943 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4925, #4926, #4927, #4932 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4853, #4855, #4941 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4871, #4903, #4909, #4922 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888, #4898 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4959, #4970, #4985, #4986, #4992, #5004, #5005, #5026, #5027, #5034, #5037, #5053, #5056, #5066, #5071, #5075, #5077 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4964, #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #4993, #5007, #5031, #5033, #5042, #5089 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #4967, #4975, #4976, #4977, #4983, #4987, #4988, #4990, #5002, #5013, #5038, #5045, #5055, #5062, #5063, #5065, #5069, #5078, #5086, #5088, #5092 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4973 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #5060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4981 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.5) [RHS<=1.3]` | #4974, #5012, #5017, #5041, #5046, #5064, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #4978 `Al <- (Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4980 `Al <- (Ca<=1, Mg<=1.5, Na<=0.2, Type<=2) [RHS<=1.3]` | #4979, #5015, #5018, #5020 | sbilanciata × 4 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5094 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #5131, #5155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5216, #5235 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5231, #5233, #5234 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5241 `Al <- (Ca<=1, ID<=15, Na<=0.2) [RHS<=1.2]` | #5097, #5098, #5129, #5133, #5134, #5157, #5190, #5191, #5238, #5239, #5243 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5099, #5110, #5111, #5121, #5123, #5126, #5142, #5145, #5146, #5176, #5178, #5181, #5184, #5187, #5224, #5226, #5228, #5232, #5242, #5244, #5250 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5101, #5102, #5103, #5105, #5107, #5108, #5124, #5125, #5143, #5202 | condizione ridondante × 10 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172, #5204 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5159, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5247, #5249 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5139, #5199, #5201, #5217 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5135 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5153, #5225, #5229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5141, #5154, #5162, #5163, #5164, #5185, #5188, #5203, #5206, #5208 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5165, #5166, #5192, #5193, #5210 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5214 `Al <- (ID<=10, Mg<=0.2, Na<=0.1) [RHS<=1.2]` | #5215, #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5465 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5513 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5254, #5307, #5325, #5342, #5349 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5344, #5350, #5352, #5374, #5413, #5454, #5505, #5510 | condizione ridondante × 10 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5288, #5297, #5298, #5316, #5336, #5347, #5348, #5358, #5359, #5420, #5423, #5429, #5445, #5450 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5262, #5275, #5283, #5311, #5387, #5389, #5405, #5482, #5483, #5485, #5490 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5263, #5264, #5269, #5272, #5276, #5280, #5281, #5282, #5292, #5312, #5333, #5338, #5380, #5385, #5388, #5390, #5393, #5395, #5396, #5406, #5424, #5428, #5435, #5436, #5474, #5492, #5494, #5504, #5518, #5519 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5265, #5319, #5355, #5370, #5371, #5373, #5404, #5407, #5434, #5438, #5439, #5469, #5470 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5489, #5515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5277 `Al <- (Ca<=1, Mg<=1.5, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #5339, #5488, #5528 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5278, #5296, #5381, #5392, #5486, #5487, #5491 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5337, #5346, #5377, #5379, #5422, #5461, #5462, #5500 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5433, #5497 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5409, #5417, #5426, #5427, #5431, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 12 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5425, #5447, #5448, #5473, #5476, #5501 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5468, #5506 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5305, #5324, #5442, #5456, #5459, #5508 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5517 `Al <- (Ca<=1, ID<=15, Na<=0.1) [RHS<=1.1]` | #5310, #5411, #5415, #5509, #5520 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5321 `Al <- (Ca<=1, ID<=11, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5326, #5330 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5351 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5382, #5394 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5443 `Al <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5811 `Al <- (ID<=7, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=1]` | #5530, #5599, #5602, #5675, #5722, #5726, #5799, #5800, #5808, #5819, #5842, #5861 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5531, #5556, #5600, #5685, #5750, #5812, #5818, #5841, #5862 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5535, #5547, #5651, #5652, #5660, #5695, #5696, #5731, #5769, #5770, #5789, #5790, #5865 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5536, #5603, #5650, #5683, #5692, #5710, #5857 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5537, #5538, #5604, #5613, #5637, #5640, #5655, #5656, #5657, #5662, #5780, #5783, #5784, #5786, #5867, #5869, #5891, #5892, #5893 | condizione ridondante × 19 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5539, #5561, #5563, #5590, #5596, #5607, #5611, #5624, #5638, #5706, #5741, #5743, #5746, #5774, #5793, #5804, #5820, #5831, #5833, #5835, #5846, #5847, #5878, #5883 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5825 `Al <- (Ba<=2, ID<=12, K<=0.5, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5619, #5665, #5673, #5674, #5680, #5681, #5682, #5690, #5760, #5797, #5798, #5801 | sbilanciata × 11; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5542, #5545, #5546, #5570, #5578, #5614, #5620, #5644, #5666, #5668, #5670, #5735, #5736, #5737, #5739, #5747, #5775, #5805, #5807, #5836, #5838, #5859, #5881 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5582, #5645, #5686, #5687, #5860 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5713, #5753, #5782 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5552, #5593, #5610, #5679, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5575, #5580, #5587, #5748 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5588, #5705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5574, #5627, #5628, #5849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5591 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #5626, #5734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5595, #5597, #5598, #5636, #5693, #5694, #5721, #5752, #5762 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5863, #5871, #5872 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5618, #5676 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5621 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=4) [RHS<=1]` | #5667, #5671, #5672, #5738, #5740 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5635 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #5664, #5678, #5757, #5824, #5864 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5659, #5765, #5766, #5767, #5768, #5787, #5788 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5661 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5803, #5828, #5851, #5853, #5854 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5728, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5749 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=3) [RHS<=1]` | #5772, #5827 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #5937, #6060, #6086, #6180, #6185, #6203, #6310, #6338 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #5899 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #5900, #6071, #6078, #6251, #6252 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5901, #5917, #5929, #5931, #5990, #6079, #6081, #6084, #6164, #6184, #6233, #6254 | sbilanciata × 6; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6270, #6273, #6282, #6352, #6375, #6376 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6067, #6070, #6096, #6253, #6300 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6362 `Al <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.9]` | #5904, #5905, #5928, #6003, #6007, #6040, #6042, #6044, #6049, #6050, #6051, #6052, #6066, #6117, #6152, #6153, #6154, #6155, #6157, #6158, #6159, #6160, #6169, #6177, #6178, #6179, #6198, #6215, #6220, #6238, #6272, #6315, #6328, #6329, #6330, #6331, #6333, #6337, #6351 | condizione ridondante × 39 |
| RHS=Al, soglia 0.9 | #6385 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #5906, #6126 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #5911, #6082, #6200, #6241, #6256, #6260, #6343, #6368 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6120, #6125 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987, #6021, #6104, #6216 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231, #6232 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5920, #5946, #5956, #5957, #5980, #6100, #6194, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #5933, #6235 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #6059, #6085, #6168, #6175, #6234, #6302 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5999, #6222, #6309 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5942, #5954, #6263, #6296, #6323 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #5966, #5971, #6320 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5952 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #5961, #6360 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5960 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #5994, #6038, #6102 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6017, #6018, #6122, #6317, #6349 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #5996, #6041, #6212, #6223, #6389 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5997 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #6187, #6225 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6000 `Al <- (Ca<=1, ID<=15, K<=0, Si<=0.3) [RHS<=0.9]` | #6045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6261, #6262, #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6285 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6010, #6287, #6354 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6023, #6167, #6206, #6372, #6387 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6219 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6039 `Al <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.2) [RHS<=0.9]` | #6114, #6359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6056, #6057 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6062 `Al <- (ID<=7, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6083, #6172, #6173 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6134 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6065, #6136, #6143, #6250, #6259 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6072, #6074, #6080, #6165, #6170, #6255, #6258, #6367, #6369, #6371 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #6091, #6236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6105 `Al <- (Ca<=1, ID<=15, K<=0.4, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #6188, #6218 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6111 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #6347 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6137, #6283 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6245, #6284, #6286, #6388 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6208 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6224, #6311 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6267 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6301 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6398 `Al <- (Ca<=0, ID<=15, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6482, #6591, #6593, #6626, #6645, #6712 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6670 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6399, #6402, #6581 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6423, #6466, #6641 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6408 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #6467, #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6429, #6468, #6644 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6601 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6470, #6528, #6546, #6555, #6614 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6416, #6424, #6483, #6525, #6543, #6544, #6545, #6586, #6588, #6630, #6636, #6682, #6683, #6688, #6707, #6721, #6728, #6729, #6733 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6604, #6643 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6607 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.8]` | #6418 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6452 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6519, #6520, #6521 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6638, #6680, #6690, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6500, #6556, #6569, #6637, #6640, #6673, #6738 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6488 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.3) [RHS<=0.8]` | #6686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6736, #6739 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6491 `Al <- (K<=0, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6501 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.8]` | #6547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6508, #6633, #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6667, #6695, #6697, #6702 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6527 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6530, #6533, #6535, #6551, #6705 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597, #6655, #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6532 `Al <- (ID<=7, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=0.8]` | #6612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6691 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6554, #6610, #6613, #6615 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6558 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6570 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6765, #6869, #6899, #6928, #6984, #6993, #7023, #7079, #7080, #7103, #7121, #7129, #7143 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6774, #6824, #6827, #6868, #6900, #6913, #6929, #6965, #7018, #7055, #7076, #7095, #7114, #7119, #7124, #7138 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6792, #6873, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6794, #6795, #6814, #6817, #6831, #6872, #7101 | condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6819, #6832, #6876, #6880, #6888, #7098 | condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #6797 `Al <- (Ba<=0, Ca<=1, ID<=13, K<=0.4, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6816, #6883, #6885, #6927, #7000 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6820 `Al <- (Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.7]` | #6877, #6889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7019, #7092, #7122 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6834 `Al <- (Ca<=0, ID<=15, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6918, #6919, #6962, #6967, #6981, #6989, #6997, #7035, #7040, #7108, #7118 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7010, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133, #7135 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7083, #7090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6944, #7026, #7082, #7086, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #6979, #7021, #7037 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #6945 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6884, #7100 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6912 `Al <- (ID<=8, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6896, #6924, #6947, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6904 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #7099 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6908, #6999 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6917, #6998 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6934 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #7022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6939 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6941, #7027, #7029 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6942, #7028 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7025, #7084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7208, #7362, #7519 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7210, #7324, #7361, #7465 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7256, #7383, #7388, #7423, #7473, #7506, #7532, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7180 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #7235, #7254, #7375, #7389, #7401, #7413, #7461 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7452, #7479, #7517 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7356 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #7187, #7481, #7503 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490, #7494, #7495 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #7193 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #7300, #7329, #7411, #7440, #7467, #7502, #7520 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7209 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #7202, #7462, #7483, #7516 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261, #7274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7255 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7236, #7376, #7409 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7406, #7539 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7382, #7402 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7372 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7240, #7243, #7404, #7405, #7410 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7436 `Al <- (Ba<=0, Ca<=1, ID<=14, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.6]` | #7242, #7441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7273 `Al <- (Ba<=0, Ca<=0, ID<=6, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7332, #7346, #7433 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7294, #7431 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7430, #7505 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7297 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #7373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7492 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7301, #7435, #7497 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7302 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #7330 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7307 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #7310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7541 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.6]` | #7369, #7419 | sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #7509 `Al <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7432 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7493 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7595, #7615, #7641, #7765, #7823, #7844 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7618, #7812, #7839, #7841 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #7748 `Al <- (ID<=2, K<=1.3, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #7614, #7840, #7869, #7871, #7890 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7759 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #7665, #7766, #7784, #7822, #7888 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7705, #7770, #7771, #7793, #7849, #7850, #7862 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7708 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #7806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7779, #7783, #7887 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8007, #8035, #8059, #8062, #8068 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #8002 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #8010, #8014, #8089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8106 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8253, #8261, #8264, #8267, #8274, #8276, #8297, #8305, #8526 | condizione ridondante × 9 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8591 `Si <- (Al<=0.1, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8262, #8298, #8300, #8303, #8428, #8529, #8610 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8279 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8282, #8414, #8452, #8478, #8479, #8494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8460, #8491, #8538, #8567 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8565 `Si <- (Ca<=1, ID<=4, K<=0) [RHS<=1.5]` | #8285, #8286, #8443, #8580, #8602, #8633 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477, #8579 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8288, #8658 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8473, #8638 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8294, #8496, #8582, #8588 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8295, #8319, #8337, #8374, #8376, #8377, #8423, #8518, #8525, #8527 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302, #8328, #8503, #8514, #8516, #8639, #8641, #8642 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8307 `Si <- (Al<=0, Ba<=0, Ca<=1, Na<=1.3, Type<=0) [RHS<=1.5]` | #8346, #8363, #8387, #8469, #8553, #8559 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8334 `Si <- (Al<=0.1, Ca<=2, K<=0.3, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8320, #8335, #8341 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8657 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8360, #8361, #8362, #8501, #8502, #8505, #8511, #8569, #8659 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8364, #8426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8367 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8369 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8433, #8615 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8390 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8396 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.7, Na<=0.9, Type<=1) [RHS<=1.5]` | #8402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8431 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8592, #8609 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8482, #8653, #8655 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8444, #8461, #8568, #8601, #8623 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8454, #8484 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8449 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8537, #8573, #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8465 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.1) [RHS<=1.5]` | #8563 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8472 `Si <- (Al<=0.2, Ba<=2, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8570 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8625 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8603 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=0) [RHS<=1.5]` | #8488, #8581 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8492 `Si <- (Al<=0.3, ID<=3, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8493, #8542 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8508 `Si <- (Ca<=1, K<=0.7, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8535 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8626 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8577 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8558 `Si <- (Al<=0.3, Ba<=2, Ca<=1, Mg<=0, Na<=1.1, Type<=1) [RHS<=1.5]` | #8572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8566 `Si <- (Al<=0.3, Ba<=2, ID<=4, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8651 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0.4, Na<=1.2) [RHS<=1.5]` | #8652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8669 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8679, #8680, #8701, #8702, #8705, #8713, #8727, #8732, #8752, #8824, #8828 | condizione ridondante × 11 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8815, #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8696 `Si <- (Ba<=0, Ca<=1, K<=0, Mg<=1, Na<=0.6, Type<=3) [RHS<=1.4]` | #8857, #8858, #8861 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8704, #8902, #8906 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8822 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8710 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.4]` | #8715, #8733, #8734, #8735, #8736 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8730, #8836, #8845 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8731 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #8827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8781 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=1.5) [RHS<=1.4]` | #8754, #8787, #8788 | sbilanciata × 3 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8797 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8792 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8923 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #8926, #8927, #8928, #8949, #8952, #8973, #9117, #9269 | condizione ridondante × 8 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9023, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9105 `Si <- (Ca<=1, ID<=4, K<=0.5, Na<=0.5) [RHS<=1.3]` | #8937, #8939, #9020, #9103, #9104, #9113, #9115, #9116, #9153, #9165, #9170, #9202, #9208, #9316 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022, #9089, #9100, #9169, #9310 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #8942, #8977, #8983, #8984, #8985, #9010, #9039, #9052, #9175, #9183, #9186, #9187, #9216, #9239, #9240, #9248, #9281 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9264 `Si <- (Al<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #8950, #9040, #9197 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #8956 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8974, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8959, #8962, #8970, #8971, #8972, #9146 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #8960 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9171, #9235, #9236, #9237, #9251, #9257 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #8968, #9309 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9027 `Si <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8975, #9286 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003, #9173 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9002, #9099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9073, #9191 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9135, #9292 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9212 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9041, #9043, #9283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9142 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9055, #9059, #9063, #9258 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9072 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=15, Na<=0) [RHS<=1.3]` | #9162, #9233, #9322, #9323 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9075 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9198 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9077 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.1) [RHS<=1.3]` | #9267, #9291 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9078, #9132, #9284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9097 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9118 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.3]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9252 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9138 `Si <- (Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.3]` | #9182 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9193 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9200, #9201, #9275 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9194 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9227 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9352, #9397, #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9334, #9694 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9337, #9403, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9336 `Si <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9357, #9409, #9463, #9515, #9566, #9567, #9572, #9653, #9654, #9666, #9667, #9669, #9772, #9774 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9410, #9513, #9516, #9589, #9590, #9614, #9636, #9763 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9461, #9462, #9635, #9698 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9343 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9347, #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621, #9625 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9369 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #9348, #9370, #9371, #9430, #9431, #9433, #9472, #9502, #9522, #9620 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9351, #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9363, #9586 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9354, #9533, #9565 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9676, #9677, #9679, #9689, #9692 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9359, #9757 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9364, #9400, #9494, #9510, #9550, #9552, #9561, #9562, #9563, #9646, #9678, #9693, #9718 | condizione ridondante × 13 |
| RHS=Si, soglia 1.2 | #9367 `Si <- (Ba<=0, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9450, #9748 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9382 `Si <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9390, #9415, #9600 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9761 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9755 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744, #9745 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9468, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9553 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9612, #9631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9598 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=1) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9736 `Si <- (Fe<=0, ID<=9, K<=0.5, Na<=0) [RHS<=1.2]` | #9434, #9464, #9539, #9610, #9668, #9670, #9773 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662, #9686 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549, #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9456, #9506, #9509, #9514, #9747 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9479, #9619 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9628 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9504, #9555, #9638 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720, #9726 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9511 `Si <- (ID<=5, K<=0, Mg<=0, Na<=1.5) [RHS<=1.2]` | #9696 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9530 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9580, #9591 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9702 `Si <- (Al<=0.7, Mg<=1.5, Na<=0, Type<=0) [RHS<=1.2]` | #9534, #9673 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9542, #9618 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9771 `Si <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=1.2]` | #9557 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9564, #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9579 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9583, #9584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9581 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9582, #9585 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9622 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10080 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #9777, #9881, #10039 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9875 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9784, #9792, #9964, #10002, #10028, #10029 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10034 `Si <- (Al<=0.2, K<=0.4, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9787, #9874, #9878, #10025 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #9877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9793, #9924 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9808, #9863, #9869, #9931, #9935, #9940, #10016 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9901, #9932, #10018, #10057, #10076, #10077, #10103 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9919, #9937, #9979, #9985 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9941, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9811 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #9817, #9818, #9951, #9983, #9988, #9989, #9993, #9996 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.1 | #10079 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #9813, #9821 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #9816 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9917, #9973, #10093 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #10012, #10040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9870, #10081 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #10015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879, #10032 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9981, #9982, #9984, #9987 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9908, #9914 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9915 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9918, #9934, #9980 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9939 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9957 `Si <- (Al<=0.2, Ba<=2, ID<=13, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.1]` | #10072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9966 `Si <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #9967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10014 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10036 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10023 `Si <- (Ba<=0, ID<=3, K<=1.5, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #10038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10084 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10257 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10249, #10250, #10251, #10305, #10403, #10422, #10461, #10467, #10468, #10469 | condizione ridondante × 12 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10119, #10133, #10139, #10142, #10143, #10144, #10174, #10175, #10177, #10180, #10270, #10290, #10335, #10363, #10364, #10365, #10376, #10387, #10388, #10454, #10510, #10546, #10560 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 11 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10173, #10276, #10292, #10531 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10164, #10165, #10516, #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10134, #10254, #10392, #10564 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10407, #10491, #10492, #10495 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10147 `Si <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0) [RHS<=1]` | #10137, #10179, #10302, #10446, #10459, #10460, #10511, #10551, #10568, #10569 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10145 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #10138, #10268, #10456 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10140 `Si <- (ID<=4, K<=1.5, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10267, #10455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10141, #10155, #10158, #10170, #10280, #10383, #10563 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10168 `Si <- (ID<=15, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #10150, #10269, #10519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10151, #10162, #10169, #10379, #10380, #10390 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10203, #10212, #10391 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10166 `Si <- (ID<=3, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10200, #10201, #10213, #10234, #10281, #10322, #10329, #10331, #10332, #10405 | condizione ridondante × 10 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176, #10334 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10172 `Si <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10513, #10515, #10527 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10271 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #10185, #10191, #10272, #10273, #10274, #10397 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10194, #10198, #10275, #10409, #10496 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10372 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.7) [RHS<=1]` | #10199, #10324, #10328 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10205, #10348, #10358, #10361, #10484 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10239, #10320, #10534, #10559 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10245 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0, Na<=0.8, Type<=0) [RHS<=1]` | #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10289 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10247, #10293, #10457, #10545 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10345, #10350 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10285 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10462 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10327 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10533 `Si <- (Fe<=0, ID<=15, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #10347 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10354 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10415 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10552 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10400, #10408, #10558 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10813 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #10580, #10593, #10604, #10605, #10671, #10673, #10762, #10769, #10874 | condizione ridondante × 9 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10591, #10597, #10598, #10602, #10608, #10610, #10652, #10675, #10693, #10713, #10714, #10719, #10720, #10723, #10763, #10766, #10790 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592, #10596, #10607, #10609, #10611, #10620, #10659, #10728, #10764, #10777, #10872 | condizione ridondante × 12 |
| RHS=Si, soglia 0.9 | #10621 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #10589, #10663, #10732, #10787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10590, #10601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10595, #10599, #10606, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10716 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10631, #10658 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10711 `Si <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10657, #10794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10661, #10662, #10694 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10754, #10791, #10830 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715, #10717 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10689, #10740, #10774, #10779, #10817 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781, #10857 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10752 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10741 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10796, #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10768 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10782 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10806, #10812 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10889 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.8]` | #10910, #10947, #10948, #10949, #10950, #10958, #10990, #11054, #11063, #11078, #11115, #11117, #11127, #11201, #11216 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10903, #10909, #10914, #10919, #10972, #11105 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10912 `Si <- (Ca<=1, ID<=12, Mg<=0.9, Na<=0) [RHS<=0.8]` | #10921, #10999, #11106, #11175, #11176, #11202, #11223 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #10925, #10980, #10992, #10993, #11000, #11017, #11025, #11027, #11081, #11085, #11187 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944, #10988, #10989, #11022, #11024, #11030, #11031, #11209, #11211, #11212 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11131 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #11123, #11124, #11168 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11214 `Si <- (Al<=0.1, Ca<=1, ID<=1, Na<=0.5) [RHS<=0.8]` | #11013, #11164 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11014, #11016, #11057, #11064, #11099, #11116, #11125, #11165, #11169, #11206 | condizione ridondante × 10 |
| RHS=Si, soglia 0.8 | #11070 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #11029, #11088 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278, #11288 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11347, #11402 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11456 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #11467, #11473, #11475, #11479, #11483 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11658 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11611 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11648 `K <- (Al<=1.3, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.5]` | #11612, #11647, #11652 | sbilanciata × 3 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11620 `K <- (Ba<=1, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11619, #11657 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11625, #11664, #11667 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11665 `K <- (Al<=0.4, Ba<=0, Na<=0.1) [RHS<=1.5]` | #11628, #11629, #11642 | condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11630 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11636, #11653 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11673 `K <- (Al<=0.5, Ca<=4, ID<=4) [RHS<=1.5]` | #11631, #11634, #11635, #11644, #11646 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11637 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11688 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11687 `K <- (Ca<=2, ID<=15, Na<=0.2) [RHS<=1.5]` | #11651 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11663 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #12186 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11998, #12032 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #11694, #11717, #11794, #11861, #11870, #11901, #11961, #11972, #11980, #11983, #11993, #12171, #12177, #12187 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11996, #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11697, #11698, #11722, #11742, #11745, #11750, #11751, #11752, #11753, #11772, #11773, #11774, #11815, #11816, #11824, #11834, #11954, #11970, #12010, #12027, #12028, #12044, #12045, #12046, #12053, #12054, #12072, #12078, #12080, #12115 | condizione ridondante × 30 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11754, #11829, #11969, #11971, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11700, #11701, #11702, #11732, #11760, #11817, #11826, #12029, #12048, #12067, #12068, #12090, #12117, #12119, #12120 | sbilanciata × 10; condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703, #11730, #11939, #11942, #12108, #12109 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11704, #11748, #11835, #12098, #12099, #12104, #12105, #12106, #12154, #12155, #12161, #12164, #12169 | condizione ridondante × 13 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11708, #11866, #11920, #12166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973, #12018 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11786, #11791, #11793, #11827, #11846, #11878, #11881, #11960, #12009, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 15 |
| RHS=K, soglia 1.4 | #11995 `K <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=1.4]` | #11716 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11865 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11756, #11919, #12019, #12022, #12110, #12135 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724, #11735 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11725, #11731, #11775, #11797, #11888, #11889, #11914, #12005, #12006, #12007, #12073, #12129, #12130 | condizione ridondante × 13 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11739, #11832, #11887, #11946, #11949, #11953, #12049, #12089, #12114, #12141 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11906 `K <- (Al<=0.8, Ca<=4, ID<=4, Na<=0.3) [RHS<=1.4]` | #11734, #11780, #11807 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11737, #11782 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11743, #11746, #11747, #12149, #12150 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #11744, #11766, #11892, #12050, #12082, #12152, #12153 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #11749, #11894, #11895, #11896, #12071 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #12088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11814, #11818, #11819, #11821, #11822, #11833, #11886, #11893, #11941, #11947, #12021, #12060, #12077, #12079, #12091, #12167 | condizione ridondante × 16 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11944, #11951, #12158, #12160 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #11767, #11940, #12081, #12159 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11769, #12097, #12102, #12151 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11958 `K <- (Al<=0.8, Ca<=1, Na<=0.1) [RHS<=1.4]` | #11771, #11823, #11956, #12024, #12031, #12121 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11776, #12034, #12036 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11779, #11805, #11847, #11848, #11852, #11868, #11929, #11932, #11979, #12030 | condizione ridondante × 9; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11890 `K <- (Al<=1.1, Fe<=0, ID<=2, Si<=1.5) [RHS<=1.4]` | #11778, #11806, #11850, #11851, #11903, #11930, #11931 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12001 `K <- (Al<=0.3, Ca<=4, ID<=4) [RHS<=1.4]` | #11781, #11796, #11798, #11801, #11810, #11860, #11872, #11873, #11874, #11882, #11911, #11989, #12002, #12124, #12126, #12132, #12183 | condizione ridondante × 8; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11783, #11933, #11934, #11935 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11785, #11842 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11788 `K <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11902, #11962 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11856, #11879, #11880, #11912, #11978, #12083, #12170 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11790, #11792, #11936, #11937, #12033, #12035 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11795, #11800, #11869, #11871, #12000, #12123 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11799 `K <- (Al<=0.6, Ba<=1, ID<=7, Mg<=0.9) [RHS<=1.4]` | #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11808 `K <- (Al<=1.1, ID<=15, Na<=0.1, Type<=0) [RHS<=1.4]` | #11837, #11959 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913, #11984, #11991 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812, #12140 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12037 `K <- (Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=1.4]` | #11813, #11897, #12025, #12118 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #11845, #12008 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11830, #11885, #11974, #11976, #12012, #12023, #12057, #12063, #12064, #12075, #12076, #12116 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12051, #12052 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #11922, #11928, #12069, #12144, #12146, #12165 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11915 `K <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.4]` | #12041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11916 `K <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12026, #12137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #12066, #12122, #12157 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #12094, #12156, #12163, #12168 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12189 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12206 `K <- (Al<=0.5, Si<=0) [RHS<=1.3]` | #12190, #12198 | condizione ridondante × 2 |
| RHS=K, soglia 1.3 | #12191 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12196, #12197, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12247, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12224, #12246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12222, #12223, #12244, #12261, #12266, #12267, #12274, #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12229, #12230, #12231, #12234, #12265, #12268 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12220, #12254, #12271 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12257 `K <- (Al<=0.8, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12240, #12242, #12273 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12411 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12281, #12300, #12301, #12305, #12306, #12307, #12311, #12312, #12329, #12331, #12334, #12335, #12358, #12361, #12364, #12365, #12369, #12374, #12384, #12385, #12393, #12395, #12410, #12416 | condizione ridondante × 22; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12299, #12337, #12367, #12375, #12377, #12392, #12414, #12415 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12292, #12294, #12295, #12296, #12310, #12323, #12324, #12348, #12440, #12446 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12317, #12319, #12421, #12447, #12452 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12366 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12379, #12387, #12435 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12370, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12321, #12328, #12426, #12437 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #12291 `K <- (Ca<=2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320, #12396, #12418 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12376, #12391, #12394, #12397, #12398, #12417, #12433 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12406, #12424 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12363, #12419 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12314 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442, #12445 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12400, #12441 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12333, #12434 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12342, #12344, #12407, #12408, #12409 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12432 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12462 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | #12456, #12463, #12478, #12479, #12480, #12519, #12522, #12559, #12560, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 17; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12614 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1]` | #12457, #12469, #12470, #12474, #12485, #12513, #12615 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12458, #12461, #12494, #12500, #12589, #12592, #12594, #12599, #12603, #12605, #12632, #12683, #12687 | condizione ridondante × 13 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12459, #12460, #12501, #12525, #12526, #12538, #12539, #12540, #12583, #12584, #12586, #12587, #12588, #12593, #12598, #12600, #12606, #12619, #12621, #12623, #12624, #12625, #12635, #12663, #12688, #12692 | condizione ridondante × 22; sbilanciata × 4 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12493, #12507, #12508, #12535, #12545, #12546, #12547, #12597, #12620, #12633, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 16 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12701 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12495, #12510, #12612, #12657 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12637 `K <- (Al<=0.4, Ca<=1, Mg<=1.5) [RHS<=1]` | #12471, #12563, #12616, #12636, #12668, #12691 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12472, #12509, #12548 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12476, #12484, #12537, #12551, #12552, #12553, #12554, #12555, #12671, #12673, #12675 | condizione ridondante × 11 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12477, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12669, #12670, #12674, #12693, #12694, #12720 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12520, #12521, #12562, #12681 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12528, #12529, #12704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12489 `K <- (Al<=0.7, Ca<=1, Si<=0.5) [RHS<=1]` | #12719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12569, #12571, #12590, #12591, #12601, #12602, #12613, #12631, #12634, #12656, #12658 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12516, #12696 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12517, #12577, #12578, #12647, #12648, #12649, #12680, #12706, #12711 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12523 `K <- (Ba<=1, Ca<=1, ID<=15, Na<=1.3) [RHS<=1]` | #12518, #12561, #12564, #12572, #12641, #12643, #12712 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12607, #12678, #12679 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12556 `K <- (Ba<=0, Na<=0.1, Si<=0.7, Type<=3) [RHS<=1]` | #12565, #12697 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12703 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12610 `K <- (Al<=1.1, Ba<=0, ID<=10, Mg<=1.3, Na<=1.1) [RHS<=1]` | #12642, #12644, #12677 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707, #12710 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12737, #12741, #12754, #12777, #12791, #12792, #12846, #12847, #12850, #12851, #12889, #12890, #12921, #12922, #12923, #12924, #12925, #12926, #12927, #12928, #12930, #12964, #12965, #12966, #12967, #12969, #12970, #12971 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13001 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #12727, #12743, #12760, #12762, #12772, #12797, #12799, #12802, #12804, #12809, #12827, #12829, #12830, #12831, #12832, #12835, #12837, #12848, #12903, #12948, #12952, #12956, #12981, #12988, #12990, #12991, #12999, #13014, #13016, #13017 | condizione ridondante × 23; sbilanciata × 7 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12728, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12801, #12810, #12813, #12834, #12843, #12844, #12845, #12904, #12905, #12908, #12945, #12946, #12950, #12993, #12995, #13002, #13015 | condizione ridondante × 24; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12729, #12731, #12733, #12778, #12780, #12800, #12805, #12816, #12818, #12819, #12820, #12821, #12865, #12866, #12871, #12878, #12881, #12897, #12898, #12901, #12916, #12917, #12918, #12931, #12933, #12974, #12975, #12979 | condizione ridondante × 25; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12738, #12765, #12766, #12769, #12773, #12774, #12775, #12886, #12941, #12942, #13009 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12794, #12826, #12887, #12888, #12998 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12884, #12885, #12910, #12912, #12957, #13003, #13008 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12763 `K <- (Al<=0.5, Ca<=0, Si<=1.3) [RHS<=0.9]` | #12756, #12758, #12770, #12771, #12782, #12833, #12864, #12883, #12902, #12907, #12911, #12939, #13000 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12836, #12838, #12839, #12841, #12849, #12944, #12955, #12961, #12982, #12992, #12996 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12989, #13012, #13013 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12764, #12779, #12868, #12869, #12892, #12943 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12767, #12817, #12867, #12870, #12872, #12873, #12874, #12895, #12899, #12919, #12932 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12776, #12786, #12787, #12789, #12790, #12853, #12854, #12963, #12968 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12980 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #12783, #12811, #12958, #12959 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12812, #12822, #12900, #12935, #12936, #12937, #12976 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12824 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #12960, #13007, #13011 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962, #12997 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12842, #12994 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12977 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #12983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13022, #13581 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13025, #13026, #13027, #13028, #13029, #13046, #13047, #13048, #13050, #13051, #13052, #13053, #13064, #13085, #13086, #13087, #13144, #13147, #13149, #13150, #13152, #13178, #13244, #13246, #13250, #13254, #13260, #13289, #13336, #13423, #13428, #13431, #13433, #13434, #13449, #13451, #13452, #13453, #13484, #13485, #13492, #13493, #13495, #13524, #13525 | condizione ridondante × 35; sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13243, #13247, #13257, #13290, #13337, #13425, #13483, #13544, #13545 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191, #13212, #13307, #13317, #13371, #13400, #13401, #13406, #13409 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13034, #13035, #13076, #13134, #13185, #13211, #13222, #13272, #13316 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13091 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13070, #13073, #13128, #13183, #13210, #13215, #13276, #13299, #13300, #13313, #13315, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13214 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.8]` | #13041, #13189, #13213, #13301, #13314, #13372, #13373 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13328, #13355, #13469, #13508 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13044, #13089, #13202, #13203, #13216, #13275, #13302, #13312, #13322, #13360, #13366, #13367, #13370, #13379, #13381, #13419, #13458, #13463, #13464, #13504 | condizione ridondante × 18; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13187, #13188, #13190, #13192 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13253 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13049, #13056, #13065, #13066, #13230, #13232, #13252, #13255, #13256, #13258, #13259, #13335, #13338, #13339, #13342, #13424, #13426, #13494, #13559 | sbilanciata × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13054, #13125, #13127, #13135, #13136, #13137, #13194, #13195, #13348, #13349, #13554 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13062, #13063, #13182, #13226, #13227, #13345, #13346, #13526, #13527, #13532 | sbilanciata × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13109, #13418, #13474, #13478, #13479 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13294, #13376 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13365 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #13072, #13074, #13324, #13465 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517, #13519, #13571 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13117, #13124, #13138, #13140, #13141, #13351 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13114, #13165, #13217, #13297, #13303, #13304, #13305, #13306, #13309, #13311, #13321, #13325, #13326, #13329, #13332, #13353, #13354, #13362, #13368, #13369, #13374, #13377, #13382, #13385, #13386, #13417, #13420, #13503 | condizione ridondante × 25; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13093, #13155, #13161, #13340, #13413, #13574 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13095, #13248, #13511, #13513, #13515, #13563, #13564, #13565, #13566, #13569 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13174, #13318, #13408, #13561, #13568 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13391 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13099, #13101, #13102, #13249, #13512, #13533, #13534, #13567 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13514, #13535 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390, #13397, #13398 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13105 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #13145, #13148, #13156, #13157, #13164, #13341, #13437, #13488, #13489 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13166, #13169, #13233, #13235, #13292, #13327, #13330, #13468, #13476, #13507 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13350 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=1, Type<=1) [RHS<=0.8]` | #13116, #13204, #13207, #13209, #13457, #13496 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13120 `K <- (Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.4, Type<=1) [RHS<=0.8]` | #13131, #13132, #13219, #13221, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13220, #13310, #13347, #13375, #13384, #13421, #13460, #13461 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13130, #13205, #13502 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13123 `K <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.4, Type<=2) [RHS<=0.8]` | #13206, #13364 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13133, #13319, #13320, #13358, #13359 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13286 `K <- (Al<=0.4, Ca<=1, ID<=13, Si<=1.1) [RHS<=0.8]` | #13143, #13228, #13229, #13269, #13270, #13429, #13550, #13552, #13553 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13160 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.4) [RHS<=0.8]` | #13436 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13583 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #13163 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13168, #13236, #13482 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13170 `K <- (Al<=0.1, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13184 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13172, #13518, #13536 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13343 `K <- (Al<=1.1, Ba<=0, ID<=10, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #13177, #13438, #13440, #13450, #13490 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13245 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.5, Type<=1) [RHS<=0.8]` | #13179, #13180, #13251, #13334, #13344, #13427, #13435, #13439, #13487, #13491 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13285, #13582 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13378 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #13218, #13296, #13357, #13361, #13380 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13234, #13475 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13263 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13261, #13486 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13268, #13281, #13283 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13539 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13543 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=12) [RHS<=0.8]` | #13432 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13548 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #14003, #14198 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13586 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #14004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13684, #13740, #14005 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13748, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13591 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=13, Si<=0.4) [RHS<=0.7]` | #13593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13783, #14217, #14221 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13598 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=15, Si<=1.3) [RHS<=0.7]` | #13600, #14202 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13606, #13609, #13703, #13722, #13849, #14131, #14132 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13803 `K <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13607, #13610, #13700, #13892, #14128 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14133 `K <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #13608, #13702 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13611, #13749, #13753, #14168 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13839, #13886, #13947, #13989, #13994, #14041, #14139, #14243, #14270 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13731, #13752, #13770, #13772, #13939, #14059, #14112, #14157, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 20 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13726, #13963 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13730 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.4) [RHS<=0.7]` | #13617, #13771 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13732, #13910, #14166, #14176, #14178 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13676, #13782, #13980, #14025, #14098, #14153, #14298 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13674, #13675, #13786, #13787, #13789, #13790, #13795, #13855, #13887, #13889, #13901, #13950, #14079, #14185, #14188, #14189, #14256, #14259, #14297 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13793, #13900, #13949, #14007, #14077 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13623, #13634, #13650, #13651, #13654, #13678, #13755, #13781, #13785, #13806, #13817, #13854, #13902, #13903, #13945, #13951, #13975, #14026, #14050, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14255, #14299, #14318 | condizione ridondante × 22; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13625, #13626, #13628, #13633, #13791, #13797, #13800, #13801, #13893, #13895, #13978, #13981, #13982, #13984, #13985, #13986, #13995, #14006, #14080, #14192, #14254, #14260, #14261 | condizione ridondante × 23 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13627, #13630, #13799, #13977, #13983 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13638 `K <- (Ca<=0, Fe<=0, ID<=13, Si<=1) [RHS<=0.7]` | #13922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #14258, #14303 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648, #13652, #13813, #13814, #14121, #14319 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13649, #13670, #13680, #13754, #13788, #13816, #13953, #13979, #14027, #14049, #14123, #14187, #14234, #14257, #14317 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14233 `K <- (Al<=0.1, Ba<=0, ID<=15, Si<=0.2) [RHS<=0.7]` | #13653 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13660, #13954, #13955, #13956, #13957, #13961, #14020, #14102, #14292, #14293 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13836, #13842, #13866, #13881, #13883, #13884, #13913, #13914, #13934, #13935, #13936, #13938, #13964, #13966, #13988, #13993, #14013, #14066, #14096, #14138, #14271, #14273, #14278, #14290, #14291, #14314, #14316 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.7 | #13931 `K <- (Al<=0.4, Ba<=0, Ca<=2, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13665, #13870, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #13751, #14038 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14268 `K <- (Al<=0.6, Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #14039, #14040, #14237, #14241 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #13669 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #14037, #14238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13738, #13974, #14184 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13973, #13976, #14149 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14081, #14082, #14084, #14148, #14193 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13681, #13682, #13687, #13747, #13968, #14076, #14086, #14089, #14119, #14279, #14281 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13691, #13830 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13718 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13692, #13715, #13820 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13693, #13826, #14145, #14304 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13694 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14083, #14146, #14253 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14094 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14095, #14109 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13766, #13896 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13725, #14269, #14283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #13733, #13841, #13905, #13907, #14155, #14158, #14165, #14177, #14236 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13965 `K <- (Al<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13736, #13863, #14072, #14097, #14315 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14199 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13773, #13774, #13777, #13911, #13912, #14042, #14099, #14101, #14294, #14295 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #13769, #14069, #14113, #14114 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13779 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=15, Mg<=1.3, Si<=0.3) [RHS<=0.7]` | #14197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #14229 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13888, #14078 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13796 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #14191, #14195 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13798 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13804 `K <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13891, #14127, #14129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #13809 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125, #14130 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13833, #13926, #13930, #14009, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13909, #14036, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13859, #13862, #13906, #13908, #14137, #14141, #14160, #14206 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13853 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #13924, #13927, #14008 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13916 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #13857 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14028, #14064, #14104, #14282, #14287, #14296 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13879 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #14286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13921 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #13898, #14302 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14035 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.7]` | #13904, #14053, #14156, #14161, #14162, #14170, #14171, #14172, #14173, #14174, #14179, #14180, #14182, #14203, #14204, #14207, #14211, #14212, #14213, #14214, #14244, #14248 | sbilanciata × 16; condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13987, #14011 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13932, #13960, #14019, #14023, #14118, #14275 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13933, #14022, #14060, #14070, #14276 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952, #14106 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14288 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #13999 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14012 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #14034, #14142 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14088 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #14143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14136, #14167, #14181, #14215 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14200 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #14201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14329, #14454, #14456, #14458, #14696, #14698, #15033 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14376, #14897, #14945, #14955, #14956, #15193 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #14614, #15369 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14439, #14440, #14487, #14488, #14491, #14492, #14493, #14494, #14504, #14518, #14520, #14537, #14543, #14544, #14547, #14555, #14562, #14566, #14567, #14568, #14621, #14627, #14631, #14725, #14732, #14782, #14791, #14793, #14795, #14797, #14806, #14807, #14892, #14901, #14902, #14905, #14913, #14914, #14926, #15051, #15059, #15063, #15064, #15066, #15067, #15068, #15069, #15070, #15077, #15092, #15099, #15140, #15141, #15142, #15143, #15144, #15147, #15148, #15149, #15150, #15151, #15153, #15154, #15223, #15233, #15234, #15235, #15236, #15237, #15238, #15239, #15240, #15241, #15264, #15265, #15281, #15283, #15284, #15285, #15288, #15289, #15290, #15329, #15330, #15336, #15337, #15344, #15345, #15346, #15351, #15358 | condizione ridondante × 80; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14378, #14633, #14701, #14702, #15065, #15076, #15163, #15339 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357, #15359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #14632, #14731, #14968, #15204, #15322, #15347 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #14513, #15209, #15211 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14347 `K <- (Al<=1, Ca<=1, Mg<=0.1, Na<=1.5, Type<=0) [RHS<=0.6]` | #14509, #14515, #15210 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14867 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14363 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14353, #14369, #14482, #14653 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14354, #14655, #15124 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645, #14996, #15001 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14643, #14646, #14648, #15122, #15123 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14364, #14414, #14481, #14483, #14599, #14647, #14654, #14770, #14829 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15250 `K <- (Ca<=1, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14359, #14362, #15000, #15002, #15003 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14838 `K <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14366, #14644, #14840, #15173 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14673, #14681, #15005 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14371, #14417, #14560, #15053, #15102, #15145, #15146, #15257 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14377 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14465, #14898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14379 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14384, #14385, #14389, #14392, #14403, #14448, #14463, #14464, #14478, #14521, #14523, #14581, #14594, #15030, #15107, #15108, #15177, #15224 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14380, #14397, #14398, #14399, #14401, #14402, #14814, #14825, #15015, #15016, #15017, #15018, #15228 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14530 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #14381, #14387, #14572, #14573, #14612, #14709, #14852, #14853, #14855, #14887, #15080, #15096, #15179, #15266, #15286, #15362 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14826, #15175, #15180, #15287 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14386 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #14637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #14712, #15098, #15252, #15376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14390, #14391, #14393, #14396, #14407, #14408, #14409, #14410, #14411, #14413, #14584, #14817, #14819, #14839, #14841, #15022, #15029, #15047 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #14404, #14405, #14406, #14816, #15009, #15010, #15012, #15021, #15044, #15045, #15046, #15225 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416, #14579, #14818 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14400, #14437, #14585, #14587, #14822, #14823, #14918, #15011, #15013, #15019, #15023, #15028, #15116, #15117, #15119, #15169, #15178, #15267 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14412, #14703 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14415, #14771, #14846, #15110 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #15086 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15091 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14425, #15244, #15272 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14675 `K <- (Ca<=1, ID<=4, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #14426, #14429, #14430, #14671, #14850, #15280 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #15245 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14427, #14766, #15232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676, #14680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14885, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14574, #14575, #14682, #14872, #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14538 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #14441, #14540, #14541, #14716, #14717, #14719, #15083, #15084, #15133, #15137, #15181, #15183, #15191 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14446, #14468, #14469, #14472, #14522, #14591, #14812, #14820, #14821, #14835, #15008, #15024, #15105, #15106, #15109, #15126, #15167, #15229, #15365 | condizione ridondante × 19 |
| RHS=K, soglia 0.6 | #14882 `K <- (Al<=0.1, ID<=5, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14447, #14888, #15081, #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14660, #15162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15166 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #14457, #14697 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14460 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=1.3, Si<=0.3) [RHS<=0.6]` | #15386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14467, #14590 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14593, #15025, #15368 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14486 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #14563, #14907, #15052, #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14517, #15212, #15213, #15307, #15310 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14500 `K <- (Ca<=2, Mg<=1.5, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14626, #14729, #14787, #15155 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14503, #15320, #15338, #15340 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14556, #14749, #14779, #15215, #15222 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14508, #14805, #15296, #15297, #15298 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15326 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14511, #14743, #14755, #15301, #15325 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14512, #14516, #14811, #15259, #15300, #15302, #15303, #15304, #15305, #15306 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14514 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #15221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14636 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14603, #14813, #15082 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14539, #14558, #14714, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14786, #15216, #15219 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #15316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14607, #14736, #14943, #14944, #14946, #14947, #14948, #14950, #14951, #14983, #14984, #14985, #14986, #15038, #15039, #15101, #15186, #15189 | condizione ridondante × 19 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14661, #14663, #14745, #14783, #15217 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14794 `K <- (Ba<=1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14728, #14906, #14970 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14699, #14954, #14957, #14958, #14960, #14961 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15295 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.5) [RHS<=0.6]` | #14596, #14597, #14598, #14757, #14847, #14848, #14991 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14767 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14600, #14758, #14760, #14769, #14992, #14993, #14994 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14601 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14602, #14707, #15160, #15161, #15378, #15385 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14929 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=0.6]` | #14604, #14606, #14933, #14935, #14937, #15090 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14939 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14605, #14735, #14737, #14738, #14934, #14971, #14972, #14974, #15040, #15088, #15184, #15185, #15187 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14624 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14629, #14695, #14777, #15255 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14634, #14784, #15324 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14638, #14666, #14764, #14851, #14995, #15291 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14640, #14642, #14670, #14997, #14998, #15292 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14651 `K <- (Al<=0.7, Ca<=3, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14652, #14869, #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657, #14658, #14662 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15206 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #14667, #15248 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15004 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15334 `K <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #14688, #15006 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14689, #14828, #15014, #15020, #15120, #15121, #15170, #15171 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14700, #14746, #14781, #14959, #14962, #15192, #15314 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14705 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=0.2, Si<=1.5) [RHS<=0.6]` | #14706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14949 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.5) [RHS<=0.6]` | #14720, #14940, #14941, #15089 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14734 `K <- (Al<=0.8, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.6]` | #15352, #15356 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14744, #14750 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14747, #14778, #14964, #14975, #15157, #15194, #15214, #15218, #15312 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14748, #14752, #14753, #14963, #14967, #15195, #15196, #15197, #15315, #15319 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14754, #15198, #15318 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15278 `K <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14759 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14761, #14762, #14763, #14765, #15227, #15247, #15275, #15293, #15294 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14809, #15308, #15309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14831 `K <- (Ba<=1, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15139 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #14834 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14874 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #15176 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #14842, #15366 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15031, #15125, #15172 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14871 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14844, #14854, #15174 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #14877, #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14936, #14938, #14953, #15037 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14923 `K <- (Al<=0.3, Ba<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14927, #14928, #14930, #15094 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15104 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #15057, #15260 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15072 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15202 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15261 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15414, #15415, #15441, #15443, #15453, #15488, #15489, #15497, #15499, #15520, #15537, #15538, #15621, #15647, #15648 | condizione ridondante × 15 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15506, #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15391 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #15637, #15658 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15393, #15435, #15503, #15526, #15530, #15595 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15394, #15429, #15522, #15599, #15654 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15396, #15420, #15428, #15531, #15618 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15539 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15619, #15630 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15398, #15533, #15603 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15476, #15477, #15480, #15515, #15540, #15549, #15587, #15607, #15609, #15617, #15623, #15636, #15651 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15490 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #15403, #15578 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15416 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15448, #15462, #15465, #15570 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15433, #15495, #15611, #15615, #15624 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15625 `K <- (Ba<=0, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15434, #15612 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15528, #15600, #15656 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15455 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #15491, #15510, #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15581 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0) [RHS<=0.5]` | #15467 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15556, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15653 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15591, #15629 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15622 `K <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15721, #15797, #15803, #15872, #15875 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15675, #15685, #15722, #15723, #15819, #15824 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15735, #15873 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #16022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15894, #15895, #15929 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15898 `K <- (Al<=0.7, ID<=10, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #15932, #16008 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15899, #15917, #15928, #16009, #16016, #16026, #16032 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15900 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15918, #15958, #16007, #16020, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #15907 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #15916 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15911 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #15927, #16025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15991 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #15975, #15976, #15977 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16098, #16113, #16122, #16123 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #16051 `K <- (Al<=0.3, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #16060, #16252 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16052 `K <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16238, #16245, #16259, #16265, #16272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16058 `K <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #16096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16236 `K <- (Ba<=1, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #16119 | condizione ridondante × 1 |
| RHS=Ca, soglia 11 | #16483 `Ca <- (Ba<=15) [RHS<=11]` | #16479, #16481, #16482, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16485 `Ca <- (Mg<=1.5) [RHS<=10]` | #16489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16505 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16496, #16499, #16503, #16507 | condizione ridondante × 6 |
| RHS=Ca, soglia 9 | #16501 `Ca <- (Ba<=0, Si<=1.5) [RHS<=9]` | #16497, #16498 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16524 `Ca <- (K<=1.5, Si<=1.5, Type<=4) [RHS<=8]` | #16510, #16519 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512, #16513, #16528, #16536 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16514, #16516, #16521, #16527 | condizione ridondante × 4 |
| RHS=Ca, soglia 8 | #16530 `Ca <- (Na<=1.5, Type<=2) [RHS<=8]` | #16515, #16520, #16531, #16532 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16585, #16610, #16627 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16544 `Ca <- (Al<=1.5, Mg<=1.5, Na<=1.5) [RHS<=7]` | #16584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16579, #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16548, #16561, #16586, #16601, #16602, #16608, #16614, #16628 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16577 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16574 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16554, #16557, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16603, #16612 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16558, #16559 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16619 `Ca <- (Al<=0.2, ID<=15, K<=0.4) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16563 `Ca <- (ID<=6, Na<=1.1) [RHS<=7]` | #16598 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16564 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #16596 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565, #16609 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16591 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576, #16593, #16594, #16597 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16581 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #16580, #16626 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16617 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683, #16756 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16674, #16754, #16808 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16760 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16638 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #16643, #16670, #16702 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16684 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16640, #16767, #16800 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642, #16718 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16648 `Ca <- (Mg<=1.5, Si<=0.2, Type<=4) [RHS<=6]` | #16645, #16678, #16716, #16720, #16812 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16677, #16693, #16709, #16710, #16711, #16712, #16729, #16730, #16731, #16786 | condizione ridondante × 10 |
| RHS=Ca, soglia 6 | #16694 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=6]` | #16651, #16653, #16654, #16722, #16734, #16762, #16764, #16780, #16788 | condizione ridondante × 9 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16655, #16680, #16698, #16758 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16656, #16658, #16659, #16664, #16723, #16777 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16657 `Ca <- (Al<=0.7, K<=1.3, Na<=1.2, Si<=1.5) [RHS<=6]` | #16661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16719, #16763 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16776 `Ca <- (K<=1.2, Na<=0.6, Si<=1) [RHS<=6]` | #16662, #16761, #16770 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16663, #16667, #16775 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749, #16794 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16675, #16735, #16740, #16781 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16790 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16695, #16721, #16726, #16732, #16744, #16782 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16725, #16783 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16785 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #16701, #16791 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16739, #16741 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16746 `Ca <- (Al<=0.7, Na<=0.6, Si<=1.5, Type<=1) [RHS<=6]` | #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16750 `Ca <- (Al<=0.6, Na<=1.5, Si<=1.5, Type<=1) [RHS<=6]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753, #16811 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16766 `Ca <- (Al<=0.2, Ba<=2, K<=0.8, Si<=1.1) [RHS<=6]` | #16793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16769, #16798, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16787 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #16796 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113, #17115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16819 `Ca <- (Al<=0.1, ID<=10, Na<=1.5) [RHS<=5]` | #17091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16821, #16990, #17054 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #16831, #17041 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16825, #16863, #17045, #17147 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16827, #16866, #16893, #16918, #16922, #16933, #17003, #17004, #17006, #17007, #17020, #17046, #17065, #17081, #17085, #17174 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #17148 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16992 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #16829, #16830, #16853, #16917, #16932, #16943, #17019, #17076, #17079, #17137 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16871, #16872, #16884, #16910, #17001, #17013, #17014, #17015, #17016, #17056, #17075, #17093, #17094, #17098, #17144, #17198, #17199 | condizione ridondante × 18 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16838 `Ca <- (Al<=0.7, Ba<=2, Mg<=1.2, Type<=3) [RHS<=5]` | #16911, #16954, #16955, #17146, #17175, #17197 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16905, #17160, #17165, #17168 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16870, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #16844, #16921, #16923, #16993, #17031, #17033, #17154 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997, #17125 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16851 `Ca <- (Al<=0.8, Ba<=0, ID<=12, Na<=0.4, Si<=1.2) [RHS<=5]` | #16852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16875, #16877, #16974, #16975, #16976, #16977, #16981, #17128, #17131, #17132 | condizione ridondante × 12 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #16985, #17127, #17189, #17193 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16865 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #16858 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862, #16916, #16972 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #17155 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=5]` | #16869, #16925, #16935, #17109 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17100, #17129, #17172 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16907 `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | #16883, #16908, #16926, #16999, #17000, #17002, #17017, #17105, #17107, #17163, #17169, #17176 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16970 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16969 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #16971, #17049, #17052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17083, #17171, #17173 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #17156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17123 `Ca <- (K<=1.1, Mg<=0.9, Type<=0) [RHS<=5]` | #16900, #16902, #17121, #17122 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16901 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #17092, #17143 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16903 `Ca <- (Al<=0.1, Mg<=1.5, Type<=4) [RHS<=5]` | #16947, #16998, #17152 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #16913, #17044, #17134 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16914 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #17026, #17135 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17136 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16920 `Ca <- (Al<=0.5, Na<=0.9, Si<=0.3, Type<=1) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16994, #17078 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17038 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16936, #17080 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #17030 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16940 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #16938, #16941, #17035, #17036, #17037, #17039, #17120, #17149 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #16944, #16945 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16946 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16980 `Ca <- (Al<=0.3, ID<=14, Na<=0.6, Si<=1.5) [RHS<=5]` | #16978 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #16979 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17086 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #16988, #17191 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17117 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17108, #17158 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17439 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17205 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17223 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17442, #17499 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17245, #17285, #17334, #17363, #17370, #17393, #17410, #17412, #17413, #17429, #17435, #17519, #17533, #17538, #17541, #17542, #17610, #17665 | condizione ridondante × 19 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17365, #17431, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17612 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17238, #17332, #17356, #17368, #17369, #17475, #17478, #17486, #17557, #17560, #17609, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17548 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17226, #17237 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17227 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.4, Si<=0.5) [RHS<=4]` | #17228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17520 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #17230, #17259, #17317, #17394, #17626 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17397, #17398, #17399, #17400 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17408, #17502 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17243, #17297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17625 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17252, #17258, #17278, #17342, #17445, #17461, #17464, #17467, #17468, #17510, #17531, #17543, #17544, #17555, #17601 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17249, #17250, #17276, #17280, #17283, #17337, #17358, #17362, #17450, #17459, #17463, #17501, #17529, #17532, #17564, #17654, #17668, #17671 | condizione ridondante × 12; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253, #17416 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17562 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17255, #17653 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17256, #17279, #17420, #17472, #17473 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17257, #17327, #17357, #17424, #17527, #17652 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17260, #17396 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17262, #17263, #17265, #17266, #17267, #17268 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17590 `Ca <- (ID<=15, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=4]` | #17269, #17270, #17272 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17565 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17457, #17558, #17617, #17619, #17621, #17649, #17667 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17274, #17277, #17321, #17322, #17324, #17326, #17335, #17338, #17360, #17443, #17444, #17447, #17451, #17469, #17530, #17556, #17561, #17563, #17637, #17666, #17669, #17672 | condizione ridondante × 15; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17485 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17491 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305, #17306 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17498, #17500 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17570 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17310 `Ca <- (Al<=1.3, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=4]` | #17453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17320 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #17318, #17419, #17427, #17602, #17620 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17330 `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17325, #17446, #17611, #17615, #17636 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17341, #17361, #17382, #17384, #17462, #17553, #17605, #17641, #17642, #17646, #17655, #17670 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17371, #17480 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17373, #17386, #17483 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17379, #17385, #17546 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17603 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.6, Type<=4) [RHS<=4]` | #17387, #17388, #17389, #17644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17401 `Ca <- (Al<=0.6, ID<=12, Na<=1.5, Si<=0.3, Type<=0) [RHS<=4]` | #17402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17406 `Ca <- (Al<=0.1, ID<=15, Na<=0.4, Si<=1.1) [RHS<=4]` | #17504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17540 `Ca <- (Al<=0, ID<=14, Si<=1.1) [RHS<=4]` | #17409, #17628 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17664 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #17411, #17663 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17415 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.5, Si<=0.2) [RHS<=4]` | #17414, #17418, #17622, #17623, #17639 | sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17425 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #17428, #17474 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17448, #17449, #17460, #17528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17569, #17588 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17470 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17512 `Ca <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=4]` | #17534, #17591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17659 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17545 `Ca <- (K<=0.9, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=4]` | #17598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17579, #17580, #17581 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17577 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #17607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17584, #17585 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17592 `Ca <- (Al<=0.1, Ba<=0, Na<=1.5, Si<=0.1) [RHS<=4]` | #17596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #18397, #18579, #18723, #18969 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #17680, #17758, #18000, #18398, #18401, #18634, #18639, #18724, #19011, #19014 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19009 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1) [RHS<=3]` | #17682 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17965, #18755 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17685, #17686, #17769, #17770, #17771, #17773, #17774, #17775, #17776, #17777, #17980, #17981, #17984, #17988, #17989, #18286, #18292, #18293, #18298, #18299, #18300, #18301, #18302, #18303, #18304, #18473, #18506, #18507, #18508, #18509, #18510, #18511, #18713, #18717, #18759 | condizione ridondante × 35; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17687, #17963, #18480, #18490, #18753 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18339, #18773 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17689 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #17696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17781, #18213, #18241, #18316, #18329, #18336, #18938, #18939, #18942, #18948, #19042, #19116 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #17692 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17693, #18514 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18866 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #17694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17697, #17703, #17721, #18216, #18276, #18344, #18780 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17698, #17955, #18271, #18272, #18337, #18550, #18674, #18739, #18740, #18750, #18775, #18777, #18778, #18944, #18945, #18950, #18994, #19053, #19054, #19082 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #17699, #18210, #18349, #18793 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17701, #18209, #18790 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17705 `Ca <- (Ba<=1, ID<=5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18297, #18306, #18581, #18929, #18930 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #18307, #18308, #18309, #18585, #18588, #18590, #18591, #18592, #18764 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #18726, #19012 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17709 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #17716, #17857, #17858, #17859, #17892, #17913, #17914, #17917, #17998, #18003, #18008, #18138, #18150, #18166, #18180, #18218, #18222, #18225, #18249, #18252, #18255, #18260, #18418, #18465, #18482, #18483, #18593, #18595, #18613, #18721, #18722, #18757, #18808, #18835, #18872, #18886, #18971, #18973, #18978, #18982, #18985, #18993, #18998, #19007, #19022, #19030, #19031, #19074, #19089, #19090, #19091, #19107 | condizione ridondante × 52 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18863 `Ca <- (Al<=1.2, ID<=13, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #17712, #17713, #18861 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18761 `Ca <- (Ba<=1, ID<=2, K<=1.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17714 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #18607, #18997 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #18077, #18107, #18173, #18184, #18980, #18983, #18989, #18990, #18991 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #17720, #17723, #17779, #18228, #18356, #18573, #18659 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #18727 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #17728, #18729 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17729, #17732 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17730 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18669 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #17731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18311, #18728 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18668 `Ca <- (Al<=1, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #17737 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18671 `Ca <- (Al<=0.4, Ba<=0, ID<=3, Si<=0.5) [RHS<=3]` | #17738 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18665 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.7) [RHS<=3]` | #17740, #17846, #18001, #18377, #18378, #19019 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17742, #17743 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #18849 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18371, #18372, #18385, #18386, #18387, #18388, #18389 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364, #18382 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17753, #17850, #17851, #17853, #18383, #18384 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18488, #18889 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #19113 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18243 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Si<=1.5) [RHS<=3]` | #17760, #17899, #17901, #18572, #18576 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877, #18080, #19000 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17762 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #17878, #17897 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17763, #17768, #17880, #17908, #17909 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358, #18631, #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17893 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17866, #17898, #17900 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17772, #18291, #18703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18238, #18239 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18244 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #17782, #17783, #17787, #17788, #18012, #18028, #18029, #18078, #18242, #18258, #18515, #18521, #18687, #18977, #19122, #19123 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18404 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17785, #18519, #19035 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #19102 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17793, #17794, #18188, #18676, #18787, #18932, #18956, #18976, #19114 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17958, #18046, #18112, #18118, #18168, #18182, #18433, #18435, #18460, #18689, #18829, #18917, #18921, #18926, #19132 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18803 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #17796, #17797, #17798, #17804, #17806, #17919, #17923, #17937, #17938, #17939, #17956, #18030, #18032, #18040, #18044, #18048, #18053, #18054, #18055, #18063, #18064, #18083, #18084, #18085, #18087, #18091, #18092, #18098, #18109, #18126, #18153, #18183, #18187, #18429, #18430, #18431, #18436, #18437, #18804, #18805, #18810, #18812, #18828, #18840, #18893, #18894, #18895, #18911, #18912, #18928 | condizione ridondante × 44; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17821, #17929, #17935, #17936, #18031, #18052, #18113, #18114, #18130, #18798, #18819 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17802, #17823, #18062 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18192 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #17803, #18194, #18900, #18961 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #19040 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17807, #17825, #17829, #17833, #18134, #18143, #18147, #18151, #18170, #18171, #18172, #18181, #18441, #18458, #18624, #18682, #19121 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #17957, #18405, #18406, #18417, #18555, #18567, #18831 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17809, #17822, #18057, #18124, #18920 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17810, #17940, #18073 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17924, #17930, #17945, #17946, #17947, #18086, #18093, #18527, #18541, #18543, #18551, #18552, #18554, #18919 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18833 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.1) [RHS<=3]` | #17813, #17815, #17816, #18137, #18139, #18146, #18178, #18179, #18250, #18253, #18834, #18836, #19001 | condizione ridondante × 6; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18174, #18248, #18440, #18463, #18464, #18830 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18599, #18648 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18439, #18556, #18820, #18915, #18924 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18412 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #17824, #17952, #18549, #18557, #18566 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #18335, #18779, #19041 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #17827, #17828, #18039, #18043, #18102, #18350, #18827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18424, #18425, #18432 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18142 `Ca <- (K<=0.6, Mg<=1.5, Na<=1, Si<=1.3, Type<=1) [RHS<=3]` | #17831, #17832, #18103, #18104, #18127, #18135, #18136, #18185, #18907 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17834, #18026, #18045, #18049, #18089, #18090, #18108, #18621, #18623, #18625, #18627, #18683, #18910 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #19021 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19026 `Ca <- (Al<=0.5, ID<=9, K<=1.5, Si<=0.3) [RHS<=3]` | #17838, #18005, #18368, #19028 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #17839, #18369 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #17840, #18285, #18365 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17842, #17844 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17860 `Ca <- (Al<=0.5, ID<=12, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17843, #18701 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18156, #18158, #18160, #18281, #18635, #18876 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19005 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.5) [RHS<=3]` | #17847, #17966, #17985, #18381, #18396, #19002, #19015 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17849, #18004, #18373 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #17852, #17854, #17855, #17856, #18155, #18284, #18881 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18236 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17862, #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889, #18654 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18235 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868, #18227 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18608 `Ca <- (K<=0.1, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18359 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17874 `Ca <- (Al<=0.4, K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17879 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17882 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17884, #18580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #18655 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17888, #18606 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18610 `Ca <- (K<=0.3, Na<=1.4, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18230, #18609, #18615 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895, #19018 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #18229, #18257, #18981, #19081 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18821 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #17920, #17921, #18036, #18037, #18066, #18072, #18123, #18132, #18736, #18789 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18279 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17925, #17951, #18058, #18116, #18140, #18444, #18846 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18059, #18125, #18815, #19130 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17928 `Ca <- (Ba<=1, K<=1.5, Mg<=0, Na<=1.4, Si<=0.9) [RHS<=3]` | #18524, #18525, #18526, #18536, #18539, #18540, #18548, #18918 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17932, #17942, #17943, #18410, #18546, #18547, #18559, #18560 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #17934 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19131 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=3]` | #17941, #18047, #18074, #18128, #18553, #19128 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #17944 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=3]` | #18690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17948, #17949, #18060, #18117, #18141, #18434, #18445, #18446, #18923, #18927 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #17953, #18076, #18111, #18528, #18530, #18531, #18542, #18731, #18843 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19032 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=3]` | #17959 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18854, #18885 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #18379 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18697, #18698, #18714, #18869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18468 `Ca <- (ID<=6, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=3]` | #17969, #18498 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17973, #18470, #18471 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18878 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #17972, #17976, #18638, #18874 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17975 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=1.3) [RHS<=3]` | #18696, #18700, #18708, #18711, #18712, #18718 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17983, #18709 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18288, #18289, #18500, #18710 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18493 `Ca <- (ID<=13, K<=0.6, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17986, #17990, #17992, #18492, #18495, #18496, #18503, #18504, #18512, #18705, #18706, #18707, #18715, #18716 | sbilanciata × 9; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18491, #18502, #18702, #18704 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18760 `Ca <- (Ba<=1, ID<=13, K<=0.9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17994, #18762, #18763, #18957 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17995, #18859, #18860, #18862, #18864, #18865, #19104, #19112 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18376, #18390, #19006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #18380 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #18374, #18643, #19025 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #18009, #18269, #18353, #18415, #18456, #18730, #18943, #18996, #19086 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18949 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #18011, #18033, #18088, #18203, #18318, #18320, #18535, #18537, #18908, #18936, #18946, #18947, #18964, #18966, #19047, #19050, #19094 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18013, #18014, #18024, #18191, #18199, #18204, #18206, #18322, #18331, #18354, #18765, #18771, #18772, #18774, #18799, #18800, #18906, #18958, #18963, #18965, #18967, #18968, #19045, #19048, #19051, #19062 | condizione ridondante × 23; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18842 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18809, #18841, #19119, #19127 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18071 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=1) [RHS<=3]` | #18018, #18094, #18095, #18097, #18101, #18896, #18898, #18899 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18333 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18019, #18021, #18041, #18096, #18767, #18897, #18901, #18903, #18962 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18027 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18022, #18035, #18902, #18913, #19120, #19134 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18023, #18196, #18200, #18315, #18321, #18325, #18328, #18768, #18905, #19043, #19046 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042, #18545, #18680, #19129 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18733 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=3]` | #18038, #18129, #18175, #18343, #18747, #18822, #19126 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18068, #18529, #18532, #18533, #18801, #19066 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18565 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18075, #18620, #18685, #19115 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18845 `Ca <- (K<=1.2, Mg<=1, Na<=0.1, Si<=1.4) [RHS<=3]` | #18079, #18120, #18121, #18122, #18558, #18992 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18952 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #18081, #18752, #18951, #18995 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18162, #18164 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #18161, #18163 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18176, #18351, #18352, #18743, #19055, #19056, #19125 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18189 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18207 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=1, Type<=3) [RHS<=3]` | #18190, #18205, #18626, #18694, #19064 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18211, #18212, #18784, #18794, #18795, #18796 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18195, #18197, #18198, #18214, #18791 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18792 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18201, #18770, #18904 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18215, #18326, #18797, #19044, #19065 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #18217, #18651, #18959 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18226 `Ca <- (Al<=0.2, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #19076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18240, #18254, #18807 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #19124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #18568 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18270 `Ca <- (Ba<=2, K<=1.5, Mg<=0.5, Na<=0) [RHS<=3]` | #18602, #18738, #18776, #19052 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18277, #18278, #19058 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18275 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18462, #18652, #18691, #18960, #19057 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #19068 `Ca <- (Al<=0.9, ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=3]` | #18280, #18282 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18505 `Ca <- (ID<=9, K<=1.5, Mg<=1, Na<=0.4) [RHS<=3]` | #18294 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18305, #18584 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19101 `Ca <- (Ba<=0, ID<=12, Na<=0.8, Si<=0.2) [RHS<=3]` | #18313 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18332 `Ca <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18340, #18341, #18342, #18345, #18745, #18748, #18781, #18782, #18783, #19059, #19060, #19061 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18935, #19087, #19088 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18393 `Ca <- (Al<=0.1, ID<=12, Na<=1.5, Si<=0.2) [RHS<=3]` | #18366 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #18637, #19013 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #18457, #18459, #18678, #18684, #18693, #19038 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18494, #18855, #18887 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18645, #18646, #18888 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18891 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18647 `Ca <- (Al<=0.9, ID<=14, K<=0, Na<=1.1) [RHS<=3]` | #18497, #18628, #18641, #18642, #18870, #18883 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520, #18523 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18516 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #19078, #19093 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18517 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #18677 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19077 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1, Si<=0.5) [RHS<=3]` | #18538, #18916 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18587 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18586, #18649, #18650 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18617 `Ca <- (K<=0.1, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #18618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18686 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.5, Si<=1, Type<=2) [RHS<=3]` | #18622, #19063 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #18632, #19069, #19070 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18847 `Ca <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18636, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18914 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19080 `Ca <- (Al<=0, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18688 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18692, #18766, #18984 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19118 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=3]` | #18922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18955 `Ca <- (Al<=0.7, Mg<=0.3, Na<=1.3, Type<=0) [RHS<=3]` | #18953, #18954 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19746 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19654, #19747, #20168, #20483, #20931, #21268, #21398 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20480 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19145, #19275, #19339, #19415, #19589, #19658, #20835, #20854, #21401 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21411 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.7) [RHS<=2]` | #19148, #19429, #20477, #20941, #21541 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19151, #19439 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #20989 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19920, #19967, #20527, #20996, #21311 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19162, #19235 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19180, #19717, #19725, #19727, #19730, #19732, #19734, #19735, #21021, #21374, #21386, #21388, #21521 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19165, #19167, #19168, #19170, #19664, #19670, #19678, #19681, #19685, #21025 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19680, #19690, #21003, #21013, #21020, #21162 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19171, #21011 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19172 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #19638, #21167 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19644, #19663, #21040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #19176, #21381 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20471 `Ca <- (Ba<=1, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #19177, #20472 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #21370 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19179, #19632, #19635, #21014, #21015, #21016 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #20523, #20528, #20880, #21430 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19183 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #20570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #20330, #20671, #21348, #21444 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524, #20560 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #21131 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19187 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.3) [RHS<=2]` | #19355, #20345, #20715, #20766, #21316, #21325 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #19493, #19514, #19545, #19790, #19846, #20294, #20342, #20415, #20508, #20561, #20590, #20928, #21322, #21493 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19189, #19348, #19351, #19352, #20708, #20723, #20724 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19465, #19492, #19515, #19996, #20341, #20351, #20352, #20571, #20582, #20927, #21098, #21133, #21144, #21327 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19262, #20112 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #19359, #20981 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19361 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #19198, #19199, #19229, #19230, #19231, #19265, #19270, #19334, #19341, #19343, #19353, #19468, #19485, #19504, #19567, #19571, #19572, #19573, #19576, #19579, #19584, #19590, #19745, #19749, #19750, #19751, #19764, #19767, #19768, #19774, #19775, #19776, #19789, #19807, #19817, #19876, #19877, #19878, #19883, #19884, #19915, #19918, #19928, #19929, #19930, #19931, #19939, #19940, #19994, #20115, #20117, #20128, #20158, #20182, #20227, #20288, #20289, #20353, #20354, #20355, #20358, #20361, #20362, #20364, #20367, #20368, #20375, #20376, #20379, #20392, #20397, #20398, #20399, #20401, #20403, #20481, #20489, #20491, #20493, #20540, #20541, #20545, #20546, #20556, #20557, #20598, #20599, #20600, #20601, #20603, #20604, #20605, #20653, #20654, #20655, #20669, #20773, #20831, #20840, #20841, #20843, #20861, #20865, #20875, #20876, #20903, #20907, #20914, #20915, #20930, #20938, #20962, #20969, #20971, #20972, #20973, #20980, #20984, #21046, #21051, #21053, #21145, #21147, #21149, #21151, #21152, #21158, #21159, #21258, #21270, #21271, #21331, #21361, #21367, #21382, #21383, #21458, #21474, #21488, #21489, #21491, #21492, #21498, #21506, #21516, #21525, #21531, #21552, #21553, #21554 | condizione ridondante × 142; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #21420 `Ca <- (Ba<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #19200, #20450, #21561 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #21423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19215 `Ca <- (ID<=12, K<=1.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19207, #19216, #19217, #19290, #19317, #20780, #21165 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19208, #20174 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19209, #19659, #19660, #19675, #20121, #20123, #20188, #20987, #20990 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19214 `Ca <- (ID<=15, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #19221 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19284, #19617, #19623, #19655, #19740, #19741, #19742, #20422, #20633, #20879, #20933, #20993, #21391, #21413, #21418, #21558, #21560 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #20640, #20650, #20652, #21006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19219, #19226, #19227, #19305, #21160 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19222 `Ca <- (ID<=10, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #19220, #19228, #19300, #19301, #19303 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19223, #19225, #19399, #19400, #19413, #19440, #19692, #19724, #20139, #20141, #20176, #20179, #20319, #20849, #21004, #21035, #21036, #21116, #21129 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19224 `Ca <- (ID<=11, K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #19409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19258, #19259, #19260, #20454, #20456, #20457, #20785, #21306 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19233, #19276, #19277 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234, #20544 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19244 `Ca <- (Al<=0.5, Ba<=0, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19237, #19241, #19242, #19245, #19246, #19247 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20449 `Ca <- (Ba<=1, ID<=15, Mg<=0, Na<=1.5, Si<=1.4) [RHS<=2]` | #19238, #19453, #20783, #20916, #21072, #21284 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20798 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19239, #19240, #19243, #19256, #20796 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #20453 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20810 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #19249 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20469 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=2]` | #19251, #20459, #20797, #20812, #20813, #20818, #21092, #21095 | sbilanciata × 6; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20463 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #19257, #20458, #20460, #20465, #21295 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19406 `Ca <- (Al<=0.2, ID<=9, K<=1.5, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20443 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19273, #19274, #19657, #20007, #20855 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19280 `Ca <- (Ba<=1, ID<=2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20820, #21512 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19914 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #19281, #20114, #20779 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20821, #20905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19285 `Ca <- (ID<=2, K<=1.2, Mg<=1.5, Na<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #19286, #20180 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19294 `Ca <- (ID<=13, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19287, #19288, #19289, #19291, #19292, #19293, #19296, #19297, #19298, #19299, #19302, #19307, #19308, #19309, #19310 | sbilanciata × 15 |
| RHS=Ca, soglia 2 | #21164 `Ca <- (Al<=0.5, ID<=14, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=2]` | #19295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20649 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #19304, #20429, #20648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20424 `Ca <- (ID<=10, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19306, #19694, #19695, #20628, #20629 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #19311, #19312, #19313, #19315, #19316, #19318, #19319, #19320, #19639, #21029, #21032, #21163, #21168, #21170 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19323, #19418, #19442, #19443, #19586, #19622, #19731, #20442, #20884, #21005, #21464, #21473 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #21117, #21312, #21324, #21365, #21496, #21497 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19326 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19597, #20832, #20837 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19327 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #21272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19328, #19473, #19544, #19879, #19910, #19993, #20335, #20616, #20617, #20751, #20929, #21071, #21323, #21490, #21499 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19333, #19707, #19765, #20635 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19335 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #19656, #20934, #21415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19726, #19728, #20239, #20852, #21173, #21329, #21524 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19337, #19729, #19829, #21557 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19338, #19934, #20731, #20967 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19384, #19769, #19823, #20009, #20077, #20089, #20200, #20286, #20857, #21189 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20381 `Ca <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=2]` | #19342, #19356, #19870, #19936, #20320, #20386, #20387, #20836, #21537 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19383, #19387, #19822, #20079, #20225, #20235, #20290, #20730, #20733, #20734, #20745, #20860, #20966, #20982, #21187, #21536 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19349, #19354, #19357, #19796, #19834, #19858, #20978, #21358, #21538, #21556 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20389 `Ca <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19346, #19350, #19835, #19836, #19862, #19906, #19924, #19991, #19992, #21555 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #19851, #19852, #19853, #19904, #19966, #20100, #20306, #20866, #20871, #20872, #20873, #20963, #21186, #21243, #21244, #21257 | condizione ridondante × 10; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20095 `Ca <- (Al<=0.4, Ba<=1, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.5) [RHS<=2]` | #19362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20067 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19363, #19373, #19381, #20026 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19364, #19394, #19813, #20271, #20272, #20274, #20275 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21195 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7, Type<=2) [RHS<=2]` | #19365, #19366, #19367, #21182, #21196 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19854 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19368, #19369, #19370, #20099, #20207, #20208 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #19371, #19389, #19497, #19498, #19518, #19546, #20020, #20021, #20034, #20035, #20092, #20105, #20106, #20107, #20585, #20596 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20210 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.5, Na<=0.6, Si<=1.1, Type<=1) [RHS<=2]` | #19372 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19374, #19375, #19507, #19509, #20044, #20059, #20060, #20713, #20738, #21180, #21231 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19378, #19519, #19537, #19538, #19556, #19559, #19561, #20084, #20109, #20587, #20588, #20592, #21335 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19820 `Ca <- (Al<=1.1, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.2) [RHS<=2]` | #19380, #19819, #19821, #19863, #20204, #20222, #20223, #20226 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19382, #19385, #20219, #20224 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20372, #20680, #20682, #20699, #20729, #21191, #21221, #21528 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19388, #19488, #19491, #19513, #19557, #20091, #20094, #20591, #20595, #20673, #20677, #20687, #20704, #20743, #20756, #21233, #21241 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #20589 `Ca <- (Ba<=1, K<=0.9, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19390, #20574, #20594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #19391, #20075, #20090, #20260, #20702 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20711 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #19393 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19840, #19841, #19843, #19849, #19850, #20015, #20206, #20295, #20296, #20297, #20298, #20312 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19397 `Ca <- (Al<=0.8, ID<=8, K<=1.5, Na<=0.4, Si<=0.2) [RHS<=2]` | #20529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19401, #19448, #20850, #21408 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19402, #19433 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19404 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19407, #19408, #20498, #20532, #21267 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19412 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #19410, #19424 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19411 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19414 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19416, #19432, #19437 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21052 `Ca <- (Al<=0, ID<=9, Si<=0.1) [RHS<=2]` | #19420, #19907, #20382, #20826, #20833, #20877, #20883, #20887, #20896, #21387, #21399 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19423, #19599, #19601 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19428, #19715, #21260 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #21409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20940 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20638 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #19651, #19673, #20177, #21265 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19445, #20178 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19941 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #20120 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21427 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19921 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #20130 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19454 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21225, #21226, #21227, #21242, #21253 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19455 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #19512, #20184, #20581 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19457 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.7, Si<=1.3, Type<=2) [RHS<=2]` | #19462, #20334, #20575, #20701, #20727, #20763, #20920, #21201, #21202, #21222, #21339, #21340, #21345 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19469, #19499, #19500, #19506, #19521, #19522, #19524, #20019, #20022, #20023, #20045, #20103, #20104, #20583, #20709, #21203 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19459 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #21204 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19476 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=2]` | #19461, #19477, #19479, #21251, #21252, #21254 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19516, #19533, #19551, #20578, #20579, #20755 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20322 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #21354, #21425 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19475 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.4, Type<=0) [RHS<=2]` | #19478, #19957, #20250 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19480, #19510, #19554, #19562, #19890, #20259, #20563, #20726, #20919, #21114, #21236, #21450 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19481 `Ca <- (Ba<=0, Mg<=0.1, Na<=1, Si<=1.4, Type<=1) [RHS<=2]` | #20336, #20337, #20593, #20922, #21342 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #20040, #20737, #20739 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19483 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #20328, #21228 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19486, #19979, #20160 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19563 `Ca <- (Ba<=0, K<=1, Mg<=0.6, Na<=0.3, Si<=1.1) [RHS<=2]` | #19490, #19527, #19528, #19529, #19530, #19553, #20056, #20057, #20720, #20722, #20749 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19881 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.2, Si<=1.4) [RHS<=2]` | #19495, #19837, #19900, #21237, #21238 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19502 `Ca <- (Ba<=1, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20408 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #20516, #21434, #21435 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19555, #20580 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #19517, #19536, #20921, #21341, #21436, #21440, #21451 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20703 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19523, #20668, #20753 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19525, #19526, #19543, #19548, #20078, #20085, #20086, #20087, #20706, #20707, #20741, #20742, #20744, #20757, #21223, #21234, #21235 | sbilanciata × 10; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19558, #20700, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018, #20032 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19896, #19901, #20093, #20270, #20304 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19552, #19560, #20576 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20830 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19588 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #19593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20502 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19592 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19606 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.4, Type<=0) [RHS<=2]` | #19603, #19604, #19605, #19607, #19608, #19609, #19610, #19612, #19613, #20390 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19611, #21301 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20448 `Ca <- (Ba<=1, ID<=1, Mg<=1.5, Na<=1.4, Si<=1.4) [RHS<=2]` | #19614, #20547, #20814, #20912, #21073, #21422, #21562 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20845 `Ca <- (K<=0, Na<=0.1, Si<=1, Type<=0) [RHS<=2]` | #19616, #20878 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19752, #19997, #19999, #20186, #20659, #20988, #21097, #21310 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #20994, #21007, #21074, #21081 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19665, #20985, #20997, #20998, #20999, #21017, #21462 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21171 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19631 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.4) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19721, #19722, #21039, #21385 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #21031, #21161, #21169 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21038, #21172 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19650 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19743, #20494, #20495, #20939, #21390, #21397 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19652 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19653 `Ca <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20991 `Ca <- (Al<=1, ID<=15, K<=1.3, Mg<=0.7, Na<=0.1) [RHS<=2]` | #19661 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19662, #19762, #20678 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19666, #19667, #20436, #20437, #20438, #20781, #21000, #21008 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668, #19683, #19684, #19686, #19687, #19689, #19691, #19693, #19697, #19698 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #21520 `Ca <- (Al<=0.7, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19669, #19672, #19674, #19708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435, #21262 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20995 `Ca <- (Al<=0.7, ID<=15, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #19676, #19677, #19679, #19682, #19696, #19699, #19700, #19701, #19702, #19703 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19688, #20418, #20420, #20421, #20426, #20427, #20430, #20431, #20433, #21027, #21030, #21034 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19704, #20165, #20425 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19705, #19709, #19710, #20423 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #19706, #20894, #20898, #21282, #21377, #21414, #21563 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711, #21379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713, #21022, #21037 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19714 `Ca <- (Al<=0.8, ID<=9, K<=1.5, Mg<=1.5, Si<=0.1) [RHS<=2]` | #21519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19720, #19723, #21094, #21303, #21308 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19736 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #20004, #20853, #21077, #21330 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19753 `Ca <- (Al<=0.6, K<=1.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=2]` | #19755, #20660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001, #21214 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21478 `Ca <- (Al<=0, Mg<=1.3, Na<=0.6, Si<=1.2) [RHS<=2]` | #19756, #21111 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19757, #20695 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20000, #20002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19760, #21135 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20517 `Ca <- (Al<=1.1, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19763, #20503 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19828 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #19766, #19865, #19866, #20302, #21530, #21540 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19770 `Ca <- (Al<=1.1, K<=0.8, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #19803, #20221, #20236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19772, #19788, #19857, #19892, #20220, #20228, #20229, #20231, #20232, #20233, #20234, #21188, #21192, #21216, #21529 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19882 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19777 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=2]` | #19783, #19861, #19873, #20010, #20201, #20202, #20283, #20291 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19874 `Ca <- (Al<=0.6, K<=1, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19778, #20011, #20066, #21193, #21205 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19781, #19824, #19867 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19785 `Ca <- (Al<=0.3, K<=0.4, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20213, #21532, #21550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #20683, #21207, #21359 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19797 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791, #19793, #19875, #20299, #20691 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971, #20029, #20076, #21211, #21250 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20215, #20690, #21212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19808 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19798, #20656, #20658, #20692, #20758 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19800, #19805, #20230, #20694, #20697, #21220 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19801, #21190 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19893 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19802, #20657, #20696, #20698 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20218 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19810, #19838, #20216, #20303, #21208 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #19891, #20510, #21102, #21103, #21106, #21119, #21125 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #20039, #20198, #20258 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20047, #20197, #20273 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19885, #20209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #19818, #19895 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20031, #20863, #20975, #21527 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19832 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.6, Si<=0.6) [RHS<=2]` | #20196 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19964 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.5, Type<=3) [RHS<=2]` | #19833, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19839 `Ca <- (Al<=0.4, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.5) [RHS<=2]` | #20718, #21248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19848 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #20058, #20721, #21246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19856 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #19859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20073, #20268 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074, #20269, #21232 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19981 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.5, Type<=4) [RHS<=2]` | #19880, #19905, #19978, #19982 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19886, #19983, #21477 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19889 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.1, Na<=0.6, Si<=1.5) [RHS<=2]` | #20098, #20108 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19894 `Ca <- (Al<=0.9, K<=1, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=2]` | #20195 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19897, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20305 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19903 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=2]` | #19927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21484 `Ca <- (Al<=0.1, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=2]` | #19912, #19968, #19969, #19970, #20321 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19922 `Ca <- (Al<=0.5, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19926, #20133, #20282 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #19935, #19955, #20054, #20760 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19942, #19943, #19944, #19976, #20325, #21357, #21546 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #19946, #19948, #19950, #19952, #20161, #20248, #20249, #20252, #20278, #20279, #21064, #21124, #21128, #21130 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19953, #19959, #20246, #20251, #21185 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #20153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19954 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #19960, #19961, #19980, #20146, #20150 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20237, #20256, #20257, #20308, #21107 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19977 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972, #20152, #20154 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19975 `Ca <- (Al<=0.6, Mg<=1.3, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19974, #20157 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #19987, #20531, #20534, #20535, #20537, #20539 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #21146, #21150, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20665 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=2]` | #20005, #20332, #20666, #20667, #20675, #20676, #21181 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21442 `Ca <- (Al<=1.1, Ba<=1, K<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #20006, #20858, #20869, #21334 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20008 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #20856, #20867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #20013 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20014 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #20061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20036 `Ca <- (Al<=0.5, Ba<=0, K<=1.5, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20028, #20033, #21209 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20072 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #20041, #20043, #20049, #20050 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21432 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=2]` | #20051, #20062, #20088, #20096, #20101, #20102 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20725 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #20052, #21183, #21184 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20055 `Ca <- (Al<=0.5, Ba<=0, K<=1.5, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=2]` | #20080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20974, #20979 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20662 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=0.6, Si<=1.4) [RHS<=2]` | #20068, #20069, #20070, #20333, #21194, #21197, #21198, #21200, #21249 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #20097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20082 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.7, Na<=1.5, Si<=1) [RHS<=2]` | #20081, #20083 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #20110, #20395, #20396, #20501, #20602, #20634, #21281, #21505 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21513 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #20116 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20324, #20621, #20625, #20626, #20851, #21356, #21366, #21428, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20149 `Ca <- (K<=0.4, Mg<=0.7, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20122, #20124, #20125, #20138, #20140, #20143, #20145, #20147, #20148, #20151, #20155, #20156, #20159, #20162, #20187, #20189, #20190, #20191, #20243, #20244, #20254, #20263, #20264, #20265, #20266, #20309, #20310, #20311, #20314, #20315, #20316, #20317, #20318, #21127 | condizione ridondante × 19; sbilanciata × 15 |
| RHS=Ca, soglia 2 | #20126 `Ca <- (K<=1.2, Mg<=0, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20134, #20137, #20192, #20193 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #20313, #21067, #21126, #21139 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20169 `Ca <- (ID<=13, K<=0.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #20164, #20167 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20530, #20533 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20173 `Ca <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #20609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20205, #20284, #20285, #20287, #20292, #20293, #20300, #20301, #20964, #21526 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #20238, #20728, #21433 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20242 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20240, #20241 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #20245, #20247, #20277, #21109 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20253, #20280, #20281 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21101 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #20261, #20262 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #20326, #20681, #21199, #21455 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #20331, #20686, #21213, #21350, #21438, #21443 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20338, #20918 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20340, #21318, #21448 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21132, #21449 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21486 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.5) [RHS<=2]` | #20347, #20505, #20670, #20672, #21319, #21456 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20350, #21343, #21344, #21437, #21439, #21453 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20363 `Ca <- (Al<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=2]` | #20359, #20538 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20838 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #20369 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #20385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20393, #20400, #20486, #20900, #21266, #21376, #21396 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #20402 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20413, #20519, #21457 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20410 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #20923, #21112 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21445, #21447 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #20419 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20432 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20434 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20499 `Ca <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.7) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21514 `Ca <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #21289, #21421 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #20809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20475 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=2]` | #20462, #20817, #21096 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20470 `Ca <- (Ba<=1, ID<=5, Mg<=1.3, Na<=1.4, Si<=0.3) [RHS<=2]` | #21419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #20504, #20507, #20761, #21134, #21321, #21495 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20506, #21104, #21105, #21349, #21452 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20685, #20750, #20754, #20924, #20926, #21346, #21347 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20551, #20674, #20689, #20705, #20752, #21217, #21218, #21219 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #20762, #20925, #21100, #21332, #21336 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21210 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #20584, #21240 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20586 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #21239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20957 `Ca <- (Ba<=1, ID<=13, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #20606 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21309 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20607, #21178, #21290 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20946 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #20608, #20945, #20950, #20955, #20956 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #21328 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #20684, #21480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #20759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20710 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #21454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20771 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #20825, #21481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20789 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.3, Na<=0.8) [RHS<=2]` | #20819, #21291 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20791 `Ca <- (Al<=0.5, Ba<=0, ID<=14, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20799 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.8, Na<=0.5) [RHS<=2]` | #20800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20804, #20808, #21091 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20807 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=1) [RHS<=2]` | #20811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #20859, #20868, #20977 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #20888 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20892 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20935 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20943 `Ca <- (Ba<=0, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #20947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21515 `Ca <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=2]` | #20960 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21010 `Ca <- (Al<=1.3, ID<=15, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #20992, #21009 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21012 `Ca <- (Al<=0.7, ID<=15, K<=1.1, Mg<=0.6, Na<=0.5) [RHS<=2]` | #21026, #21033 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21018 `Ca <- (Al<=0.2, ID<=10, K<=0.4, Mg<=1.5, Na<=1) [RHS<=2]` | #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21023 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #21298 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21045 `Ca <- (Al<=1.3, ID<=15, K<=0.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #21024, #21041, #21043, #21044, #21089, #21090, #21302 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #21061, #21122, #21138 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #21108 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21065, #21070, #21123, #21137 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21075 `Ca <- (Ba<=1, ID<=15, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #21084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21082 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.6) [RHS<=2]` | #21079, #21080, #21093, #21286, #21287 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21085 `Ca <- (Ba<=1, ID<=12, K<=1.5, Mg<=1.5, Na<=0.2) [RHS<=2]` | #21087, #21179 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21099, #21120, #21121, #21140 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21441 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21113, #21337, #21338 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #21274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #21280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21294 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #21285, #21288, #21292, #21293, #21296, #21297, #21299, #21300 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21304 `Ca <- (Ba<=0, ID<=14, K<=1.5, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21305, #21307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #21471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21597, #22097, #22102, #22141, #22156, #22282, #22340, #22916, #23369, #23417, #23529 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23222, #23560 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23197, #23221, #23244, #23551, #23758 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #22130, #22146, #22255 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21708, #22131, #22242 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21576 `Ca <- (Al<=0.2, ID<=3, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #21915, #21937, #21959 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #21670, #21957, #22267, #23120 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21578 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=1]` | #22256 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #21579, #22308, #22323, #23362, #23702 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21581, #22213, #22274 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21843 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #22174, #22180, #22215 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21841, #21845 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21820, #21848, #22188, #22223, #22579, #22765 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #22544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629, #22317, #23493 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21842, #22132, #22549 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21590, #21591, #21616, #22070, #22142, #22254, #22277, #22278, #22279, #22991, #23059 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21592 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #21593, #22269 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23151 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #21594, #21603, #21605, #21606, #21868, #21896, #21914, #21928, #21933, #21948, #21949, #21950, #22149, #22159, #22263, #22275, #22283, #22297, #22305, #22327, #22338, #22339, #22690, #22933, #23128, #23303, #23351, #23419, #23698, #23710, #23717, #23725, #23768, #23779, #23780 | condizione ridondante × 35 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21595, #21744, #21846, #22072, #22075, #22980, #23042, #23063, #23075 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22073, #22077 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #21607, #22558, #22981, #23111, #23114 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21620 `Ca <- (Al<=0.6, ID<=7, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #21608, #22241 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #21610, #22580, #22735 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21611, #21912, #22987, #23178, #23582 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #21693, #21694, #21700, #22111, #22236, #22285, #22988, #22989, #22995, #23429, #23431, #23436, #23444, #23488 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #21613 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21615, #21835, #21844, #22187, #22190 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #21850, #22124, #23015 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22986 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21618, #22974, #22985, #23030 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21624, #21625, #21626 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22243 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22406, #22554, #22555, #22990, #23092 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21628 `Ca <- (Al<=0.2, ID<=12, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22093 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #22343 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21919, #21940, #21964, #22286, #22291, #22344, #22352, #23424, #23490, #23511, #23514, #23640, #23842, #23843 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #23165 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #21633, #21645, #21650, #21859, #21860, #21870, #21875, #21898, #21924, #21925, #21926, #21951, #21952, #22017, #22034, #22049, #22050, #22268, #22288, #22289, #22306, #22342, #22376, #22392, #22393, #22394, #22395, #22396, #22397, #22402, #22410, #22430, #22432, #22440, #22465, #22483, #22490, #22500, #22502, #22504, #22513, #22519, #22521, #22522, #22523, #22524, #22525, #22529, #22539, #22560, #22561, #22568, #22569, #22570, #22571, #22572, #22585, #22588, #22604, #22745, #22746, #22747, #22748, #22749, #22750, #22775, #22781, #22782, #22913, #22914, #22915, #22935, #22939, #22940, #22941, #22947, #22950, #22951, #23125, #23133, #23145, #23195, #23242, #23249, #23257, #23266, #23291, #23316, #23348, #23378, #23402, #23451, #23477, #23480, #23481, #23569, #23570, #23579, #23636, #23681, #23682, #23683, #23699, #23704, #23712, #23727, #23775, #23777, #23778, #23784, #23785, #23791, #23792 | condizione ridondante × 111; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21874, #21885, #21962, #22137, #22345, #22371, #22387, #23312, #23469, #23512, #23737, #23753, #23872 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21905, #21906, #21907, #21911, #21927, #22047, #22290 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21639, #21904, #21946, #23041, #23043, #23045, #23095, #23097, #23621, #23711 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21642 `Ca <- (Al<=0.1, ID<=8, K<=0, Si<=1.5, Type<=1) [RHS<=1]` | #21955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #23669 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21652, #21683, #21712, #21740, #21741, #21747, #21760, #23375 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21654 `Ca <- (Al<=0.2, Ba<=0, ID<=13, Mg<=1.5, Si<=0.2) [RHS<=1]` | #23374, #23395 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21655, #21673 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21656 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.5) [RHS<=1]` | #21657, #21661, #21665 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21664, #21675, #21685, #21715, #21766 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23397 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #21662, #21667, #23366, #23367, #23368, #23370, #23407 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #23389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #21745, #23093, #23278, #23279, #23283, #23284 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21679 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=1.5, Si<=0.9) [RHS<=1]` | #21689, #23089, #23273, #23286, #23356, #23463, #23465, #23688, #23694 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #21762, #21765, #23084 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21763, #21770 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21688 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=0.4, Si<=1) [RHS<=1]` | #21714, #22356, #23270, #23398, #23526 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23425 `Ca <- (Al<=0.6, ID<=10, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #21690, #22134, #22135, #22139, #22140, #22244, #23418, #23423 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21861 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #21691, #21958, #22103, #22315, #22774, #22971, #23186, #23442, #23572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23026, #23364, #23428, #23443, #23447, #23574, #23713, #23723, #23876, #23879, #23880 | condizione ridondante × 17; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21815, #21822, #21830, #23162, #23163 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #21801, #23182, #23183 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21697, #22117, #22967, #22979 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21698, #21699, #22773, #22983, #22999, #23175, #23176, #23177, #23575 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21701, #21827, #22183, #23008, #23011, #23024 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #22108, #23181, #23487, #23489 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21703, #21800 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #21704, #21705, #21809, #22727, #22730, #22743, #22770, #22795, #22897, #22903, #22908, #23453, #23467 | condizione ridondante × 11; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23731 `Ca <- (Al<=0.7, ID<=1, K<=1.3, Si<=0.4) [RHS<=1]` | #21707, #21967, #22932, #22963, #22966, #23149 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #23057, #23220 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #21717, #21719, #21773, #21779 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21718 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.2, Na<=0.5, Si<=0.9) [RHS<=1]` | #21780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21721, #21750, #23598 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21722, #21724, #21725, #21726, #21727, #21728, #21729, #21730, #21781, #23646, #23647, #23677 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23280 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21736, #23360, #23458 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21737, #21756 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21738, #21743, #22089, #23082 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21771 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21742, #22086 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #21752, #23599 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23748 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0, Na<=0.2) [RHS<=1]` | #21751 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753, #21755, #21778 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #21774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21785 `Ca <- (Al<=0.3, Ba<=1, K<=0, Na<=0.7, Si<=0.3, Type<=1) [RHS<=1]` | #21969, #22594, #22596, #23313 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21787 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #21789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23803 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #21794, #22726, #23285 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #21796, #22725, #22778, #23064, #23268, #23385 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21953, #23140 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22972 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=1]` | #21802 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21803 `Ca <- (ID<=10, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #22151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21836 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21805 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21825, #21829, #23164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #22216, #23152 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21811 `Ca <- (ID<=15, K<=0.5, Mg<=1, Na<=1.1, Si<=0.4, Type<=0) [RHS<=1]` | #21810, #21812, #21813, #21818 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21831 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #21814, #21819, #21834, #23161 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22199 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=1.5) [RHS<=1]` | #21821, #22219, #22221 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #21826 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22161, #22164, #23156 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #21840, #21853, #22068, #22583, #22955 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23050 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21852, #22194, #23060, #23061 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #23022 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #22319, #23624, #23716 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23483 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #21863, #22332, #23169, #23363, #23623, #23708 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22943 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21866, #21877, #21878, #21879, #21888, #22401, #22431, #22451, #22783, #22905, #23107, #23299, #23338, #23393, #23536, #23821 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23292 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #21869, #21871, #22062, #22381, #22398, #22592, #22959, #23340, #23503, #23504, #23734, #23812 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22601, #22602, #22722 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21902, #23322, #23323, #23743, #23754 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21881, #21883, #21886, #21894, #21897, #21900, #22441, #22442, #22443, #22444, #22458, #22459, #22605, #22635, #22708, #22714, #22780, #22822, #22823, #22824, #22833, #22944, #22945, #23339, #23343, #23822 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #21889, #22005, #22462, #22467, #22473 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21892 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #21891, #22003, #22617, #22618 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22409, #22437, #22438, #22439, #22456, #22474, #22481, #22512, #22706, #22840, #22850, #22851, #22888, #22889, #22890, #22891, #23211, #23216, #23217, #23218, #23232, #23246, #23260, #23412, #23548, #23861, #23862 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22127 `Ca <- (ID<=4, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #21908, #21930, #21961, #22321 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21909 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.2, Si<=1.5) [RHS<=1]` | #22042, #22053 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21910 `Ca <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=1.5) [RHS<=1]` | #21932, #22043, #22044, #23037, #23491, #23510, #23586, #23641 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21918, #21921, #21960, #22330 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21920, #21922, #22143, #22235, #23036, #23441 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23709 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #21923, #22129 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #21929, #22240, #22314, #22476, #22482, #22488, #22506, #22507, #22511, #23196, #23290, #23811 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21931, #22816, #22817, #22818, #23302 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #21934, #22010, #22060, #22257, #22633, #22751, #22993, #23296 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21938 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #21954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21939 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1]` | #23113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #21941, #22113, #22324, #22325, #22369, #22370, #23576, #23720, #23882 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21944, #22065, #23048, #23456, #23457, #23722, #23729 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21963 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21965, #22961, #22962, #23134, #23148, #23187, #23581, #23798 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23730 `Ca <- (Al<=0.5, ID<=1, K<=1.3, Si<=0.9) [RHS<=1]` | #21966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21970 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.5, Na<=0.8, Si<=0.4, Type<=1) [RHS<=1]` | #21972, #22004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22041 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #21971, #22638, #23315 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #21975, #22645, #23191, #23213, #23248, #23539 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22642, #22678, #22704, #22713 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #21979, #22002, #22625, #22650, #22661, #22691 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #21980, #22651, #23329 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21981 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5, Type<=1) [RHS<=1]` | #21982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21983, #21984 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22664, #22689 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22716 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.3, Si<=0.6) [RHS<=1]` | #21987, #21997, #22001, #23314, #23626, #23628 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988, #21990, #22676, #22682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989, #22659 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21994 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.2, Na<=0.7, Si<=1.3, Type<=1) [RHS<=1]` | #21995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #21999, #22000, #22007, #22008, #22623, #22630, #22631, #22688, #22718, #22719, #22720, #23319, #23327, #23330, #23331, #23332, #23337, #23632 | condizione ridondante × 18 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22375, #22428, #22454, #22540, #22779, #22886, #22904, #23816, #23819 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #22547 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22012, #23809 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22066 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22023 `Ca <- (Ba<=1, K<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #23147 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22025 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #22620, #22622, #22641, #22653, #22673, #23740 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22026 `Ca <- (Ba<=0, K<=0.3, Mg<=1.4, Na<=0, Si<=0.6) [RHS<=1]` | #22412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22028 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22029, #22621, #22656, #22663, #22670, #22681, #23241, #23751 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22030 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22677, #22705 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #22055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22045 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #22052, #23033 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22048, #22382, #22391, #22450, #22487, #22489, #22505, #22536, #22853, #22854, #22894, #23813, #23825, #23858, #23871 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #22063 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22957 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23051 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22067 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22082 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22069, #22083, #22091 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22080, #22081, #22084, #22088, #22958, #23685, #23687 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22100 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #22128, #22293, #22294 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22116 `Ca <- (ID<=5, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22119 `Ca <- (ID<=15, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22360, #22361, #22362, #22363, #23873, #23874, #23877 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22125 `Ca <- (ID<=7, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #22126, #22152, #22248, #22310, #22365 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22266 `Ca <- (Al<=0.7, ID<=10, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22136, #23160 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23426 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22138, #22249, #23439 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22144 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #22238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22148, #22154, #22155, #22157, #22158, #22251, #22252, #22253, #23416 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22153 `Ca <- (Al<=0.2, ID<=7, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.5) [RHS<=1]` | #22229, #22250 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22160 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22364, #23678 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22163, #22225, #22237, #22239, #23421 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22166, #22170, #22217 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22883 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8, Type<=0) [RHS<=1]` | #22167, #22842 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22171 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22968 `Ca <- (ID<=10, K<=0, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=1]` | #22173, #22189, #22193 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22175 `Ca <- (Al<=0.3, ID<=15, K<=1.3, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #22206, #22208, #22212 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22176 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22177 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22214, #22220 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22178, #22222, #22976, #22997 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22261 `Ca <- (Al<=0.5, ID<=15, K<=0, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22181, #22234, #22470, #22520, #22760, #23159 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #22182 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #22184 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #22191, #22196, #23004 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195, #22197 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23013 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22198 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23435 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.2, Na<=1) [RHS<=1]` | #22200, #22205 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22207 `Ca <- (Al<=0.4, ID<=10, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22210, #23014 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22245 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22218, #23158 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23154, #23155 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22226, #22233 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22228, #22230 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22231 `Ca <- (Al<=0.3, ID<=6, K<=1.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22246, #22292, #22309, #22348 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22264 `Ca <- (Al<=1.3, ID<=13, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22259, #22307, #22311 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22260, #22471, #22485 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22262 `Ca <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=1]` | #22499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22265 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22287, #23035 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #22271, #22272, #22281, #22333, #22337, #22349 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22280 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22295 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22313, #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #22296, #23018, #23438 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22351, #23502 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22299 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22300, #22304, #22336 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #22303, #22969, #23031 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22331 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Si<=0.4) [RHS<=1]` | #23495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22334 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0, Si<=0.4) [RHS<=1]` | #22335, #22956, #23644 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23460 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22346, #22347, #23464, #23492, #23500, #23513, #23591, #23592, #23610, #23660, #23671, #23674 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22350, #22354, #22355, #22357, #22358, #23496, #23497, #23498, #23499, #23501, #23508 | sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22359 `Ca <- (Al<=0.6, ID<=15, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22374, #22906 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383, #22599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22389 `Ca <- (Al<=1.2, K<=0, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=1]` | #22380, #22425 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22403, #22559 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22480, #22717, #22790 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22532 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=1]` | #22420, #22503, #23860 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #22421, #22423, #22789, #22791 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22486 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #22424, #22429, #22466, #22510, #22514, #22699, #23857 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22433 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #22515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22447, #22702, #22827 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22449, #22626, #22636, #22826, #22829 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22715, #22828, #23346 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22460, #22880, #23547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22457, #22528, #22545, #22552, #22707, #22810, #23559, #23827, #23847 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #23234 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22495, #22497, #22762, #22848, #22862, #22867, #22869, #23250, #23454, #23744, #23745 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22516, #22887, #23243, #23251, #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22509, #22531, #22533, #22534, #22535, #23869, #23870 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #23254, #23563, #23564, #23565 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22543, #22565, #23227, #23543 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22550 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #22551, #22798, #22803, #23466, #23619, #23836 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22566, #22587, #23190 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22567 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #22589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22576, #22898 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22595, #22607, #22634, #22654, #22703, #23324, #23325, #23326, #23333 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23334 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #22597, #22709 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23347 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1]` | #22598, #22655, #22700, #22721, #23349 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #22693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22606 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23759 `Ca <- (Al<=0.1, Ba<=1, K<=1.3, Mg<=0.2, Na<=0.3) [RHS<=1]` | #22608, #22629, #22639, #23633, #23760 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #22613, #23335 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22648 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #22616, #22698 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22627, #22646 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22632 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=1.4, Na<=0, Si<=1.5) [RHS<=1]` | #22662, #23630 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22647, #23245 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22652 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=0.2, Si<=0.8) [RHS<=1]` | #22675, #22696 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22669 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22671, #22684 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22685 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687, #23625, #23627 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23320 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=1]` | #22712, #23318, #23345, #23537 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22729, #22741, #22742, #22766, #22772, #22877, #22899, #22900, #22901, #22902 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22732, #22737, #23471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22768, #22876, #22896 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22764, #22881 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22744 `Ca <- (K<=0, Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23848 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23834 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22911 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22755 `Ca <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22758, #22859, #22868 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22784 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22866 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22785, #22793 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22786, #22787 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22892 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22792, #22794, #22845, #22873, #22882, #22895 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22802, #22804, #22805, #22806, #22807, #22808, #22838, #23473, #23474, #23475, #23823, #23835, #23837, #23840, #23841, #23844, #23845, #23855, #23856 | condizione ridondante × 12; sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809, #23832 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22811, #22830, #22831, #22861 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22813 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #22815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22847 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22820, #22844 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521, #23545 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22843 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23863 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22858, #22884, #23865 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22863 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23520, #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22865 `Ca <- (Al<=0.3, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #23153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22871 `Ca <- (Al<=0.5, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8, Type<=0) [RHS<=1]` | #22872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23404 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #22917, #22918, #23405, #23406, #23411, #23524, #23525, #23527, #23528, #23530, #23542, #23567 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #22965, #23679, #23684, #23799 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22977, #23007 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23003 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22978, #23001, #23012 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #23021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23006 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #23029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23305 `Ca <- (K<=0, Na<=0.3, Si<=0, Type<=3) [RHS<=1]` | #23017, #23342, #23361, #23390, #23413, #23568, #23635, #23637, #23638, #23639, #23732, #23807, #23808, #23810, #23814, #23815, #23824, #23833, #23838, #23839, #23849, #23850, #23859, #23864, #23866 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23023, #23025 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23304 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #23157 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #23440 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23185 `Ca <- (ID<=2, K<=1.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23432, #23434 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23194 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1]` | #23392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23198 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #23541 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23256 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #23199, #23212, #23321, #23341, #23396, #23817, #23830 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #23200, #23206, #23208, #23210, #23214, #23400, #23540, #23549 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #23209, #23631 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23359 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #23371, #23372, #23373, #23376, #23691 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23394 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #23818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23409, #23410 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23445 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23506 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #23507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23516 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23615, #23672 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23532, #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23535 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23746 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23594 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #23597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #23596, #23606 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23611 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23607, #23614 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23608 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23741 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #23629, #23742 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23642 `Ca <- (Al<=0.9, Ba<=0, ID<=15, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23662 `Ca <- (Al<=0.9, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=0.8, Si<=0.6) [RHS<=1]` | #23648, #23657 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23650 `Ca <- (Al<=1.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23653 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #23654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23659 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23656, #23666 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23665 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #23661, #23675 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23664 `Ca <- (Al<=0.3, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23693 `Ca <- (Ba<=0, ID<=1, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #23881 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23852, #23853 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23891 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0]` | #23900, #24021, #24118, #24201, #24246, #24248, #24311, #24405, #24413, #24459 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #23892 `Ca <- (Al<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0]` | #23919, #23920, #23921, #23922, #23924, #23931, #23934, #23937, #24022, #24045, #24048, #24129, #24164, #24165, #24167, #24168, #24184, #24186, #24193, #24194, #24196, #24208, #24231 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 10 |
| RHS=Ca, soglia 0 | #23893 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #24127, #24128, #24162, #24287, #24297 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24486 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #23894, #23896, #23940, #23951, #23959, #24004, #24222, #24352, #24392, #24443, #24473 | condizione ridondante × 11 |
| RHS=Ca, soglia 0 | #23946 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #23897, #23898, #23902, #23903, #23905, #23906, #23907, #23926, #23927, #23928, #24010, #24064, #24073, #24074, #24076, #24126, #24134, #24135, #24136, #24142, #24145, #24146, #24153, #24154, #24159, #24181, #24191, #24204, #24212, #24214, #24226, #24285, #24286, #24394, #24399, #24403, #24406, #24409, #24410, #24414, #24416, #24418, #24419, #24435, #24437, #24438, #24440, #24441, #24442, #24460, #24461, #24463, #24465, #24469 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169, #24180 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #23969 `Ca <- (Al<=0.4, ID<=11, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0]` | #23970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #24016 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23972 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #24018, #24205 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23973 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23975, #23976, #24027, #24039, #24102, #24103 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23997 `Ca <- (Al<=0.4, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #24011, #24025, #24026, #24050, #24056, #24059, #24060, #24061, #24069, #24070, #24071, #24077, #24117, #24213, #24215, #24276, #24279, #24411 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24277 `Ca <- (ID<=2, K<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #24019, #24035, #24057, #24058, #24080, #24082, #24123, #24143, #24206, #24207, #24236 | condizione ridondante × 11 |
| RHS=Ca, soglia 0 | #24029 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24148, #24151 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24041 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #24063, #24072, #24079, #24430, #24432, #24433 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #24209 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #24119, #24124, #24125, #24130, #24173, #24174, #24189, #24197, #24200, #24289, #24310, #24316, #24317, #24407, #24408, #24423 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24428 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24133 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24141 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24147 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24150, #24431 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24260 `Ca <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.2, Type<=1) [RHS<=0]` | #24155, #24178, #24304 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158, #24175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24224 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24160, #24291, #24306, #24318 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24496 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #24161, #24171, #24183, #24290, #24313 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24176 `Ca <- (Al<=0.3, ID<=14, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0]` | #24177, #24179 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24218 `Ca <- (Al<=0.2, ID<=2, K<=0, Mg<=0.1, Si<=1.1) [RHS<=0]` | #24227, #24228 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24336 `Ca <- (Ba<=0, ID<=10, K<=0, Mg<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #24350, #24370, #24373 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24343 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24353 `Ca <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24377, #24384 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24379 `Ca <- (Al<=0.3, Ba<=0, ID<=15, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24415 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24506, #24507, #24508, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24559, #24658, #24723, #24815, #24867, #24917 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24643 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24598, #24642, #24856 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24531, #24627, #24731, #24789, #24790, #24819, #24837, #24868, #24870, #24886, #24887, #24897, #24908, #24911, #24934 | condizione ridondante × 10; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24898 `Ba <- (Al<=0.1, K<=0.7, Na<=1.3) [RHS<=2]` | #24525, #24530, #24533, #24534, #24678, #24691, #24910 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24635 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #24529, #24706, #24885, #24958 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24787 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24808, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24689 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24543, #24739, #24909 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24641, #24905 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24547 `Ba <- (Al<=0, Si<=1.5, Type<=1) [RHS<=2]` | #24636, #24930 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24907 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.5, Na<=0.5) [RHS<=2]` | #24549, #24692 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24834 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=2]` | #24550, #24614, #24679, #24875 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24681, #24781 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24683, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24688 `Ba <- (Al<=1.2, K<=0.9, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24694, #24825, #24913 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24672, #24718 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24557 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #24558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24568 `Ba <- (Al<=0.5, K<=0.8, Na<=1.5, Si<=0.6, Type<=3) [RHS<=2]` | #24571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24703, #24769 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24572, #24581, #24585, #24710, #24791, #24794 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24669, #24717, #24775, #24780 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24578, #24590, #24664 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24592, #24700, #24715, #24770, #24772, #24855 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24579 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #24662, #24792 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24608, #24675, #24714, #24864 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24591, #24596, #24665, #24668, #24777 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24593 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #24666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24597, #24609, #24771 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24600, #24707, #24757, #24762, #24859 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24728, #24774 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24605 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #24693, #24696, #24810, #24906 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24702 `Ba <- (Al<=1, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24607, #24708, #24768 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24610, #24638 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24833 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1) [RHS<=2]` | #24613 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24748 `Ba <- (Al<=0.2, K<=0.7, Na<=1, Si<=1.5) [RHS<=2]` | #24616, #24741, #24846 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24628, #24670, #24783 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24776 `Ba <- (K<=1.1, Na<=0.8, Si<=1.5, Type<=4) [RHS<=2]` | #24629, #24631, #24661 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24765 `Ba <- (K<=0.7, Na<=1.5, Si<=1.5, Type<=1) [RHS<=2]` | #24630 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24943 `Ba <- (ID<=15, Na<=1.5, Si<=1.5) [RHS<=2]` | #24632, #24713, #24811, #24812, #24923 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24902, #24918 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24644, #24725, #24782, #24803, #24920 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24656 `Ba <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=2]` | #24645, #24773, #24800, #24832, #24922, #24945 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24921 `Ba <- (K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24647 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24649 `Ba <- (Al<=0.3, Ca<=1, K<=0.9, Na<=1, Si<=0.5) [RHS<=2]` | #24671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24937 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24651, #24709, #24854, #24863 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24826, #24827, #24874 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24948 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #24657, #24849 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24746 `Ba <- (Al<=0.2, K<=0.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #24674, #24705, #24847, #24861 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24784 `Ba <- (K<=0.7, Na<=1.3, Si<=1.5, Type<=4) [RHS<=2]` | #24677, #24716, #24767 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24933 `Ba <- (Al<=0, Ca<=3, Type<=3) [RHS<=2]` | #24680, #24857 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24690, #24740, #24843, #24848 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24697 `Ba <- (Al<=1.3, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24698, #24711 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24701 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24884 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24733, #24842, #24892, #24896 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24738, #24750, #24844 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24749 `Ba <- (Al<=0.2, K<=1.1, Na<=0.6, Si<=1) [RHS<=2]` | #24926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24751 `Ba <- (Al<=0.2, K<=1.3, Na<=0.7, Si<=0.7) [RHS<=2]` | #24753, #24754 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24785, #24818, #24840, #24924 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24824 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24828, #24876, #24879, #24882 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24829 `Ba <- (K<=0.9, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=2]` | #24836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24853, #24862 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24889, #24890 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24903, #24935 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24947 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25023 `Ba <- (Al<=0.7, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25085, #25125, #25516, #25517, #25603, #25636, #25725, #25788 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048, #25269 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25254, #25476, #25515, #25569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #24971, #25060, #25108, #25239, #25473, #25483, #25878, #25881 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #24996, #25069, #25111, #25118, #25245, #25264, #25423, #25479, #25487, #25538, #25699, #25887 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #24974, #25103, #25115, #25248, #25250, #25488, #25491, #25888 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25294, #25716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977, #25158 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25157, #25715, #25800, #25840 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25275, #25276, #25288, #25289, #25314, #25316, #25322, #25325, #25331, #25374, #25375, #25376, #25576, #25577, #25606, #25607, #25683, #25734, #25736, #25737, #25836, #25911, #25912, #25913, #25914 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25915 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25548, #25916 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #24990, #25249, #25293, #25477, #25490, #25554, #25700, #25776, #25803 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25107, #25481, #25543 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25010, #25105, #25420, #25687, #25691, #25695 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25780 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #24999, #25057, #25221, #25318, #25319, #25564, #25731, #25732, #25892 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25456, #25457, #25865 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25149 `Ba <- (Al<=0.1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25004, #25369, #25513, #25863, #25884 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25006, #25007, #25008, #25009, #25134, #25422, #25530, #25545, #25565, #25566, #25616, #25618, #25678, #25688, #25690, #25693, #25697, #25698, #25885 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174, #25307 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25625, #25724, #25730 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25155, #25246, #25428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25132, #25138, #25140, #25427, #25685 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25161, #25897 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25030 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=1]` | #25444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25902 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25623 `Ba <- (Ca<=0, Mg<=1.5, Na<=0.6) [RHS<=1]` | #25033 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25035 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #25320, #25448 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25036 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25279, #25284, #25302, #25309, #25933, #25941 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25461 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043, #25814 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25044 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #25939, #25940 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25354, #25587, #25589 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25050 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #25527, #25795 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25052 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #25051, #25335, #25432, #25523, #25574 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25091, #25092, #25160, #25162, #25524, #25583 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25164, #25177, #25575 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25233, #25258, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25061, #25062, #25263, #25475 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25065 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25066, #25067, #25154, #25872, #25873, #25876 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25068, #25244, #25262, #25291, #25493, #25544 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25261 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.2) [RHS<=1]` | #25070, #25531, #25804 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25935 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25287, #25304, #25306, #25930, #25937 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25093, #25166, #25176, #25810, #25898, #25901 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25600 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #25076, #25077, #25082, #25285, #25927, #25929 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25084, #25226, #25227, #25232 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25086, #25357, #25365, #25419, #25675, #25793 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25181 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #25087, #25183 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25088, #25089, #25090, #25172, #25326, #25433, #25462, #25464, #25525, #25581, #25585, #25661 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #25126, #25127, #25720, #25726, #25728 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25234, #25471, #25877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25469, #25494, #25496 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25484, #25613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25110, #25242, #25482, #25615, #25680 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25112 `Ba <- (Al<=0.8, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25886 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25128, #25252, #25371, #25373 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25131 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0.3, Si<=1) [RHS<=1]` | #25139, #25426 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25135 `Ba <- (Al<=0.8, ID<=15, K<=1.3, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25235, #25424, #25570 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25146 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25148 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25497 `Ba <- (Al<=0.1, Ca<=4, ID<=4, Na<=1.5) [RHS<=1]` | #25150, #25612 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25495, #25498, #25610, #25924 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25152 `Ba <- (Ca<=2, ID<=15, K<=0.4, Si<=0.2) [RHS<=1]` | #25505, #25870 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25156 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #25801 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25167, #25417, #25586 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25169, #25904 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25447 `Ba <- (Al<=0.2, Ca<=2, Mg<=1.5, Si<=0.2) [RHS<=1]` | #25170, #25909 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25786 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #25180, #25418, #25903 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25799, #25826 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25191, #25225 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25193 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #25358 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25591 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #25194, #25762 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #25195, #25196, #25197, #25198, #25199, #25200, #25203, #25204, #25205, #25206, #25208, #25209, #25210, #25211, #25212, #25213, #25214, #25215, #25218, #25220, #25224, #25336, #25342, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25395, #25396, #25397, #25398, #25399, #25400, #25401, #25403, #25405, #25406, #25407, #25408, #25409, #25410, #25411, #25412, #25413, #25414, #25415, #25439, #25449, #25450, #25451, #25562, #25640, #25641, #25642, #25644, #25645, #25648, #25649, #25655, #25657, #25658, #25659, #25660, #25662, #25663, #25664, #25665, #25666, #25667, #25674, #25779, #25785, #25794, #25893, #25894 | condizione ridondante × 75; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25251, #25839 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679, #25882 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25268, #25501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25311 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25828 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25274, #25282, #25290, #25466, #25604, #25609, #25932, #25943 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25936 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #25286, #25305 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25617 `Ba <- (Al<=1.3, ID<=15, K<=0.7, Na<=0.1) [RHS<=1]` | #25292, #25694 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25298 `Ba <- (Al<=0, Mg<=1.5, Type<=0) [RHS<=1]` | #25819 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25300 `Ba <- (Al<=1, K<=1.3, Mg<=0.4, Na<=0.4, Si<=0.4, Type<=4) [RHS<=1]` | #25301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25323, #25835 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25366, #25528, #25867 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25854, #25857 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25781, #25821, #25845 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25717 `Ba <- (ID<=8, K<=0.1, Mg<=1.5) [RHS<=1]` | #25455, #25557 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25553 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #25463 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25474 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #25480, #25486, #25532, #25568, #25838, #25851, #25853 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25502 `Ba <- (Al<=0.4, Ca<=3, ID<=6, Si<=1.5) [RHS<=1]` | #25850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25503 `Ba <- (Al<=0.3, Ca<=3, ID<=10, Si<=1.5) [RHS<=1]` | #25852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25510, #25874 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25514 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #25629 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25848 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #25521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25540, #25541, #25619, #25620, #25681, #25749, #25796, #25860, #25861, #25862 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25559, #25710 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25614 `Ba <- (Al<=1.3, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #25692 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25869 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25713 `Ba <- (Al<=0.7, ID<=1, Si<=1.5) [RHS<=1]` | #25802 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25808 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25837 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #25946, #26019, #26049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948, #25949, #26240, #26242, #26250 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25950, #25967, #26121, #26178, #26243, #26254 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #25951, #25953, #26026, #26027, #26030, #26032, #26040, #26055, #26058, #26059, #26061, #26099, #26100, #26106, #26157, #26159, #26231, #26249, #26251, #26264 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25952 `Ba <- (Al<=0.3, ID<=5, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26028, #26029, #26034, #26054, #26057, #26060, #26102, #26103, #26105, #26158, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #25961 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #26043, #26068, #26069, #26101, #26160, #26179, #26180, #26181, #26252, #26262 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #26182 `Ba <- (Al<=0.1, ID<=10, K<=0, Si<=0.5) [RHS<=0]` | #25965, #25997, #26002, #26025, #26031, #26033, #26042, #26046, #26047, #26048, #26062, #26267 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #26115 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5) [RHS<=0]` | #25966, #26010, #26117, #26118, #26130 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25977 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #25987, #26073, #26079, #26089 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26080, #26081, #26127, #26128, #26145 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26224 `Ba <- (Al<=0, ID<=14, K<=0.3) [RHS<=0]` | #25990, #25991, #26022, #26023, #26024, #26065, #26066, #26161, #26163, #26165, #26170, #26171, #26177, #26218, #26220, #26221 | condizione ridondante × 16 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25992, #25993, #26050, #26176, #26219, #26271 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26107 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26233 `Ba <- (Al<=0.1, ID<=15, Na<=0.1, Si<=0.6) [RHS<=0]` | #26018, #26041, #26167 | condizione ridondante × 3 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26631, #26639, #26642, #26645, #26646 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 5 | #26636 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #26640, #26643 | condizione ridondante × 2 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26648, #26649, #26652, #26658, #26661, #26666 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26675 `Type <- (ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #26674, #26768 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26680, #26726, #26734, #26750, #26764, #26765 | condizione ridondante × 6 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26684, #26685 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26689, #26692, #26705, #26717, #26718, #26720, #26743, #26754, #26755, #26756, #26758, #26759 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26898 `Type <- (Al<=0.8, ID<=3, Si<=1.4) [RHS<=1]` | #26774, #26957 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26775, #26780, #26899, #26921, #26939, #26943, #26963, #26968, #27006, #27018, #27075, #27088, #27098 | condizione ridondante × 13 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26853, #26856, #26965, #26972, #26981, #26982, #27007, #27091, #27099 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26778, #26800, #26806, #26807, #26810, #26817, #26820, #26822, #26823, #26830, #26831, #26834, #26859, #26924, #26931, #26934, #26967, #26970, #26996, #27000, #27004, #27073, #27074, #27080, #27085, #27086, #27089 | condizione ridondante × 21; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26779, #26838, #26883, #26913, #26922, #26923, #26964, #27033, #27071 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26786, #26860, #26888, #27017, #27035, #27053 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #26783, #26787, #26793, #26861, #26865, #26871, #26926, #26928, #26987, #27027, #27037, #27038, #27060, #27068, #27082, #27084, #27105 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26895, #27036, #27083 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26785 `Type <- (Al<=0.1, ID<=6, Na<=1.5) [RHS<=1]` | #26849, #26961, #27055, #27063, #27064, #27104 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26844 `Type <- (Ba<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26789, #26790, #26855, #26858, #26907, #26908 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26900 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #26791, #26792, #26905, #27020, #27029, #27087, #27106, #27108 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26794, #26897, #26901, #26902, #27028, #27034, #27061, #27094, #27103 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26933 `Type <- (Al<=0.7, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26795, #27026, #27067 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26932 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26796, #26829, #26878, #26916, #27021, #27030, #27066 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26797 `Type <- (ID<=1, Si<=1.4) [RHS<=1]` | #26804, #26850, #26885, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26808, #26809, #26811, #26816, #26821, #26824, #26825, #26833, #26835, #26836, #26847, #26887, #26927, #26930, #26936, #26956, #27046 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815, #27023, #27025 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26818, #26841, #26879, #26944, #26975, #27003, #27005, #27031, #27040, #27079, #27081, #27092, #27102 | condizione ridondante × 10; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26819 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26826, #26827, #26828, #26832, #26837, #26874, #26876, #26877, #26880, #26881, #26882, #26914, #26915, #26917, #26918, #26919, #26920, #26947, #27002, #27016, #27045, #27069, #27070 | condizione ridondante × 23 |
| RHS=Type, soglia 1 | #26845 `Type <- (Ba<=1, ID<=3, Mg<=1.5) [RHS<=1]` | #26983, #26995 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27072 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #26854 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26857 `Type <- (Ba<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1]` | #26863, #26872, #26873, #26889, #26890, #26891, #26892, #26988, #26989, #26991, #26992, #26993, #27062, #27065 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26864, #26866, #26886, #26925, #27042, #27054 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26868 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #26990 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26893, #26894, #26896, #26958, #26997, #27043, #27109 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26910, #26929, #26935, #26942, #26945, #26948, #26949, #26954, #27012, #27015 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26971 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #27051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27316, #27325, #27392, #27402, #27410, #27423, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27123, #27146, #27154, #27176, #27186, #27187, #27196, #27199, #27228, #27241, #27248, #27267, #27270, #27272, #27293, #27303, #27304, #27307, #27309, #27318, #27348, #27350, #27385, #27386, #27387, #27388, #27389, #27390, #27413, #27434 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27439 `Type <- (Ca<=1, ID<=5, Na<=0.1) [RHS<=0]` | #27120, #27121, #27171, #27184, #27185, #27194, #27198, #27229, #27230, #27235, #27239, #27242, #27244, #27287, #27289, #27292, #27294, #27295, #27296, #27330, #27382, #27384 | condizione ridondante × 22 |
| RHS=Type, soglia 0 | #27173 `Type <- (Al<=0, ID<=7, K<=0, Na<=1.5) [RHS<=0]` | #27122, #27128, #27178, #27179, #27214, #27215, #27217, #27225, #27226, #27231, #27232, #27233, #27236, #27238, #27240, #27243, #27246, #27247, #27286, #27288, #27298, #27302, #27305, #27308, #27394, #27397, #27418, #27422, #27435 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27149, #27157, #27203, #27205, #27207, #27268, #27312, #27383 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27133 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27165, #27254, #27256, #27269, #27431 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27261 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #27134, #27142, #27160, #27195, #27197, #27271, #27274, #27306, #27322, #27347, #27399, #27414, #27416 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27147, #27148 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27150, #27213, #27219 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27151 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27218, #27221, #27374 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27152, #27253, #27321, #27336, #27346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27158, #27311, #27391, #27425, #27428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27255 `Type <- (Ca<=1, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #27155, #27220, #27227, #27299, #27420, #27424, #27426, #27427 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27159 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27163, #27378 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27201 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27193, #27206, #27208, #27249, #27250 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27222 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #27234, #27285, #27290, #27373, #27376 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27280 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #27314, #27335, #27409, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27381 `Type <- (ID<=10, K<=0, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=0]` | #27283, #27291, #27355, #27365 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27297 `Type <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=0]` | #27284 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16488 | `Ca <- (K<=1.5) [RHS<=10]` | 816 |
| 16490 | `Ca <- (Type<=4) [RHS<=10]` | 638 |

Copertura: Cov(A→B) = 76.35%, Cov(B→A) = 97.95%; il minimo è 76.35%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 14213 regole riduce il termine quadratico di circa **3.7 volte** ((27445/14213)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 9783 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_3/soglia_15/rfd_potate_glass_22_3_soglia_15.csv`
